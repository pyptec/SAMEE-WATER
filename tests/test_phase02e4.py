"""Synthetic 02E.4 regressions; no physical-device assertions."""
import base64
import json
import os
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

from samee_water.config.diagnostics import load_diagnostics
from samee_water.config.meters import ConfigError
from samee_water.web.diagnostics import battery_data, project_diagnostics
from samee_water.web.projection import publish
import yaml


class ConsolidationTests(unittest.TestCase):
    def setUp(self):
        self.start = datetime(2026, 12, 16, 23, 6, 5, tzinfo=timezone.utc)

    def entry(self, counter, field, seconds=0):
        data = {'received_at': '2026-12-16T23:06:04.529233759Z', 'uplink_message': {'last_battery_percentage': field}}
        return self.start + timedelta(seconds=seconds), {'frame_counter': counter, 'raw_mqtt_base64': base64.b64encode(json.dumps(data).encode()).decode()}

    def test_structured_battery_and_repeated_report(self):
        field = {'value': 96.837944, 'received_at': '2026-12-16T23:06:04.529233759Z'}
        result = battery_data([self.entry(2, field), self.entry(3, field, 60)])
        self.assertEqual(result['reported_at'], field['received_at'])
        self.assertEqual(result['percentage'], 96.837944)
        self.assertEqual(result['frame_counter'], 2)
        self.assertIsNone(result['measurement_at'])

    def test_new_report_same_percentage_and_nanosecond_order(self):
        a = {'value': 96.837944, 'received_at': '2026-12-16T23:06:04.529233759Z'}
        b = dict(a, received_at='2026-12-16T23:06:04.529233760Z')
        result = battery_data([self.entry(2, a), self.entry(3, b, 60), self.entry(4, a, 120)])
        self.assertEqual(result['reported_at'], b['received_at'])
        self.assertEqual(result['frame_counter'], 3)

    def test_missing_date_does_not_invent_measurement(self):
        result = battery_data([self.entry(2, {'value': 50}), self.entry(3, 50, 60)])
        self.assertIsNone(result['reported_at'])
        self.assertEqual(result['frame_counter'], 2)

    def test_independent_settings_and_unknown_interval(self):
        entry = self.entry(2, 50)
        now = self.start + timedelta(seconds=5000)
        with patch.dict(os.environ, {}, clear=True):
            a = project_diagnostics([entry], now, {'expected_interval_seconds': 3600, 'low_battery_percent': 60})
            b = project_diagnostics([entry], now, {'expected_interval_seconds': 1000})
            c = project_diagnostics([entry], now)
        self.assertEqual((a['status'], b['status'], c['status']), ('normal', 'sin_comunicacion', 'recibida'))
        self.assertTrue(a['battery_low'])
        self.assertIsNone(b['battery_low'])

    def test_private_yaml_validation(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'diag.yml'
            self.assertEqual(load_diagnostics(path), {})
            path.write_text('meters:\n  m1:\n    expected_interval_seconds: 3600\n  m2:\n    expected_interval_seconds: 7200\n', encoding='utf-8')
            self.assertEqual(load_diagnostics(path)['m2']['expected_interval_seconds'], 7200)
            for text in ('meters:\n  m1:\n    late_factor: 4\n    missing_factor: 2\n', 'meters:\n  m1:\n    low_battery_percent: .nan\n', 'meters:\n  m1: {}\n  m1: {}\n'):
                path.write_text(text, encoding='utf-8')
                with self.assertRaises(ConfigError):
                    load_diagnostics(path)

    def test_projection_uses_each_private_policy(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            meters = [dict(id=f'm{i}', name=f'Medidor {i}', dev_eui=f'{i:016X}', model='W1', enabled=True, profile='LEGACY_TTN', historical_interval_seconds=None, f_port=100) for i in (1, 2)]
            (root/'meters.yml').write_text(yaml.safe_dump({'meters': meters}), encoding='utf-8')
            (root/'diag.yml').write_text('meters:\n  m1:\n    expected_interval_seconds: 3600\n  m2:\n    expected_interval_seconds: 7200\n', encoding='utf-8')
            records = []
            for meter in meters:
                stamp, extra = self.entry(2, 50)
                records.append(json.dumps({**extra, 'classification': 'reading', 'dev_eui': meter['dev_eui'], 'meter_id': meter['id'], 'received_local_utc': stamp.isoformat(), 'reading': {'volume_liters': 1, 'alarms': ['LEAK']}}))
            (root/'uplinks.jsonl').write_text('\n'.join(records)+'\n', encoding='utf-8')
            publish(root/'meters.yml', root, root/'projection.json', diagnostics_path=root/'diag.yml')
            result = json.loads((root/'projection.json').read_text(encoding='utf-8'))['meters']
            self.assertEqual([r['configured_interval_seconds'] for r in result], [3600, 7200])
            self.assertEqual(result[0]['alarms'], ['LEAK'])
