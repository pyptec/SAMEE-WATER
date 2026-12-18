"""Optional private per-meter diagnostic settings, independent of billing."""
from pathlib import Path
import re
import yaml
from samee_water.config.meters import ConfigError, StrictSafeLoader


def load_diagnostics(path):
    if path is None:
        return {}
    try:
        with Path(path).open(encoding='utf-8') as stream:
            raw = stream.read(65537)
        if len(raw) > 65536:
            raise ConfigError('diagnostic configuration too large')
        doc = yaml.load(raw, Loader=StrictSafeLoader)
    except FileNotFoundError:
        return {}
    except (OSError, UnicodeError, yaml.YAMLError) as exc:
        raise ConfigError('invalid diagnostic configuration') from exc
    if not isinstance(doc, dict) or set(doc) != {'meters'} or not isinstance(doc['meters'], dict) or len(doc['meters']) > 10:
        raise ConfigError('invalid diagnostic meters')
    ranges = {'expected_interval_seconds': (60, 31536000), 'late_factor': (1, 100),
              'missing_factor': (1, 100), 'low_battery_percent': (0, 100),
              'rssi_min_dbm': (-250, 0), 'snr_min_db': (-100, 100)}
    for meter_id, settings in doc['meters'].items():
        if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,63}', meter_id) or not isinstance(settings, dict) or set(settings) - (set(ranges) | {'operational_alarms_enabled'}):
            raise ConfigError('invalid diagnostic meter settings')
        for key, value in settings.items():
            if key == 'operational_alarms_enabled':
                if type(value) is not bool:
                    raise ConfigError('invalid alarm setting')
            elif type(value) not in (int, float) or not ranges[key][0] <= value <= ranges[key][1]:
                raise ConfigError('invalid diagnostic threshold')
        if settings.get('late_factor', 1.5) >= settings.get('missing_factor', 3):
            raise ConfigError('invalid diagnostic tolerance')
    return doc['meters']
