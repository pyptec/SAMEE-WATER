"""Strict MQTT configuration; credentials are read from environment only."""
from dataclasses import dataclass
from pathlib import Path
import os
import re
import yaml
from samee_water.config.meters import StrictSafeLoader, ConfigError


@dataclass(frozen=True)
class MQTTConfig:
    host: str
    port: int
    application_id: str
    tenant_id: str
    client_id: str
    username: str
    password_env: str
    topic: str
    tls: bool
    keepalive: int
    connect_timeout: int
    reconnect_min: int
    reconnect_max: int
    max_message_bytes: int
    queue_capacity: int
    log_level: str
    capture_path: str
    capture_max_bytes: int
    capture_backups: int

    def password(self):
        value = os.environ.get(self.password_env)
        if not value:
            raise ConfigError("missing MQTT password environment variable")
        return value


def load_config(path: str | Path) -> MQTTConfig:
    try:
        with open(path, encoding="utf-8") as f:
            d = yaml.load(f, Loader=StrictSafeLoader)
        if not isinstance(d, dict) or set(d) != set(MQTTConfig.__dataclass_fields__):
            raise ConfigError("invalid MQTT configuration fields")
        c = MQTTConfig(**d)
        for name in ("host", "application_id", "tenant_id", "client_id", "username", "password_env", "topic", "capture_path"):
            if not isinstance(getattr(c, name), str) or not getattr(c, name).strip():
                raise ConfigError("invalid MQTT string field")
        if any(not re.fullmatch(r"[A-Za-z0-9_-]+", x) for x in (c.application_id, c.tenant_id)):
            raise ConfigError("invalid application or tenant id")
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", c.password_env):
            raise ConfigError("invalid password environment variable")
        if c.topic != f"v3/{c.application_id}@{c.tenant_id}/devices/+/up":
            raise ConfigError("topic does not match application and tenant")
        for name in ("port", "keepalive", "connect_timeout", "reconnect_min", "reconnect_max", "max_message_bytes", "queue_capacity", "capture_max_bytes", "capture_backups"):
            if type(getattr(c, name)) is not int or getattr(c, name) <= 0:
                raise ConfigError("invalid positive integer setting")
        if c.port > 65535 or c.keepalive > 65535 or c.reconnect_min > c.reconnect_max or c.tls is not True:
            raise ConfigError("invalid connection settings or TLS disabled")
        if c.log_level not in ("DEBUG", "INFO", "WARNING", "ERROR"):
            raise ConfigError("invalid logging level")
        return c
    except (OSError, UnicodeError, yaml.YAMLError, TypeError) as exc:
        raise ConfigError("invalid MQTT configuration") from exc
