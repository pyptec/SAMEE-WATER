"""Generate initial laboratory YAML; never overwrite existing private files.

Run only after reviewing docs/instalacion_raspberry.md, with PyYAML installed.
No credentials are written by this script.
"""
from pathlib import Path
import argparse
import uuid
import yaml


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--destination', default='/etc/samee-water')
    args = parser.parse_args()
    dest = Path(args.destination)
    dest.mkdir(mode=0o750, parents=True, exist_ok=True)
    mqtt = dict(host='nam1.cloud.thethings.network', port=8883,
        application_id='medidor-agua-jp', tenant_id='ttn', client_id='samee-lab-' + uuid.uuid4().hex[:12],
        username='medidor-agua-jp@ttn', password_env='TTN_API_KEY',
        topic='v3/medidor-agua-jp@ttn/devices/+/up', tls=True, keepalive=60, connect_timeout=10,
        reconnect_min=1, reconnect_max=60, max_message_bytes=65536, queue_capacity=100,
        log_level='INFO', capture_path='/var/lib/samee-water/captures/uplinks.jsonl',
        capture_max_bytes=8388608, capture_backups=3)
    meters = [dict(id=str(i), name='calle3sur-103-nuevo' if i == 1 else f'Posicion reservada {i}',
        dev_eui='8C83FC0500935731' if i == 1 else f'{i:016X}', model='QALCOSONIC_W1',
        enabled=i == 1, profile='LEGACY_TTN', historical_interval_seconds=None, f_port=100)
        for i in range(1, 11)]
    # Check both destinations before creating either; never replace existing configuration.
    paths = [dest / 'mqtt.yml', dest / 'medidores.yml']
    if all(path.exists() for path in paths):
        print('Both configuration files already exist; no configuration was changed.')
        return
    if any(path.exists() for path in paths):
        raise SystemExit('Partial existing configuration; no configuration was changed.')
    for path, data in zip(paths, (mqtt, {'meters': meters})):
        with path.open('x', encoding='utf-8') as f:
            yaml.safe_dump(data, f, sort_keys=False, allow_unicode=True)
    print('Laboratory YAML created. Set owner and permissions as documented.')


if __name__ == '__main__':
    main()
