"""Offline tests: preparation does not modify or start the MQTT receiver."""
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

from samee_water.config.lorawan import load_lorawan, DEFAULT_TTN_CONFIG
from samee_water.config.meters import ConfigError
from samee_water.ingestion.provider_contract import NormalizedUplink


class ProviderPreparationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / 'lorawan.yml'

    def write(self, text):
        self.path.write_text(text, encoding='utf-8')

    def test_missing_and_explicit_ttn(self):
        default = load_lorawan(self.path)
        self.assertEqual((default.provider, default.config_file), ('ttn', DEFAULT_TTN_CONFIG))
        self.assertIs(default.require_implemented(), default)
        self.write('lorawan:\n  provider: ttn\n  providers:\n    ttn:\n      config_file: /etc/samee-water/mqtt.yml\n')
        self.assertEqual(load_lorawan(self.path), default)

    def test_example_and_future_providers(self):
        example = Path(__file__).resolve().parents[1] / 'config/lorawan.example.yml'
        text = example.read_text(encoding='utf-8')
        self.assertNotIn('password', text.lower())
        for provider in ('aws', 'chirpstack'):
            self.write(text.replace('provider: ttn', 'provider: '+provider))
            selected = load_lorawan(self.path)
            self.assertEqual(selected.provider, provider)
            with self.assertRaises(NotImplementedError):
                selected.require_implemented()

    def test_invalid_and_ambiguous_yaml(self):
        inputs = [
            'lorawan: [broken',
            'lorawan:\n  provider: other\n  providers: {}\n',
            'lorawan:\n  provider: ttn\n  provider: aws\n  providers: {}\n',
            'lorawan:\n  provider: ttn\n  providers:\n    ttn:\n      config_file: ../mqtt.yml\n',
            'lorawan:\n  provider: ttn\n  providers:\n    ttn:\n      config_file: /etc/samee-water/mqtt.yml\n      password: secret\n',
            'lorawan:\n  provider: aws\n  providers:\n    aws:\n      config_file: /etc/samee-water/aws.yml\n      region: INVALID\n',
            'a' * 65537,
        ]
        for value in inputs:
            with self.subTest(value=value):
                self.write(value)
                with self.assertRaises(ConfigError):
                    load_lorawan(self.path)

    def test_contract_preserves_optional_values_offline(self):
        with patch('socket.create_connection', side_effect=AssertionError('unexpected network')):
            item = NormalizedUplink('ttn', 'device-1', b'abc', datetime.now(timezone.utc), dev_eui='0000000000000001', frame_counter=0, f_port=100, rssi=-9, metadata={'synthetic': True}, warnings=('UNVALIDATED',))
            self.assertEqual(item.frame_counter, 0)
            self.assertIsNone(item.received_provider)
            self.assertEqual(item.metadata, {'synthetic': True})
            self.assertEqual(item.raw_payload, b'abc')
            with self.assertRaises(ValueError):
                NormalizedUplink('aws', 'id', b'data', datetime.now())
            with self.assertRaises(ValueError):
                NormalizedUplink('invalid', 'id', b'data', datetime.now(timezone.utc))
