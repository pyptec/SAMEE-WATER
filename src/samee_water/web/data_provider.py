"""Bounded read-only projection of receiver JSONL records."""
import json
import re
import threading
import time
from datetime import datetime, timezone
from pathlib import Path
from samee_water.config.meters import load_meters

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
    def __init__(self, meters_path, capture_dir, cache_seconds=60, max_bytes=1048576):
        self.meters_path, self.capture_dir = Path(meters_path), Path(capture_dir)
        self.cache_seconds, self.max_bytes = cache_seconds, max_bytes
        self.lock, self.updated, self.cached = threading.Lock(), 0, []

    def snapshot(self):
        with self.lock:
            now = time.monotonic()
            if self.updated and now - self.updated < self.cache_seconds:
                return self.cached
            meters = [m for m in load_meters(self.meters_path) if m.enabled and ID.fullmatch(m.id)]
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
                            if stamp.tzinfo is not None and (eui not in records or stamp > records[eui][0]):
                                records[eui] = (stamp, r)
                        except (ValueError, TypeError, KeyError, UnicodeError, AttributeError):
                            continue
                except FileNotFoundError:
                    continue
            result = []
            for m in meters:
                item = {'id': m.id, 'name': m.name, 'model': m.model, 'status': 'sin_datos', 'last_received': None, 'volume_liters': None, 'rssi': None, 'snr': None, 'source': 'Sin captura'}
                entry = records.get(m.dev_eui)
                if entry and entry[1].get('meter_id') == m.id:
                    stamp, rec = entry
                    age = (datetime.now(timezone.utc) - stamp.astimezone(timezone.utc)).total_seconds()
                    item.update(last_received=stamp.isoformat(), volume_liters=rec['reading']['volume_liters'], status='atrasada' if age > 86400 else 'recibida', rssi=rec.get('rssi') if type(rec.get('rssi')) in (int, float) else None, snr=rec.get('snr') if type(rec.get('snr')) in (int, float) else None, source='Captura MQTT')
                result.append(item)
            self.cached, self.updated = result, now
            return result
