"""Local commercial administration: one atomic document contains data and audit."""
import argparse
import json
import os
import tempfile
import uuid
import hashlib
import hmac
from datetime import datetime, timezone
from pathlib import Path

from samee_water.config.meters import load_meters

FIELDS = {'name': 120, 'location': 160, 'description': 500, 'reference': 120}
LIMIT = 4 * 1024 * 1024


def validate(fields):
    if not isinstance(fields, dict) or set(fields) - FIELDS.keys():
        raise ValueError('unsupported field')
    for key, value in fields.items():
        if not isinstance(value, str) or len(value) > FIELDS[key] or any(ord(c) < 32 or ord(c) == 127 for c in value):
            raise ValueError('invalid field: ' + key)


def read_document(path):
    try:
        with Path(path).open('rb') as stream:
            data = stream.read(LIMIT + 1)
        if len(data) > LIMIT:
            raise ValueError('metadata too large')
        doc = json.loads(data)
    except FileNotFoundError:
        return {'version': 1, 'meters': {}, 'audit': []}
    if not isinstance(doc, dict):
        raise ValueError('invalid metadata')
    # The earlier implementation stored a plain mapping of IDs to fields.
    if not ({'version', 'meters', 'audit'} <= doc.keys() and doc.get('version') == 1):
        doc = {'version': 1, 'meters': doc, 'audit': []}
    if set(doc) != {'version', 'meters', 'audit'} or not isinstance(doc['meters'], dict) or len(doc['meters']) > 10 or not isinstance(doc['audit'], list):
        raise ValueError('invalid metadata')
    for key, value in doc['meters'].items():
        if not isinstance(key, str):
            raise ValueError('invalid metadata')
        validate(value)
    return doc


def read_metadata(path):
    return read_document(path)['meters']


def enabled_meter(meters_path, meter_id):
    meter = next((m for m in load_meters(meters_path) if m.enabled and m.id == meter_id), None)
    if meter is None:
        raise ValueError('meter not enabled or unknown')
    return meter


def sync_directory(directory):
    if os.name == 'posix':
        fd = os.open(directory, os.O_RDONLY | getattr(os, 'O_DIRECTORY', 0))
        try:
            os.fsync(fd)
        finally:
            os.close(fd)


def metadata_version(fields):
    """Stable version of a single meter's commercial fields."""
    validate(fields)
    data = json.dumps(fields, sort_keys=True, separators=(',', ':'), ensure_ascii=True).encode('ascii')
    return hashlib.sha256(data).hexdigest()


class ConflictError(ValueError):
    """Another writer changed the selected meter since the form was loaded."""


def update(meters_path, directory, meter_id, fields, reset=False, *, allowed_ids=None, expected_version=None, actor=None, authorization_check=None):
    """Serialize writers; atomic replacement commits both metadata and audit."""
    validate(fields)
    if allowed_ids is None:
        enabled_meter(meters_path, meter_id)
    elif meter_id not in allowed_ids:
        raise ValueError('meter not enabled or unknown')
    directory = Path(directory)
    lock = directory / '.metadata.lock'
    fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    os.close(fd)
    try:
        if authorization_check is not None and not authorization_check(meter_id):
            raise PermissionError('authorization unavailable or meter disabled')
        path = directory / 'metadata.json'
        doc = read_document(path)
        previous = doc['meters'].get(meter_id, {}).copy()
        if expected_version is not None and (not isinstance(expected_version, str) or not hmac.compare_digest(metadata_version(previous), expected_version)):
            raise ConflictError('meter metadata changed')
        new = {} if reset else {**previous, **fields}
        if reset:
            doc['meters'].pop(meter_id, None)
        else:
            doc['meters'][meter_id] = new
        transaction = {'transaction_id': uuid.uuid4().hex, 'timestamp_utc': datetime.now(timezone.utc).isoformat(),
                       'meter_id': meter_id, 'uid': os.getuid() if hasattr(os, 'getuid') else None,
                       'sudo_uid': os.environ.get('SUDO_UID'),
                       'actor': actor,
                       'previous': previous, 'new': new, 'result': 'committed'}
        doc['audit'].append(transaction)
        data = json.dumps(doc, ensure_ascii=True, sort_keys=True).encode('utf-8')
        if len(data) > LIMIT:
            raise ValueError('metadata and audit limit exceeded; administrator action required')
        tempfd, tempname = tempfile.mkstemp(prefix='.metadata-', suffix='.tmp', dir=directory)
        try:
            with os.fdopen(tempfd, 'wb') as stream:
                stream.write(data)
                stream.flush()
                os.fsync(stream.fileno())
            os.chmod(tempname, 0o640)
            os.replace(tempname, path)
            sync_directory(directory)
        finally:
            if os.path.exists(tempname):
                os.unlink(tempname)
        return transaction
    finally:
        lock.unlink()


def inspect(meters_path, directory, meter_id):
    meter = enabled_meter(meters_path, meter_id)
    doc = read_document(Path(directory) / 'metadata.json')
    return {'id': meter.id, 'technical_name': meter.name, 'commercial': doc['meters'].get(meter_id, {})}


def recover(directory):
    """Discard uncommitted temporary documents under the normal writer lock."""
    directory = Path(directory)
    lock = directory / '.metadata.lock'
    fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    os.close(fd)
    try:
        read_document(directory / 'metadata.json')
        leftovers = list(directory.glob('.metadata-*.tmp'))
        for path in leftovers:
            path.unlink()
        sync_directory(directory)
        return {'uncommitted_discarded': len(leftovers)}
    finally:
        lock.unlink()


def main():
    parser = argparse.ArgumentParser(description='Administracion local de metadatos comerciales')
    parser.add_argument('meter_id')
    for field in FIELDS:
        parser.add_argument('--' + field)
    parser.add_argument('--show', action='store_true')
    parser.add_argument('--reset', action='store_true')
    parser.add_argument('--audit', action='store_true')
    parser.add_argument('--recover', action='store_true')
    args = parser.parse_args()
    fields = {key: getattr(args, key) for key in FIELDS if getattr(args, key) is not None}
    if sum([bool(fields), args.show, args.reset, args.audit, args.recover]) != 1:
        parser.error('elija una operacion: campos, --show, --reset, --audit o --recover')
    config = '/etc/samee-water/medidores.yml'
    directory = Path('/var/lib/samee-water-admin')
    if args.recover:
        enabled_meter(config, args.meter_id)
        result = recover(directory)
    elif args.show:
        result = inspect(config, directory, args.meter_id)
    elif args.audit:
        enabled_meter(config, args.meter_id)
        result = [event for event in read_document(directory / 'metadata.json')['audit'] if event.get('meter_id') == args.meter_id]
    else:
        result = update(config, directory, args.meter_id, fields, reset=args.reset)
    print(json.dumps(result, ensure_ascii=True))


if __name__ == '__main__':
    main()
