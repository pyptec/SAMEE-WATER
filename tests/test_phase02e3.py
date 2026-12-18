"""Synthetic diagnostics: no network and no real MQTT capture data."""
import base64
import json
import os
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

import yaml
from samee_water.web.diagnostics import battery_data, intervals, project_diagnostics
from samee_water.web.data_provider import DataProvider
from samee_water.web.projection import publish


class DiagnosticTests(unittest.TestCase):
    def setUp(self):
        self.start = datetime(2026, 12, 16, 23, 6, 4, 801130, tzinfo=timezone.utc)

    def entry(self, seconds, counter, session='synthetic', value=None, report='2026-12-16T23:06:04.529233759Z'):
        uplink = {} if value is None else {'last_battery_percentage': value}
        raw = json.dumps({'received_at': report, 'uplink_message': uplink}).encode()
        return (self.start + timedelta(seconds=seconds), {'frame_counter': counter, 'session_key_id': session, 'raw_mqtt_base64': base64.b64encode(raw).decode()})

    def test_battery_repeat_and_original_uncertainty(self):
        first = self.entry(0, 2, value=96.837944)
        repeat = self.entry(28801.443348, 3, value=96.837944, report='2026-12-17T07:06:06Z')
        battery = battery_data([first, repeat])
        self.assertEqual(battery['percentage'], 96.837944)
        self.assertEqual(battery['first_observed_provider_utc'], '2026-12-16T23:06:04.529233759Z')
        self.assertEqual(battery['frame_counter'], 2)
        self.assertIsNone(battery['reported_at'])
        self.assertEqual(battery['availability'], 'reported_original_date_unknown')

    def test_invalid_and_absent_battery(self):
        for value in (-1, 101, True, '96', float('inf'), float('nan')):
            self.assertIsNone(battery_data([self.entry(0, 1, value=value)]))
        self.assertIsNone(battery_data([self.entry(0, 1)]))

    def test_intervals_duplicates_order_reset_and_session(self):
        entries = [self.entry(0, 2), self.entry(3, 2), self.entry(10, 3), self.entry(20, 1, 'new'), self.entry(30, 2, 'new'), self.entry(40, 0, 'new'), self.entry(50, 1, 'new')]
        self.assertEqual(intervals(entries), [])
        self.assertEqual(intervals([self.entry(0, 2), self.entry(3, 2), self.entry(10, 3)]), [10])
        self.assertEqual(intervals([self.entry(0, 2, 'one'), self.entry(10, 3, 'one'), self.entry(20, 1, 'two'), self.entry(30, 2, 'two')]), [10])
        self.assertEqual(intervals([self.entry(0, 3), self.entry(10, 2)]), [])
        self.assertEqual(intervals([self.entry(0, 2, 'one'), self.entry(10, 3, 'two')]), [])

    def test_estimate_and_configurable_status(self):
        entries = [self.entry(0, 2), self.entry(28801.443348, 3)]
        with patch.dict(os.environ, {}, clear=True):
            result = project_diagnostics(entries, now=self.start + timedelta(days=20))
        self.assertEqual(result['status'], 'recibida')
        self.assertEqual(result['estimate_basis'], 'observado_preliminar')
        self.assertAlmostEqual(result['observed_interval_seconds'], 28801.443348)
        self.assertIsNotNone(result['next_estimated_at'])
        with patch.dict(os.environ, {}, clear=True):
            duplicate = project_diagnostics(entries + [self.entry(30000, 3)], now=self.start + timedelta(days=20))
        self.assertEqual(duplicate['next_estimated_at'], result['next_estimated_at'])
        with patch.dict(os.environ, {'SAMEE_DIAG_EXPECTED_SECONDS': '3600'}, clear=True):
            self.assertEqual(project_diagnostics([self.entry(0, 1)], now=self.start + timedelta(seconds=6000))['status'], 'atrasada')
            self.assertEqual(project_diagnostics([self.entry(0, 1)], now=self.start + timedelta(seconds=12000))['status'], 'sin_comunicacion')
            self.assertEqual(project_diagnostics([self.entry(0, 1)], now=self.start + timedelta(seconds=60))['status'], 'normal')
        with patch.dict(os.environ, {'SAMEE_DIAG_EXPECTED_SECONDS': '-1'}, clear=True):
            with self.assertRaises(ValueError):
                project_diagnostics(entries)
        with patch.dict(os.environ, {}, clear=True):
            many = [self.entry(i * 100, i + 1) for i in range(4)]
            result = project_diagnostics(many, now=self.start + timedelta(seconds=301))
            self.assertEqual(result['representative_interval_seconds'], 100)
            self.assertEqual(result['observed_interval_count'], 3)
            self.assertEqual(result['estimate_basis'], 'observado')

    def test_projection_ten_meters_no_private_data(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            meters = [dict(id=f'm{i}', name=f'Medidor {i}', dev_eui=f'{i+1:016X}', model='W1', enabled=True, profile='LEGACY_TTN', historical_interval_seconds=None, f_port=100) for i in range(10)]
            config = root / 'meters.yml'
            config.write_text(yaml.safe_dump({'meters': meters}), encoding='utf-8')
            records = []
            for i in range(10):
                stamp, extra = self.entry(0, 2, value=96.8)
                rec = {**extra, 'classification': 'reading', 'dev_eui': f'{i+1:016X}', 'meter_id': f'm{i}', 'received_local_utc': stamp.isoformat(), 'topic': 'v3/synthetic/devices/test/up', 'rssi': float('nan') if i == 0 else -9, 'snr': 13.2, 'reading': {'volume_liters': 341, 'alarms': ['DRY_PIPE', 'UNKNOWN_CODE']}, 'warnings': ['PROFILE_NOT_PHYSICALLY_VALIDATED'], 'gateway_timestamps': ['secret-do-not-project'], 'session_key_id': 'secret-session'}
                records.append(json.dumps(rec))
            (root/'uplinks.jsonl').write_text('\n'.join(records)+'\n', encoding='utf-8')
            direct = DataProvider(config, root, cache_seconds=0).snapshot()
            self.assertNotIn('battery', direct[0])
            output = root/'projection.json'
            publish(config, root, output)
            document = json.loads(output.read_text(encoding='utf-8'))
            self.assertEqual(len(document['meters']), 10)
            item = document['meters'][0]
            self.assertIsNone(item['rssi'])
            self.assertEqual(item['snr'], 13.2)
            self.assertEqual(item['alarms'], ['DRY_PIPE', 'UNKNOWN_CODE'])
            self.assertEqual(item['provider'], 'TTN')
            self.assertNotIn('secret-session', output.read_text(encoding='utf-8'))
            self.assertNotIn('secret-do-not-project', output.read_text(encoding='utf-8'))

    def test_alarm_availability_and_time_differences(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            config = root/'meters.yml'
            config.write_text(yaml.safe_dump({'meters':[dict(id='m1', name='synthetic', dev_eui='0000000000000001', model='W1', enabled=True, profile='LEGACY_TTN', historical_interval_seconds=None, f_port=100)]}), encoding='utf-8')
            base = {'classification':'reading', 'meter_id':'m1', 'dev_eui':'0000000000000001', 'received_local_utc':self.start.isoformat(), 'meter_minus_ttn_seconds':'-572.177827807', 'gateway_minus_ttn_seconds':['1073.421172193'], 'gateway_timestamps':['2026-12-17T07:06:06.244478Z'], 'reading':{'volume_liters':341}}
            capture = root/'uplinks.jsonl'
            for alarms, unknown, expected in [(None, False, 'unavailable'), ([], False, 'none_reported'), ([], True, 'unknown'), (['DRY_PIPE'], False, 'interpreted')]:
                reading = {'volume_liters':341, 'unknown_operating_code':unknown}
                if alarms is not None:
                    reading['alarms'] = alarms
                capture.write_text(json.dumps({**base,'reading':reading})+'\n', encoding='utf-8')
                result = DataProvider(config, root, cache_seconds=0, private_diagnostics=True).snapshot()[0]
                self.assertEqual(result['alarm_state'], expected)
                self.assertEqual(result['meter_minus_ttn_seconds'], '-572.177827807')
                self.assertEqual(result['gateway_minus_ttn_seconds'], ['1073.421172193'])
