"""Local laboratory receiver; prints diagnostic snapshot on exit."""
import argparse
import json
import logging
import signal
import threading
import time
from samee_water.config.meters import load_meters
from .capture import JsonlSink
from .mqtt_config import load_config
from .mqtt_service import Receiver, preflight
from .logging_utils import UTCJSONFormatter


def main():
    parser = argparse.ArgumentParser(description="SAMEE-WATER MQTT receiver")
    parser.add_argument("--mqtt", required=True)
    parser.add_argument("--meters", required=True)
    parser.add_argument("--duration-seconds", type=float, default=None,
                        help="Stop after this many seconds; omit for continuous reception")
    parser.add_argument("--status-interval-seconds", type=float, default=60,
                        help="Diagnostic interval in seconds (default: 60)")
    parser.add_argument("--preflight", action="store_true", help="Check DNS, TCP and TLS before starting MQTT")
    args = parser.parse_args()
    if args.duration_seconds is not None and not 0 < args.duration_seconds < float("inf"):
        parser.error("--duration-seconds must be a finite positive number")
    if not 0 < args.status_interval_seconds < float("inf"):
        parser.error("--status-interval-seconds must be a finite positive number")
    cfg = load_config(args.mqtt)
    secret = cfg.password()
    handler = logging.StreamHandler()
    handler.setFormatter(UTCJSONFormatter(secret))
    logging.basicConfig(level=getattr(logging, cfg.log_level), handlers=[handler])
    logging.info("Configuración MQTT y credencial cargadas; inicio del receptor")
    if args.preflight:
        # Check presence before network access; do not print the value.
        outcome = preflight(cfg.host, cfg.port, cfg.connect_timeout)
        logging.info("Diagnóstico previo DNS/TCP/TLS: %s", outcome)
        if outcome != "TLS_OK":
            raise SystemExit("Diagnóstico de red fallido: " + outcome)
    receiver = Receiver(cfg, load_meters(args.meters), JsonlSink(cfg.capture_path, cfg.capture_max_bytes, cfg.capture_backups))
    stop = threading.Event()
    signal.signal(signal.SIGINT, lambda *_: stop.set())
    if hasattr(signal, "SIGTERM"): signal.signal(signal.SIGTERM, lambda *_: stop.set())
    receiver.start()
    deadline = None if args.duration_seconds is None else time.monotonic() + args.duration_seconds
    try:
        while not stop.is_set():
            remaining = None if deadline is None else max(0, deadline - time.monotonic())
            wait = args.status_interval_seconds if remaining is None else min(args.status_interval_seconds, remaining)
            if wait <= 0 or stop.wait(wait):
                break
            if deadline is not None and time.monotonic() >= deadline:
                break
            snap = receiver.snapshot()
            logging.info("Resumen MQTT estado=%s recibidos=%d válidos=%d inválidos=%d descartados=%d cola=%d",
                         snap["state"], snap["received"], snap["valid"], snap["invalid"], snap["dropped"], snap["queue_size"])
    finally:
        receiver.stop()
        print(json.dumps(receiver.snapshot(), ensure_ascii=True).replace(secret, '[REDACTED]'))


if __name__ == "__main__":
    main()
