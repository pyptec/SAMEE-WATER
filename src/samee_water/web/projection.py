"""One-shot minimal projection; run separately under the existing reader identity."""
import json
import os
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from samee_water.web.data_provider import DataProvider


def publish(meters_path, captures_path, output):
    records = DataProvider(meters_path, captures_path, cache_seconds=0).snapshot()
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
    publish('/etc/samee-water/medidores.yml', '/var/lib/samee-water/captures', '/var/lib/samee-water-web/meters.json')
