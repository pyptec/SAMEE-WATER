"""Safe offline validation of meter configuration; no device access."""
from dataclasses import dataclass
import re
from pathlib import Path
import yaml
from yaml.constructor import ConstructorError
from yaml.events import AliasEvent
from samee_water.decoders.axioma_w1 import PROFILES


class ConfigError(ValueError):
    pass


class StrictSafeLoader(yaml.SafeLoader):
    def compose_node(self, parent, index):
        if self.check_event(AliasEvent):
            raise ConfigError("YAML aliases are not supported")
        return super().compose_node(parent, index)

    def construct_mapping(self, node, deep=False):
        result = {}
        for key_node, value_node in node.value:
            key = self.construct_object(key_node, deep=deep)
            if not isinstance(key, str) or key in result:
                raise ConfigError("invalid or duplicate YAML key")
            result[key] = self.construct_object(value_node, deep=deep)
        return result


@dataclass(frozen=True)
class Meter:
    id: str
    name: str
    dev_eui: str
    model: str
    enabled: bool
    profile: str
    historical_interval_seconds: int | None
    f_port: int


def load_meters(path: str | Path) -> tuple[Meter, ...]:
    try:
        with open(path, encoding="utf-8") as stream:
            doc = yaml.load(stream, Loader=StrictSafeLoader)
        if not isinstance(doc, dict) or set(doc) != {"meters"} or not isinstance(doc["meters"], list):
            raise ConfigError("expected meters list")
        if len(doc["meters"]) > 10:
            raise ConfigError("at most ten meters supported initially")
        meters = []
        ids, euis = set(), set()
        for item in doc["meters"]:
            expected = {"id", "name", "dev_eui", "model", "enabled", "profile", "historical_interval_seconds", "f_port"}
            if not isinstance(item, dict) or set(item) != expected:
                raise ConfigError("missing or unexpected meter fields")
            if any(not isinstance(item[k], str) or not item[k].strip() for k in ("id", "name", "model", "profile", "dev_eui")):
                raise ConfigError("invalid string field")
            eui = item["dev_eui"].upper()
            if not re.fullmatch(r"[0-9A-F]{16}", eui):
                raise ConfigError("invalid DevEUI")
            if item["id"] in ids or eui in euis:
                raise ConfigError("duplicate id or DevEUI")
            if item["profile"] not in PROFILES or type(item["enabled"]) is not bool:
                raise ConfigError("invalid profile or enabled value")
            interval = item["historical_interval_seconds"]
            if interval is not None and (type(interval) is not int or interval <= 0):
                raise ConfigError("invalid historical interval")
            if type(item["f_port"]) is not int or item["f_port"] != 100:
                raise ConfigError("unsupported FPort")
            ids.add(item["id"]); euis.add(eui)
            meters.append(Meter(item["id"], item["name"], eui, item["model"], item["enabled"], item["profile"], interval, item["f_port"]))
        return tuple(meters)
    except ConfigError:
        raise
    except (yaml.YAMLError, OSError, UnicodeError) as exc:
        raise ConfigError("invalid YAML configuration") from exc
