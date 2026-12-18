"""Offline/simulated MQTT tests. No external broker or TTN connection."""
import base64
import copy
import json
import os
import subprocess
import signal
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock, patch
import yaml

from samee_water.config.meters import ConfigError, Meter
from samee_water.ingestion.capture import JsonlSink
from samee_water.ingestion.mqtt_config import load_config
from samee_water.ingestion.mqtt_service import Receiver, preflight

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests/fixtures/axioma_uplink.json"


class MemorySink:
    def __init__(self): self.records = []
    def write(self, record): self.records.append(record)


class MQTTTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.data = yaml.safe_load((ROOT / "config/mqtt.example.yml").read_text(encoding="utf-8"))
        self.data.update(application_id="medidor-agua-jp", tenant_id="ttn", username="x",
                         topic="v3/medidor-agua-jp@ttn/devices/+/up", capture_path=str(Path(self.tmp.name)/"data.jsonl"))
        self.path = Path(self.tmp.name)/"config.yml"; self.save()
        self.config = load_config(self.path)
        self.meter = Meter("one", "One", "8C83FC0500935731", "W1", True, "LEGACY_TTN", None, 100)
        self.client = MagicMock(); self.client.subscribe.return_value = (0, 1)
        self.sink = MemorySink(); self.receiver = Receiver(self.config, [self.meter], self.sink, self.client)
        self.event = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.topic = "v3/medidor-agua-jp@ttn/devices/calle3sur-103-nuevo/up"

    def save(self): self.path.write_text(yaml.safe_dump(self.data), encoding="utf-8")
    def process(self, data=None, topic=None):
        raw=json.dumps(data if data is not None else self.event).encode()
        self.receiver.process("2026-01-01T00:00:00+00:00", topic or self.topic, raw)
        return self.sink.records[-1]

    def test_valid_config_and_ten_meters(self):
        self.assertEqual(self.config.topic, self.data["topic"])
        meters=[Meter(str(i), str(i), f"{i:016X}", "W1", True, "LEGACY_TTN", None, 100) for i in range(10)]
        self.assertEqual(len(Receiver(self.config, meters, self.sink, self.client).meters), 10)

    def test_ten_meter_messages_are_independent(self):
        for i in range(10):
            e=copy.deepcopy(self.event)
            eui=f"{i:016X}"
            e["end_device_ids"]["dev_eui"]=eui
            profile="W1_EXTENDED_V018" if i % 2 else "LEGACY_TTN"
            self.receiver.meters[eui]=Meter(str(i),str(i),eui,"W1",True,profile,None,100)
            r=self.process(e)
            self.assertEqual(r["meter_id"],str(i))
            self.assertEqual(r["reading"]["profile"],profile)
        self.assertEqual(len(self.receiver.snapshot()["meters"]),10)

    def test_bad_configuration(self):
        for key, value in (("tls",False),("topic","#"),("port",0),("reconnect_min",1000),("queue_capacity",0),("password_env","foo bar")):
            with self.subTest(key=key):
                old=self.data[key]; self.data[key]=value; self.save()
                with self.assertRaises(ConfigError): load_config(self.path)
                self.data[key]=old

    def test_missing_password_and_tls(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(ConfigError): self.receiver.start()
        with patch.dict(os.environ,{"TTN_API_KEY":"a-secret"}):
            self.receiver.start(); self.receiver.stop()
        ctx=self.client.tls_set_context.call_args.args[0]
        self.assertTrue(ctx.check_hostname)
        self.assertNotEqual(ctx.verify_mode, 0)
        self.client.username_pw_set.assert_called_once_with("x","a-secret")

    def test_subscription_reconnection_and_suback(self):
        ok=SimpleNamespace(is_failure=False)
        self.receiver._on_connect(self.client,None,None,ok,None)
        self.client.subscribe.assert_called_with(self.config.topic,qos=0)
        self.assertEqual(self.receiver.snapshot()["state"],"connected_pending_suback")
        self.receiver._on_subscribe(self.client,None,1,[ok],None)
        self.assertIsNotNone(self.receiver.snapshot()["last_subscribed"])
        self.receiver._on_disconnect(self.client,None,None,ok,None)
        self.receiver._on_connect(self.client,None,None,ok,None)
        self.assertEqual(self.client.subscribe.call_count,2)
        self.assertEqual(self.receiver.snapshot()["reconnections"],1)
        self.assertEqual(len(self.receiver.snapshot()["disconnect_intervals"]),1)

    def test_real_fixture_and_identity(self):
        record=self.process()
        self.assertEqual(record["classification"],"reading")
        self.assertEqual(record["reading"]["volume_liters"],341)
        self.assertEqual(base64.b64decode(record["raw_mqtt_base64"]),json.dumps(self.event).encode())
        self.assertEqual(record["dev_eui"],self.meter.dev_eui)
        self.assertEqual(record['received_ttn'],self.event['received_at'])
        self.assertEqual(record['received_local_utc'],'2026-01-01T00:00:00+00:00')
        self.assertEqual(record['gateway_timestamps'],[self.event['uplink_message']['rx_metadata'][0]['time']])
        self.assertEqual(record['reading']['meter_timestamp_unix'],1797432993)
        self.assertEqual(self.receiver.snapshot()["meters"]["one"]["rssi"],-28)

    def test_other_ports_sessions_and_unknown(self):
        for port, classification in ((101,"configuration_unparsed"),(103,"alarm_unvalidated"),(12,"unsupported_fport")):
            e=copy.deepcopy(self.event); e["uplink_message"]["f_port"]=port
            with self.subTest(port=port): self.assertEqual(self.process(e)["classification"],classification)
        a=copy.deepcopy(self.event); b=copy.deepcopy(self.event)
        a["uplink_message"]["session_key_id"]="first"; b["uplink_message"]["session_key_id"]="second"
        self.assertNotEqual(self.process(a)["session_key_id"],self.process(b)["session_key_id"])
        a["end_device_ids"]["dev_eui"]="0000000000000001"
        self.assertEqual(self.process(a)["classification"],"unknown_meter")
        self.receiver.meters[self.meter.dev_eui]=Meter("one","One",self.meter.dev_eui,"W1",False,"LEGACY_TTN",None,100)
        self.assertEqual(self.process()["classification"],"disabled_meter")

    def test_invalid_messages_secret_and_storage_error(self):
        self.receiver.process("now",self.topic,b"not-json")
        self.assertEqual(self.sink.records[-1]["classification"],"invalid")
        self.receiver.process("now",self.topic,b'{"password":"topsecret"}')
        self.assertNotIn("raw_mqtt_base64",self.sink.records[-1])
        self.assertEqual(self.process({})["classification"],"invalid")
        self.assertEqual(self.process(topic="bad/topic")["classification"],"invalid")
        self.receiver.sink=MagicMock(); self.receiver.sink.write.side_effect=OSError("secret")
        with self.assertLogs("samee_water.ingestion.mqtt_service",level="ERROR") as logs:
            self.receiver.process("now",self.topic,b"{}")
        self.assertNotIn("secret",str(logs.output))
        self.assertEqual(self.receiver.snapshot()["storage_errors"],1)

    def test_queue_limit_and_oversize(self):
        self.receiver.queue=__import__("queue").Queue(1)
        self.receiver._on_message(None,None,SimpleNamespace(payload=b"{}",topic=self.topic))
        with self.assertLogs("samee_water.ingestion.mqtt_service",level="ERROR"):
            self.receiver._on_message(None,None,SimpleNamespace(payload=b"{}",topic=self.topic))
        with self.assertLogs("samee_water.ingestion.mqtt_service",level="WARNING"):
            self.receiver._on_message(None,None,SimpleNamespace(payload=b"x"*(self.config.max_message_bytes+1),topic=self.topic))
        self.assertEqual(self.receiver.snapshot()["dropped"],2)

    def test_rotation(self):
        path=Path(self.tmp.name)/"rotate.jsonl"; sink=JsonlSink(path,60,2)
        for i in range(6): sink.write({"item":i,"payload":"x"*20})
        self.assertTrue(Path(str(path)+".1").exists())
        self.assertTrue(Path(str(path)+".2").exists())
        self.assertFalse(Path(str(path)+".3").exists())

    def test_duration_argument_rejects_invalid_values(self):
        for value in ("0", "-1", "nan", "inf"):
            with self.subTest(value=value):
                result = subprocess.run([sys.executable, "-m", "samee_water.ingestion", "--mqtt", "unused", "--meters", "unused", "--duration-seconds", value], capture_output=True, text=True)
                self.assertEqual(result.returncode, 2)
                self.assertIn("finite positive", result.stderr)

    def test_duration_invokes_controlled_stop(self):
        from samee_water.ingestion import __main__ as cli
        mock_receiver = MagicMock()
        mock_receiver.snapshot.return_value = dict(state='stopped',received=0,valid=0,invalid=0,dropped=0,queue_size=0)
        with patch.object(sys, "argv", ["receiver", "--mqtt", "file", "--meters", "file", "--duration-seconds", "0.001"]), \
             patch.object(cli, "load_config", return_value=self.config), patch.object(cli, "load_meters", return_value=[]), \
             patch.object(cli, "JsonlSink"), patch.object(cli, "Receiver", return_value=mock_receiver), \
             patch("builtins.print"), patch.dict(os.environ, {'TTN_API_KEY':'test-only-secret'}):
            cli.main()
        mock_receiver.start.assert_called_once()
        mock_receiver.stop.assert_called_once()

    def test_preflight_classifies_dns_tcp_tls(self):
        with patch('samee_water.ingestion.mqtt_service.socket.getaddrinfo', side_effect=OSError):
            self.assertEqual(preflight('example.invalid',8883,1), 'DNS_ERROR')
        with patch('samee_water.ingestion.mqtt_service.socket.getaddrinfo'), \
             patch('samee_water.ingestion.mqtt_service.socket.create_connection', side_effect=OSError):
            self.assertEqual(preflight('example.invalid',8883,1), 'TCP_ERROR')
        with patch('samee_water.ingestion.mqtt_service.socket.getaddrinfo'), \
             patch('samee_water.ingestion.mqtt_service.socket.create_connection') as connect, \
             patch('samee_water.ingestion.mqtt_service.ssl.create_default_context') as context:
            context.return_value.wrap_socket.side_effect = OSError()
            self.assertEqual(preflight('example.invalid',8883,1), 'TLS_ERROR')
            context.return_value.wrap_socket.side_effect = None
            self.assertEqual(preflight('example.invalid',8883,1), 'TLS_OK')

    def test_diagnostics_show_event_not_secret(self):
        self.receiver._password = 'very-secret-value'
        with self.assertLogs('samee_water.ingestion.mqtt_service', level='INFO') as logs:
            self.process()
            self.receiver.process('now', self.topic, b'{"password":"very-secret-value"}')
            self.receiver._on_connect_fail(None, None)
        text = ' '.join(logs.output)
        self.assertIn('DevEUI=8C83FC0500935731', text)
        self.assertIn('litros=341', text)
        self.assertIn('DNS, TCP o TLS', text)
        self.assertNotIn('very-secret-value', text)

    def test_periodic_summary(self):
        from samee_water.ingestion import __main__ as cli
        receiver = MagicMock()
        receiver.snapshot.return_value = dict(state='connected',received=1,valid=1,invalid=0,dropped=0,queue_size=0)
        with patch.object(sys,'argv',['receiver','--mqtt','file','--meters','file','--duration-seconds','0.025','--status-interval-seconds','0.005']), \
             patch.object(cli,'load_config',return_value=self.config), patch.object(cli,'load_meters',return_value=[]), \
             patch.object(cli,'JsonlSink'), patch.object(cli,'Receiver',return_value=receiver), patch('builtins.print'), \
             patch.object(cli.time, 'monotonic', side_effect=[0, 0, 0.005, 0.005, 0.03]), \
             patch.object(cli.threading, 'Event') as event, \
             patch.dict(os.environ, {'TTN_API_KEY':'test-only-secret'}), \
             self.assertLogs(level='INFO') as logs:
            event.return_value.is_set.return_value = False
            event.return_value.wait.return_value = False
            cli.main()
        self.assertTrue(any('Resumen MQTT' in line for line in logs.output))
        receiver.stop.assert_called_once()

    def test_raspberry_config_preparation_does_not_overwrite(self):
        destination = Path(self.tmp.name) / 'raspberry'
        command = [sys.executable, str(ROOT / 'scripts/prepare_raspberry_config.py'), '--destination', str(destination)]
        first = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(first.returncode, 0, first.stderr)
        cfg = load_config(destination / 'mqtt.yml')
        from samee_water.config.meters import load_meters
        meters = load_meters(destination / 'medidores.yml')
        self.assertEqual((cfg.host, cfg.port, cfg.capture_path), ('nam1.cloud.thethings.network', 8883, '/var/lib/samee-water/captures/uplinks.jsonl'))
        self.assertEqual((cfg.capture_max_bytes,cfg.capture_backups),(8388608,3))
        self.assertEqual((len(meters), sum(m.enabled for m in meters)), (10, 1))
        before = (destination / 'mqtt.yml').read_bytes()
        second = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(second.returncode, 0)
        self.assertEqual((destination / 'mqtt.yml').read_bytes(), before)

    def test_structured_utc_logging_redacts_secret(self):
        import logging
        from samee_water.ingestion.logging_utils import UTCJSONFormatter
        record = logging.LogRecord('example', logging.INFO, '', 1, 'password %s', ('secret-synthetic',), None)
        result = json.loads(UTCJSONFormatter('secret-synthetic').format(record))
        self.assertTrue(result['timestamp'].endswith('+00:00'))
        self.assertNotIn('secret-synthetic', result['message'])
        self.assertIn('[REDACTED]', result['message'])

    def test_refused_connack_and_suback(self):
        denied=SimpleNamespace(is_failure=True)
        with self.assertLogs('samee_water.ingestion.mqtt_service', level='ERROR'):
            self.receiver._on_connect(self.client,None,None,denied,None)
        self.assertEqual(self.receiver.snapshot()['state'], 'connection_refused')
        with self.assertLogs('samee_water.ingestion.mqtt_service', level='ERROR'):
            self.receiver._on_subscribe(self.client,None,1,[denied],None)
        self.assertEqual(self.receiver.snapshot()['state'], 'subscription_error')

    def test_worker_drains_queue_on_stop(self):
        self.receiver.queue.put(('now', self.topic, json.dumps(self.event).encode()))
        self.receiver.stopping.set()
        self.receiver._work()
        self.assertEqual(self.receiver.queue.qsize(), 0)
        self.assertEqual(self.sink.records[-1]['classification'], 'reading')

    def test_sigterm_handler_stops_receiver(self):
        from samee_water.ingestion import __main__ as cli
        handlers = {}
        receiver = MagicMock()
        receiver.snapshot.return_value = {}
        receiver.start.side_effect = lambda: handlers[signal.SIGTERM](signal.SIGTERM, None)
        with patch.object(sys, 'argv', ['receiver','--mqtt','file','--meters','file']), \
             patch.object(cli, 'load_config', return_value=self.config), patch.object(cli, 'load_meters', return_value=[]), \
             patch.object(cli, 'JsonlSink'), patch.object(cli, 'Receiver', return_value=receiver), \
             patch.object(cli.signal, 'signal', side_effect=lambda sig, cb: handlers.update({sig: cb})), \
             patch.dict(os.environ, {'TTN_API_KEY':'test-only-secret'}), patch('builtins.print'):
            cli.main()
        receiver.stop.assert_called_once()
