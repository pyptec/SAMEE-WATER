"""PYP-owned registry of commercial identities; never writable by web user."""
import argparse
import hashlib
import json
import os
import re
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path

from samee_water.config.meters import load_meters
from samee_water.web.admin import read_metadata, sync_directory


def fingerprint(meter_id, dev_eui):
    return hashlib.sha256((meter_id + ':' + dev_eui.upper()).encode('ascii')).hexdigest()


def read_registry(path):
    with Path(path).open('rb') as stream:
        data = stream.read(65537)
    if len(data) > 65536:
        raise ValueError('registry too large')
    doc = json.loads(data)
    if not isinstance(doc, dict) or set(doc) != {'version', 'entries', 'history'} or doc['version'] != 1 or not isinstance(doc['entries'], dict) or not isinstance(doc['history'], list) or len(doc['entries']) > 10:
        raise ValueError('invalid registry')
    for meter_id, entry in doc['entries'].items():
        if not isinstance(meter_id, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,63}', meter_id) or not isinstance(entry, dict) or set(entry) != {'fingerprint', 'binding', 'active'} or type(entry['active']) is not bool or not isinstance(entry['fingerprint'], str) or not re.fullmatch(r'[a-f0-9]{64}', entry['fingerprint']) or not isinstance(entry['binding'], str) or not re.fullmatch(r'[a-f0-9]{32}', entry['binding']):
            raise ValueError('invalid registry entry')
    return doc


def authorize(path, meter_id, binding):
    try:
        entry = read_registry(path)['entries'].get(meter_id)
        return bool(entry and entry['active'] and entry['binding'] == binding)
    except (OSError, ValueError, TypeError, KeyError):
        return False


def change_registry(config, directory, registry_path, meter_id, *, retire=False, adopt=False):
    """Run as PYP; shares lock with metadata writers, registry is root-owned."""
    meter = next((m for m in load_meters(config) if m.id == meter_id), None)
    if meter is None:
        raise ValueError('unknown meter')
    directory, registry_path = Path(directory), Path(registry_path)
    lock = directory / '.metadata.lock'
    fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    os.close(fd)
    try:
        try:
            doc = read_registry(registry_path)
        except FileNotFoundError:
            doc = {'version': 1, 'entries': {}, 'history': []}
        old = doc['entries'].get(meter_id)
        if retire:
            if not old or not old['active']:
                raise ValueError('identity not active')
            doc['entries'][meter_id] = {**old, 'active': False}
        else:
            identity = fingerprint(meter.id, meter.dev_eui)
            if old and old['active'] and old['fingerprint'] == identity:
                raise ValueError('identity already active')
            if read_metadata(directory / 'metadata.json').get(meter_id) and not adopt:
                raise ValueError('existing commercial data require explicit --adopt decision')
            doc['entries'][meter_id] = {'fingerprint': identity, 'binding': uuid.uuid4().hex, 'active': True}
        doc['history'].append({'timestamp_utc': datetime.now(timezone.utc).isoformat(), 'meter_id': meter_id, 'previous': old, 'new': doc['entries'][meter_id], 'adopt': adopt})
        data = json.dumps(doc, sort_keys=True).encode()
        if len(data) > 65536:
            raise ValueError('registry limit reached')
        tempfd, temp = tempfile.mkstemp(prefix='.registry-', dir=registry_path.parent)
        try:
            with os.fdopen(tempfd, 'wb') as stream:
                stream.write(data); stream.flush(); os.fsync(stream.fileno())
            os.chmod(temp, 0o640)
            os.replace(temp, registry_path)
            sync_directory(registry_path.parent)
        finally:
            if os.path.exists(temp):
                os.unlink(temp)
    finally:
        lock.unlink()


def main():
    parser = argparse.ArgumentParser(description='Registro técnico local PYP')
    parser.add_argument('meter_id')
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument('--register', action='store_true')
    action.add_argument('--retire', action='store_true')
    parser.add_argument('--adopt', action='store_true', help='autorizar explícitamente metadatos existentes')
    args = parser.parse_args()
    if args.retire and args.adopt:
        parser.error('--adopt requiere --register')
    change_registry('/etc/samee-water/medidores.yml', '/var/lib/samee-water-admin', '/etc/samee-water-admin/identities.json', args.meter_id, retire=args.retire, adopt=args.adopt)


if __name__ == '__main__':
    main()
