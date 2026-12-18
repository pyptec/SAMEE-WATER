"""One-shot minimal projection; run separately under the existing reader identity."""
import json
import os
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from samee_water.web.data_provider import DataProvider
from samee_water.web.admin import read_metadata
from samee_water.web.identity_registry import read_registry, fingerprint
from samee_water.config.meters import load_meters


def publish(meters_path, captures_path, output, admin_path=None, registry_path=None, diagnostics_path=None):
    records = DataProvider(meters_path, captures_path, cache_seconds=0, private_diagnostics=True, diagnostics_path=diagnostics_path).snapshot()
    metadata = read_metadata(admin_path) if admin_path else {}
    if registry_path:
        try:
            registry = read_registry(registry_path)['entries']
        except (OSError, ValueError, TypeError, KeyError):
            registry = {}
        technical = {m.id: m for m in load_meters(meters_path)}
    for record in records:
        entry = registry.get(record['id']) if registry_path else None
        identity_ok = bool(entry and entry['active'] and entry['fingerprint'] == fingerprint(record['id'], technical[record['id']].dev_eui)) if registry_path else True
        fields = metadata.get(record['id'], {}) if identity_ok else {}
        if registry_path:
            record['commercial_identity'] = entry['binding'] if identity_ok else None
        record['technical_name'] = record['name']
        record['name'] = fields.get('name') or record['name']
        for field in ('location', 'description', 'reference'):
            record[field] = fields.get(field, '')
    payload = json.dumps({'generated_utc': datetime.now(timezone.utc).isoformat(), 'meters': records}, ensure_ascii=True).encode()
    if len(payload) > 131072:
        raise ValueError('projection too large')
    destination = Path(output)
    fd, temporary = tempfile.mkstemp(prefix='.meters-', dir=destination.parent)
    try:
        with os.fdopen(fd, 'wb') as f:
            f.write(payload)
        os.chmod(temporary, 0o640)
        os.replace(temporary, destination)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


if __name__ == '__main__':
    publish('/etc/samee-water/medidores.yml', '/var/lib/samee-water/captures', '/var/lib/samee-water-web/meters.json', '/var/lib/samee-water-admin/metadata.json', '/etc/samee-water-admin/identities.json', '/etc/samee-water/diagnostico.yml')
