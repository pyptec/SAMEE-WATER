"""One TLS MQTT connection, bounded callback queue and offline processing."""
import base64
import hashlib
import json
import logging
import queue
import re
import socket
import ssl
import threading
from dataclasses import asdict
from datetime import datetime, timezone

import paho.mqtt.client as mqtt
from samee_water.decoders.ttn import normalize

LOG = logging.getLogger(__name__)
SENSITIVE = re.compile(rb'(?i)(?:nnsxs\.[A-Za-z0-9._-]+|"(?:api[_-]?key|password|app[_-]?key|access[_-]?token|authorization)"\s*:)', re.I)


def utcnow():
    return datetime.now(timezone.utc).isoformat()


def preflight(host, port, timeout):
    """Explicit read-only DNS/TCP/TLS probe; does not send credentials."""
    try:
        socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
    except OSError:
        return "DNS_ERROR"
    try:
        sock = socket.create_connection((host, port), timeout=timeout)
    except OSError:
        return "TCP_ERROR"
    try:
        with sock:
            context = ssl.create_default_context()
            context.minimum_version = ssl.TLSVersion.TLSv1_2
            with context.wrap_socket(sock, server_hostname=host):
                return "TLS_OK"
    except (ssl.SSLError, OSError):
        return "TLS_ERROR"


class Receiver:
    def __init__(self, config, meters, sink, client=None):
        self.config, self.sink = config, sink
        self.meters = {m.dev_eui: m for m in meters}
        self.queue = queue.Queue(config.queue_capacity)
        self.lock = threading.Lock()
        self.stats = {"state": "stopped", "last_connected": None, "last_subscribed": None, "last_disconnected": None,
                      "reconnections": 0, "received": 0, "valid": 0, "invalid": 0,
                      "unknown": 0, "disabled": 0, "decode_errors": 0, "storage_errors": 0,
                      "dropped": 0, "by_fport": {}, "meters": {}, "disconnect_intervals": []}
        self.client = client or mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=config.client_id, protocol=mqtt.MQTTv311)
        self.client.on_connect = self._on_connect
        self.client.on_disconnect = self._on_disconnect
        self.client.on_message = self._on_message
        self.client.on_subscribe = self._on_subscribe
        self.client.on_connect_fail = self._on_connect_fail
        self.worker = None
        self.stopping = threading.Event()
        self._ever_connected = False
        self._password = None

    def snapshot(self):
        with self.lock:
            return json.loads(json.dumps({**self.stats, "queue_size": self.queue.qsize()}))

    def start(self):
        if self.worker is not None:
            raise RuntimeError("receiver already started")
        self._password = self.config.password()
        LOG.info("Iniciando receptor MQTT; Python=%s medidores=%d habilitados=%d",
                 __import__('platform').python_version(), len(self.meters), sum(m.enabled for m in self.meters.values()))
        context = ssl.create_default_context()
        context.minimum_version = ssl.TLSVersion.TLSv1_2
        self.client.tls_set_context(context)
        self.client.username_pw_set(self.config.username, self._password)
        self.client.reconnect_delay_set(self.config.reconnect_min, self.config.reconnect_max)
        self.client.connect_timeout = self.config.connect_timeout
        self.stopping.clear()
        self.worker = threading.Thread(target=self._work, name="samee-mqtt-worker", daemon=True)
        self.worker.start()
        with self.lock: self.stats["state"] = "connecting"
        host = self.config.host if re.fullmatch(r"[A-Za-z0-9.:-]+", self.config.host) and self._password not in self.config.host else "[oculto]"
        LOG.info("Iniciando conexión TLS MQTT servidor=%s puerto=%d", host, self.config.port)
        capture_path = self.config.capture_path
        LOG.info("Destino de captura=%s", "[oculto]" if self._password in capture_path else capture_path)
        try:
            self.client.connect_async(self.config.host, self.config.port, self.config.keepalive)
            self.client.loop_start()
        except Exception:
            self.stopping.set(); self.worker.join(); self.worker = None
            with self.lock: self.stats["state"] = "error"
            LOG.error("No se pudo iniciar la conexión MQTT; revise DNS, TCP y TLS")
            raise RuntimeError("MQTT startup failed") from None

    def stop(self):
        self.client.disconnect()
        self.client.loop_stop()
        self.stopping.set()
        if self.worker:
            self.worker.join(timeout=self.config.connect_timeout)
            if self.worker.is_alive():
                with self.lock: self.stats["state"] = "shutdown_timeout"
                raise RuntimeError("worker did not stop; queued messages may be lost")
            self.worker = None
        with self.lock: self.stats["state"] = "stopped"
        LOG.info("Receptor detenido")

    def _on_connect(self, client, userdata, flags, reason_code, properties):
        if reason_code.is_failure:
            with self.lock: self.stats["state"] = "connection_refused"
            LOG.error("CONNACK rechazado; revise autenticación y permisos MQTT")
            return
        LOG.info("CONNACK aceptado; suscribiendo QoS 0")
        result, _ = client.subscribe(self.config.topic, qos=0)
        with self.lock:
            if result != mqtt.MQTT_ERR_SUCCESS:
                self.stats["state"] = "subscription_error"
                LOG.error("No se pudo solicitar suscripción MQTT")
                return
            now = utcnow()
            if self._ever_connected:
                self.stats["reconnections"] += 1
                LOG.info("Reconexión MQTT aceptada; restaurando suscripción")
                if self.stats["last_disconnected"]:
                    self.stats["disconnect_intervals"].append([self.stats["last_disconnected"], now])
                    self.stats["disconnect_intervals"] = self.stats["disconnect_intervals"][-100:]
            self._ever_connected = True
            self.stats["last_connected"] = now
            self.stats["state"] = "connected_pending_suback"

    def _on_subscribe(self, client, userdata, mid, reason_codes, properties):
        with self.lock:
            self.stats["state"] = "subscription_error" if any(code.is_failure for code in reason_codes) else "connected"
            if self.stats["state"] == "connected":
                self.stats["last_subscribed"] = utcnow()
                LOG.info("SUBACK aceptado; suscripción activa")
            else:
                LOG.error("SUBACK rechazado")

    def _on_connect_fail(self, client, userdata):
        with self.lock: self.stats["state"] = "connection_failed"
        LOG.error("Conexión fallida; posible error DNS, TCP o TLS; use --preflight para diagnóstico")

    def _on_disconnect(self, client, userdata, flags, reason_code, properties):
        with self.lock:
            self.stats["state"] = "disconnected"
            self.stats["last_disconnected"] = utcnow()
        LOG.warning("MQTT desconectado; la reconexión automática puede reintentar")

    def _on_message(self, client, userdata, message):
        received = utcnow()
        with self.lock: self.stats["received"] += 1
        raw = bytes(message.payload)
        if len(raw) > self.config.max_message_bytes:
            with self.lock:
                self.stats["invalid"] += 1; self.stats["dropped"] += 1
            LOG.warning("Oversized MQTT message discarded")
            return
        try:
            self.queue.put_nowait((received, message.topic, raw))
        except queue.Full:
            with self.lock: self.stats["dropped"] += 1
            LOG.error("MQTT queue full; message discarded")

    def _work(self):
        while not self.stopping.is_set() or not self.queue.empty():
            try: item = self.queue.get(timeout=0.1)
            except queue.Empty: continue
            try: self.process(*item)
            finally: self.queue.task_done()

    def process(self, received, topic, raw):
        """Process independently of callback; capture errors without raw logs."""
        record = {"received_local_utc": received, "topic": topic, "raw_mqtt_base64": base64.b64encode(raw).decode(), "classification": "invalid"}
        try:
            if SENSITIVE.search(raw) or (self._password and self._password.encode() in raw):
                record.pop("raw_mqtt_base64")
                raise ValueError("sensitive payload rejected")
            prefix = f"v3/{self.config.application_id}@{self.config.tenant_id}/devices/"
            if not topic.startswith(prefix) or not re.fullmatch(r"[^/+#]+/up", topic[len(prefix):]):
                raise ValueError("invalid topic")
            data = json.loads(raw.decode("utf-8"))
            if not isinstance(data, dict): raise ValueError("invalid event")
            app = data.get("data", data)
            ids = app["end_device_ids"]
            application, device, eui = ids["application_ids"]["application_id"], ids["device_id"], ids["dev_eui"].upper()
            if application != self.config.application_id or topic[len(prefix):] != device + "/up" or not re.fullmatch(r"[0-9A-F]{16}", eui):
                raise ValueError("device identity mismatch")
            up = app["uplink_message"]
            port = up["f_port"]
            if type(port) is not int or not 1 <= port <= 255: raise ValueError("invalid FPort")
            encoded = up["frm_payload"]
            binary = base64.b64decode(encoded, validate=True)
            record.update(application_id=application, device_id=device, dev_eui=eui, f_port=port,
                          session_key_id=up.get("session_key_id"), frame_counter=up.get("f_cnt"),
                          payload_base64=encoded, payload_sha256=hashlib.sha256(binary).hexdigest(),
                          received_ttn=app.get("received_at"))
            with self.lock: self.stats["by_fport"][str(port)] = self.stats["by_fport"].get(str(port), 0) + 1
            LOG.info("Uplink recibido DevEUI=%s FPort=%d", eui, port)
            meter = self.meters.get(eui)
            if not meter:
                record["classification"] = "unknown_meter"
                with self.lock: self.stats["unknown"] += 1
            elif not meter.enabled:
                record["classification"] = "disabled_meter"
                with self.lock: self.stats["disabled"] += 1
            elif port != 100:
                record["classification"] = {101: "configuration_unparsed", 103: "alarm_unvalidated"}.get(port, "unsupported_fport")
            else:
                try:
                    n = normalize(app, profile=meter.profile)
                    record.update(classification="reading", meter_id=meter.id, reading=asdict(n.reading), warnings=n.warnings)
                    record["reading"]["raw_payload"] = encoded
                    metadata = up.get("rx_metadata", [])
                    latest = metadata[-1] if metadata else {}
                    record["gateway_timestamps"] = [g.time for g in n.gateways]
                    record["gateway_minus_ttn_seconds"] = [str(g.offset_from_ttn_seconds) if g.offset_from_ttn_seconds is not None else None for g in n.gateways]
                    record["meter_minus_ttn_seconds"] = str(n.meter_minus_ttn_seconds) if n.meter_minus_ttn_seconds is not None else None
                    record["rssi"] = latest.get("rssi")
                    record["snr"] = latest.get("snr")
                    with self.lock: self.stats["meters"][meter.id] = {"last_received": received, "rssi": latest.get("rssi"), "snr": latest.get("snr")}
                    LOG.info("Decodificación correcta DevEUI=%s litros=%d m3=%s RSSI=%s SNR=%s", eui,
                             n.reading.volume_liters, n.reading.volume_m3,
                             latest.get("rssi") if isinstance(latest.get("rssi"), (int, float)) else None,
                             latest.get("snr") if isinstance(latest.get("snr"), (int, float)) else None)
                except Exception:
                    with self.lock: self.stats["decode_errors"] += 1
                    raise ValueError("decoder failed") from None
            with self.lock: self.stats["valid"] += 1
        except Exception:
            with self.lock: self.stats["invalid"] += 1
            record["error"] = "invalid_or_sensitive_message"
            LOG.warning("Mensaje inválido o sensible; no se muestra su contenido")
        try:
            self.sink.write(record)
            LOG.info("Captura escrita en el destino configurado; clasificación=%s", record["classification"])
        except Exception:
            with self.lock: self.stats["storage_errors"] += 1; self.stats["dropped"] += 1
            LOG.error("MQTT capture write failed; message lost")
