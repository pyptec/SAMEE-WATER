"""Provider-neutral uplink contract; this module performs no network operations."""
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Mapping, Protocol
import math
import re


@dataclass(frozen=True)
class NormalizedUplink:
    provider: str
    device_identity: str
    raw_payload: bytes
    received_local: datetime
    dev_eui: str | None = None
    meter_id: str | None = None
    provider_device_id: str | None = None
    session_id: str | None = None
    frame_counter: int | None = None
    f_port: int | None = None
    measured_at: datetime | None = None
    received_provider: datetime | None = None
    rssi: float | None = None
    snr: float | None = None
    gateway: Mapping[str, Any] | None = None
    metadata: Mapping[str, Any] = field(default_factory=dict)
    warnings: tuple[str, ...] = ()
    provenance: Mapping[str, str] = field(default_factory=dict)

    def __post_init__(self):
        if self.provider not in ('ttn', 'aws', 'chirpstack') or not isinstance(self.device_identity, str) or not self.device_identity.strip():
            raise ValueError('provider and device identity are required')
        if not isinstance(self.raw_payload, bytes) or not self.raw_payload or len(self.raw_payload) > 65535:
            raise ValueError('invalid raw payload')
        for stamp in (self.received_local, self.measured_at, self.received_provider):
            if stamp is not None and (not isinstance(stamp, datetime) or stamp.tzinfo is None or stamp.utcoffset() is None):
                raise ValueError('timestamps must have a timezone')
        if self.received_local is None:
            raise ValueError('local reception timestamp is required')
        if self.dev_eui is not None and (not isinstance(self.dev_eui, str) or not re.fullmatch(r'[0-9A-Fa-f]{16}', self.dev_eui)):
            raise ValueError('invalid DevEUI')
        for value, maximum in ((self.frame_counter, 4294967295), (self.f_port, 255)):
            if value is not None and (type(value) is not int or not 0 <= value <= maximum):
                raise ValueError('invalid numeric field')
        for value in (self.rssi, self.snr):
            if value is not None and (type(value) not in (int, float) or not math.isfinite(value)):
                raise ValueError('invalid signal field')
        if not isinstance(self.metadata, Mapping) or not isinstance(self.provenance, Mapping) or self.gateway is not None and not isinstance(self.gateway, Mapping):
            raise ValueError('invalid metadata')


class LoRaWANProvider(Protocol):
    """Future adapters must normalize a private original event without I/O here."""
    def normalize(self, raw_event: bytes, received_local: datetime) -> NormalizedUplink:
        ...
