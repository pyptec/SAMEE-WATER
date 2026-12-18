"""Bounded read-only projection of receiver JSONL records."""
import json
import base64
import binascii
import re
import threading
import time
from datetime import datetime, timezone
from pathlib import Path
from samee_water.config.meters import load_meters
from samee_water.web.diagnostics import project_diagnostics, number, parse_time
from samee_water.config.diagnostics import load_diagnostics

ID = re.compile(r'^[A-Za-z0-9][A-Za-z0-9_-]{0,63}$')


class ProjectionProvider:
    """Read only a bounded, fresh projection; never the private source files."""
    def __init__(self, path, max_age=180):
        self.path, self.max_age = Path(path), max_age

    def snapshot(self):
        with self.path.open('rb') as f:
            data = f.read(131073)
        if len(data) > 131072:
            raise OSError('projection too large')
        try:
            doc = json.loads(data)
            generated = datetime.fromisoformat(doc['generated_utc'])
            age = (datetime.now(timezone.utc) - generated).total_seconds()
            if not 0 <= age <= self.max_age or not isinstance(doc['meters'], list):
                raise ValueError()
            return doc['meters']
        except (ValueError, TypeError, KeyError, UnicodeError) as exc:
            raise OSError('invalid or stale projection') from exc


class DataProvider:
    def __init__(self, meters_path, capture_dir, cache_seconds=60, max_bytes=1048576, private_diagnostics=False, diagnostics_path=None):
        self.meters_path, self.capture_dir = Path(meters_path), Path(capture_dir)
        self.cache_seconds, self.max_bytes = cache_seconds, max_bytes
        self.private_diagnostics = private_diagnostics
        self.diagnostics_path = diagnostics_path
        self.lock, self.updated, self.cached = threading.Lock(), 0, []

    def snapshot(self):
        with self.lock:
            now = time.monotonic()
            if self.updated and now - self.updated < self.cache_seconds:
                return self.cached
            meters = [m for m in load_meters(self.meters_path) if m.enabled and ID.fullmatch(m.id)]
            diagnostic_settings = load_diagnostics(self.diagnostics_path) if self.private_diagnostics else {}
            records = {}
            for name in ('uplinks.jsonl.3', 'uplinks.jsonl.2', 'uplinks.jsonl.1', 'uplinks.jsonl'):
                try:
                    with (self.capture_dir / name).open('rb') as f:
                        f.seek(0, 2)
                        size = f.tell()
                        f.seek(max(0, size - self.max_bytes))
                        data = f.read(self.max_bytes)
                    if size > self.max_bytes:
                        data = data.partition(b'\n')[2]
                    for line in data.splitlines(keepends=True):
                        if not line.endswith(b'\n'):
                            continue
                        try:
                            r = json.loads(line)
                            if not isinstance(r, dict) or r.get('classification') != 'reading':
                                continue
                            eui, reading = r.get('dev_eui'), r.get('reading')
                            if not isinstance(eui, str) or not isinstance(reading, dict) or type(reading.get('volume_liters')) is not int or reading['volume_liters'] < 0:
                                continue
                            stamp = datetime.fromisoformat(r['received_local_utc'].replace('Z', '+00:00'))
                            if stamp.tzinfo is not None:
                                records.setdefault(eui, []).append((stamp, r))
                        except (ValueError, TypeError, KeyError, UnicodeError, AttributeError):
                            continue
                except FileNotFoundError:
                    continue
            result = []
            for m in meters:
                item = {'id': m.id, 'name': m.name, 'model': m.model, 'device_id_ttn': None, 'status': 'sin_datos', 'last_received': None, 'volume_liters': None, 'rssi': None, 'snr': None, 'source': 'Sin captura'}
                entries = sorted((e for e in records.get(m.dev_eui, []) if e[1].get('meter_id') == m.id), key=lambda e: e[0])
                if entries:
                    stamp, rec = entries[-1]
                    for _, candidate in reversed(entries):
                        device_id = candidate.get('device_id')
                        if isinstance(device_id, str) and re.fullmatch(r'[a-z0-9](?:[a-z0-9-]{0,34}[a-z0-9])?', device_id):
                            item['device_id_ttn'] = device_id
                            break
                    item.update(last_received=stamp.isoformat(), volume_liters=rec['reading']['volume_liters'], status='recibida', rssi=number(rec.get('rssi')), snr=number(rec.get('snr')), source='Captura MQTT')
                    if self.private_diagnostics:
                        item.update(project_diagnostics(entries, meter_policy=diagnostic_settings.get(m.id)))
                    counter, f_port = rec.get('frame_counter'), rec.get('f_port')
                    item['frame_counter'] = counter if type(counter) is int and 0 <= counter <= 4294967295 else None
                    item['f_port'] = f_port if type(f_port) is int and 1 <= f_port <= 255 else None
                    try:
                        item['payload_length'] = len(base64.b64decode(rec['payload_base64'], validate=True))
                    except (KeyError, ValueError, TypeError, binascii.Error):
                        item['payload_length'] = None
                    reading = rec['reading']
                    meter_time, ttn_time = reading.get('meter_timestamp_utc'), rec.get('received_ttn')
                    item['meter_time'] = meter_time if parse_time(meter_time) else None
                    item['ttn_time'] = ttn_time if parse_time(ttn_time) else None
                    gateways = rec.get('gateway_timestamps', [])
                    item['gateway_times'] = [v if parse_time(v) else None for v in gateways[:8]] if isinstance(gateways, list) else []
                    def safe_offset(value):
                        try:
                            result = float(value)
                            return value if isinstance(value, (str, int, float)) and not isinstance(value, bool) and number(result) is not None and abs(result) <= 3155760000 else None
                        except (ValueError, TypeError, OverflowError):
                            return None
                    item['meter_minus_ttn_seconds'] = safe_offset(rec.get('meter_minus_ttn_seconds'))
                    offsets = rec.get('gateway_minus_ttn_seconds', [])
                    item['gateway_minus_ttn_seconds'] = [safe_offset(v) for v in offsets[:8]] if isinstance(offsets, list) else []
                    alarms = reading.get('alarms')
                    item['alarms'] = [a for a in alarms if isinstance(a, str) and re.fullmatch(r'[A-Z0-9_]{1,100}', a)] if isinstance(alarms, list) else None
                    unknown = reading.get('unknown_operating_code') is True or (type(reading.get('unknown_status_bits')) is int and reading['unknown_status_bits'] > 0)
                    item['alarm_state'] = 'unavailable' if item['alarms'] is None else 'interpreted' if item['alarms'] else 'unknown' if unknown else 'none_reported'
                    warnings = rec.get('warnings', [])
                    item['warnings'] = [w for w in warnings if isinstance(w, str) and re.fullmatch(r'[A-Z0-9_]{1,100}', w)] if isinstance(warnings, list) else []
                    item['profile'] = m.profile
                    item['provider'] = 'TTN' if isinstance(rec.get('topic'), str) and rec['topic'].startswith('v3/') else None
                result.append(item)
            self.cached, self.updated = result, now
            return result
