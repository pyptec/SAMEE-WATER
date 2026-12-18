"""Offline provider configuration preparation, not connected to the receiver."""
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
import re
import yaml

from samee_water.config.meters import StrictSafeLoader, ConfigError

PROVIDERS = frozenset({'ttn', 'aws', 'chirpstack'})
DEFAULT_TTN_CONFIG = '/etc/samee-water/mqtt.yml'


@dataclass(frozen=True)
class ProviderConfig:
    provider: str
    config_file: str
    region: str | None = None

    def require_implemented(self):
        if self.provider != 'ttn':
            raise NotImplementedError(f'Proveedor {self.provider} reconocido, adaptador no implementado')
        return self


def _config_path(value):
    if not isinstance(value, str) or not value or '\\' in value or any(ord(ch) < 32 or ord(ch) == 127 for ch in value):
        raise ConfigError('invalid provider config path')
    path = PurePosixPath(value)
    if not path.is_absolute() or str(path) != value or '..' in path.parts or not value.endswith('.yml'):
        raise ConfigError('provider config path must be an absolute normalized YAML path')
    return value


def load_lorawan(path):
    """Validate an optional configuration; absence preserves legacy TTN settings."""
    try:
        with Path(path).open('r', encoding='utf-8') as stream:
            data = stream.read(65537)
        if len(data) > 65536:
            raise ConfigError('LoRaWAN configuration too large')
        document = yaml.load(data, Loader=StrictSafeLoader)
    except FileNotFoundError:
        return ProviderConfig('ttn', DEFAULT_TTN_CONFIG)
    except (OSError, UnicodeError, yaml.YAMLError) as exc:
        raise ConfigError('invalid LoRaWAN configuration') from exc
    if not isinstance(document, dict) or set(document) != {'lorawan'}:
        raise ConfigError('expected lorawan section')
    section = document['lorawan']
    if not isinstance(section, dict) or set(section) != {'provider', 'providers'}:
        raise ConfigError('expected provider and providers')
    provider, providers = section['provider'], section['providers']
    if not isinstance(provider, str) or provider not in PROVIDERS or not isinstance(providers, dict) or set(providers) - PROVIDERS or provider not in providers:
        raise ConfigError('unknown provider or missing provider configuration')
    for name, item in providers.items():
        allowed = {'config_file', 'region'} if name == 'aws' else {'config_file'}
        if not isinstance(item, dict) or set(item) != allowed:
            raise ConfigError('invalid provider fields')
        _config_path(item['config_file'])
        if name == 'aws' and (not isinstance(item['region'], str) or not re.fullmatch(r'[a-z]{2}(?:-gov)?-[a-z]+-\d', item['region'])):
            raise ConfigError('invalid AWS region')
    selected = providers[provider]
    return ProviderConfig(provider, selected['config_file'], selected.get('region'))
