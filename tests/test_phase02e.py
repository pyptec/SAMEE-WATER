"""Tests with synthetic commercial data, never real customer records."""
import json
import base64
import tempfile
import threading
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml
from samee_water.web.admin import update, read_metadata, read_document, inspect, recover
from samee_water.web.projection import publish
from samee_water.web.data_provider import ProjectionProvider
from samee_water.web.data_provider import DataProvider
from samee_water.web.app import create_app
from fastapi.testclient import TestClient


class CommercialTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.config = self.root / 'meters.yml'
        self.config.write_text(yaml.safe_dump({'meters': [dict(id=f'm{i}', name=f'Technical {i}', dev_eui=f'{i+1:016X}', model='W1', enabled=True, profile='LEGACY_TTN', historical_interval_seconds=None, f_port=100) for i in range(10)]}), encoding='utf-8')

    def test_ten_independent_and_persistent(self):
        for i in range(10):
            update(self.config, self.root, f'm{i}', {'name': f'Apartamento {i}', 'location': 'Piso'})
        output = self.root / 'meters.json'
        publish(self.config, self.root, output, self.root / 'metadata.json')
        values = ProjectionProvider(output).snapshot()
        self.assertEqual([v['name'] for v in values], [f'Apartamento {i}' for i in range(10)])
        update(self.config, self.root, 'm0', {'name': 'Nuevo'})
        self.assertEqual(read_metadata(self.root / 'metadata.json')['m1']['name'], 'Apartamento 1')
        self.assertEqual(len(read_document(self.root / 'metadata.json')['audit']), 11)

    def test_invalid_and_lock(self):
        for fields in ({'dev_eui': 'bad'}, {'name': 'a' * 121}, {'name': '\n'}):
            with self.assertRaises(ValueError):
                update(self.config, self.root, 'm0', fields)
        with self.assertRaises(ValueError):
            update(self.config, self.root, 'missing', {'name': 'x'})
        (self.root / '.metadata.lock').touch()
        with self.assertRaises(FileExistsError):
            update(self.config, self.root, 'm0', {'name': 'x'})

    def test_atomic_failure_keeps_old_metadata(self):
        update(self.config, self.root, 'm0', {'name': 'old'})
        with patch('samee_water.web.admin.os.replace', side_effect=OSError('synthetic')):
            with self.assertRaises(OSError):
                update(self.config, self.root, 'm0', {'name': 'new'})
        self.assertEqual(read_metadata(self.root / 'metadata.json')['m0']['name'], 'old')
        self.assertEqual(len(read_document(self.root / 'metadata.json')['audit']), 1)

    def test_failure_after_replace_has_matching_audit(self):
        with patch('samee_water.web.admin.sync_directory', side_effect=OSError('synthetic')):
            with self.assertRaises(OSError):
                update(self.config, self.root, 'm0', {'name': 'new'})
        doc = read_document(self.root / 'metadata.json')
        self.assertEqual(doc['meters']['m0']['name'], 'new')
        self.assertEqual(doc['audit'][-1]['new']['name'], 'new')
        self.assertEqual(doc['audit'][-1]['result'], 'committed')

    def test_reset_and_legacy_compatibility(self):
        (self.root / 'metadata.json').write_text(json.dumps({'m0': {'name': 'old'}}), encoding='utf-8')
        self.assertEqual(inspect(self.config, self.root, 'm0')['commercial']['name'], 'old')
        update(self.config, self.root, 'm0', {}, reset=True)
        self.assertEqual(inspect(self.config, self.root, 'm0')['commercial'], {})
        doc = read_document(self.root / 'metadata.json')
        self.assertEqual(doc['audit'][-1]['previous'], {'name': 'old'})
        self.assertEqual(doc['audit'][-1]['new'], {})
        publish(self.config, self.root, self.root / 'projection.json', self.root / 'metadata.json')
        self.assertEqual(ProjectionProvider(self.root / 'projection.json').snapshot()[0]['name'], 'Technical 0')

    def test_audit_write_failure_preserves_old_document(self):
        update(self.config, self.root, 'm0', {'name': 'old'})
        with patch('samee_water.web.admin.json.dumps', side_effect=OSError('synthetic audit serialization failure')):
            with self.assertRaises(OSError):
                update(self.config, self.root, 'm0', {'name': 'new'})
        doc = read_document(self.root / 'metadata.json')
        self.assertEqual(doc['meters']['m0']['name'], 'old')
        self.assertEqual(len(doc['audit']), 1)

    def test_recover_discards_uncommitted_temporary_file(self):
        update(self.config, self.root, 'm0', {'name': 'old'})
        (self.root / '.metadata-incomplete.tmp').write_text('{', encoding='utf-8')
        self.assertEqual(recover(self.root)['uncommitted_discarded'], 1)
        self.assertEqual(read_document(self.root / 'metadata.json')['meters']['m0']['name'], 'old')

    def test_concurrent_writers_do_not_lose_a_committed_change(self):
        barrier = threading.Barrier(2)
        succeeded = []
        rejected = []
        def worker(index):
            barrier.wait()
            try:
                update(self.config, self.root, f'm{index}', {'name': f'value{index}'})
                succeeded.append(index)
            except FileExistsError:
                rejected.append(index)
        threads = [threading.Thread(target=worker, args=(index,)) for index in (0, 1)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        doc = read_document(self.root / 'metadata.json')
        self.assertEqual(len(succeeded) + len(rejected), 2)
        for index in succeeded:
            self.assertEqual(doc['meters'][f'm{index}']['name'], f'value{index}')
        self.assertEqual(len(doc['audit']), len(succeeded))

    def test_html_escaping_in_dashboard(self):
        node = shutil.which('node')
        if not node:
            self.skipTest('Node no disponible para ejecutar la función de escape')
        source = (Path(__file__).resolve().parents[1] / 'dashboard/js/app.js').read_text(encoding='utf-8')
        escape_line = next(line for line in source.splitlines() if line.startswith('const esc='))
        result = subprocess.run([node, '-e', escape_line + "\nprocess.stdout.write(esc('<img src=x onerror=alert(1)>'));"], capture_output=True, text=True, check=True)
        self.assertEqual(result.stdout, '&lt;img src=x onerror=alert(1)&gt;')
        self.assertIn('esc(m.name)', source)
        self.assertIn('val(v||null)', source)

    def test_battery_repeat_and_private_fields(self):
        def record(hour, counter, battery):
            event = {'uplink_message': {'last_battery_percentage': battery, 'session_key_id': 'secret'}}
            return {'classification': 'reading', 'dev_eui': '0000000000000001', 'meter_id': 'm0', 'received_local_utc': f'2026-01-01T{hour:02}:00:00+00:00', 'frame_counter': counter, 'reading': {'volume_liters': 341, 'alarms': ['DRY_PIPE']}, 'raw_mqtt_base64': base64.b64encode(json.dumps(event).encode()).decode()}
        records = [record(0, 2, 96.837944), record(8, 3, 96.837944), record(9, 4, 110)]
        (self.root / 'uplinks.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in records), encoding='utf-8')
        item = DataProvider(self.config, self.root, cache_seconds=0, private_diagnostics=True).snapshot()[0]
        self.assertEqual(item['battery']['frame_counter'], 2)
        self.assertEqual(item['battery']['first_observed_utc'], '2026-01-01T00:00:00+00:00')
        self.assertEqual(item['observed_interval_seconds'], 3600)
        self.assertEqual(item['observed_interval_count'], 2)
        self.assertEqual(item['alarms'], ['DRY_PIPE'])
        self.assertNotIn('secret', json.dumps(item))
        self.assertNotIn('raw_mqtt_base64', item)

    def test_device_id_requires_matching_meter_and_eui(self):
        def rec(eui, meter_id, device_id, hour):
            return {'classification': 'reading', 'dev_eui': eui, 'meter_id': meter_id, 'device_id': device_id, 'received_local_utc': f'2026-01-01T{hour:02}:00:00+00:00', 'reading': {'volume_liters': 1}}
        records = [rec('0000000000000001', 'm0', 'ttn-device-1', 0), rec('0000000000000001', 'm1', 'wrong-meter', 1), rec('0000000000000002', 'm0', 'wrong-eui', 2)]
        (self.root / 'uplinks.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in records), encoding='utf-8')
        values = DataProvider(self.config, self.root, cache_seconds=0).snapshot()
        self.assertEqual(values[0]['device_id_ttn'], 'ttn-device-1')
        self.assertIsNone(values[1]['device_id_ttn'])
        self.assertIsNone(values[2]['device_id_ttn'])

    def test_personalization_survives_new_application(self):
        update(self.config, self.root, 'm0', {'name': 'Apartamento 101', 'location': 'Primer piso', 'description': 'Medidor independiente', 'reference': 'AP-101'})
        output = self.root / 'projection.json'
        publish(self.config, self.root, output, self.root / 'metadata.json')
        for _ in range(2):
            client = TestClient(create_app(ProjectionProvider(output)))
            result = client.get('/api/v0/medidores/m0').json()
            self.assertEqual(result['name'], 'Apartamento 101')
            self.assertEqual(result['technical_name'], 'Technical 0')
            self.assertEqual(result['location'], 'Primer piso')
            self.assertEqual(client.get('/api/v0/medidores/m1').json()['name'], 'Technical 1')

    def test_two_independent_processes(self):
        code = """import sys,time
from pathlib import Path
from samee_water.web.admin import update
cfg,root,meter,name,gate=sys.argv[1:]
while not Path(gate).exists(): time.sleep(.002)
try:
 update(cfg,root,meter,{'name':name})
except FileExistsError:
 sys.exit(73)
"""
        for same_meter in (False, True):
            gate = self.root / 'gate'
            if gate.exists():
                gate.unlink()
            before = len(read_document(self.root / 'metadata.json')['audit'])
            processes = [subprocess.Popen([sys.executable, '-c', code, str(self.config), str(self.root), 'm0' if same_meter else f'm{i}', f'run{same_meter}-{i}', str(gate)]) for i in range(2)]
            gate.touch()
            codes = [p.wait(timeout=30) for p in processes]
            self.assertTrue(all(code in (0, 73) for code in codes), codes)
            self.assertIn(0, codes)
            doc = read_document(self.root / 'metadata.json')
            events = doc['audit'][before:]
            self.assertEqual(len(events), codes.count(0))
            for event in events:
                self.assertEqual(event['result'], 'committed')
            for meter in {event['meter_id'] for event in events}:
                self.assertEqual(doc['meters'][meter], [event for event in events if event['meter_id'] == meter][-1]['new'])
