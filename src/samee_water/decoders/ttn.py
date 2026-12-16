"""Normalize TTN console and ApplicationUp events without network access."""
from __future__ import annotations

import base64
import copy
import re
from dataclasses import dataclass
from datetime import datetime, timezone
from decimal import Decimal
from typing import Any, Mapping, Optional, Tuple

from .axioma_w1 import DecodeError, Reading, decode_base64


@dataclass(frozen=True)
class Gateway:
    gateway_id: Optional[str]
    gateway_eui: Optional[str]
    time: Optional[str]
    rssi: Any
    snr: Any
    raw: Mapping[str, Any]
    offset_from_ttn_seconds: Optional[Decimal]


@dataclass(frozen=True)
class NormalizedUplink:
    raw_event: Mapping[str, Any]
    application_id: str
    device_id: str
    dev_eui: str
    join_eui: Optional[str]
    dev_addr: Optional[str]
    session_key_id: Optional[str]
    f_port: int
    frame_counter: Optional[int]
    payload_base64: str
    payload_original: bytes
    ttn_decoded_payload: Any
    reading: Reading
    received_at: Optional[str]
    gateways: Tuple[Gateway, ...]
    frequency: Any
    spreading_factor: Any
    bandwidth: Any
    airtime: Any
    meter_minus_ttn_seconds: Optional[Decimal]
    current_minus_history_seconds: int
    warnings: Tuple[str, ...]


def _seconds(value: str) -> Decimal:
    """Parse an ISO timestamp without discarding sub-microsecond precision."""
    if not isinstance(value, str):
        raise ValueError("timestamp must be a string")
    match = re.fullmatch(r"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)(?:\.(\d+))?(Z|[+-]\d\d:\d\d)", value)
    if not match:
        raise ValueError("timestamp must have an explicit timezone")
    dt = datetime.fromisoformat(match.group(1) + ("+00:00" if match.group(3) == "Z" else match.group(3)))
    epoch = datetime(1970, 1, 1, tzinfo=timezone.utc)
    delta = dt.astimezone(timezone.utc) - epoch
    return Decimal(delta.days * 86400 + delta.seconds) + Decimal("0." + (match.group(2) or "0"))


def normalize(event: Mapping[str, Any], *, max_clock_skew_seconds: Decimal = Decimal(300), profile: str = "LEGACY_TTN") -> NormalizedUplink:
    """Preserve event and metadata; signed offsets are source minus TTN."""
    if not isinstance(event, Mapping):
        raise DecodeError("event must be a mapping")
    try:
        threshold = Decimal(str(max_clock_skew_seconds))
        if not threshold.is_finite() or threshold < 0:
            raise ValueError("invalid skew threshold")
        app = event.get("data", event)
        ids = app["end_device_ids"]
        application_id = ids["application_ids"]["application_id"]
        device_id, dev_eui = ids["device_id"], ids["dev_eui"]
        if not all(isinstance(x, str) and x for x in (application_id, device_id, dev_eui)):
            raise ValueError("invalid device identifiers")
        up = app["uplink_message"]
        f_port, encoded = up["f_port"], up["frm_payload"]
        reading = decode_base64(encoded, f_port, profile=profile)
        received = app.get("received_at")
        received_seconds = _seconds(received) if received is not None else None
        warnings = list(reading.warnings)
        meter_offset = Decimal(reading.meter_timestamp_unix) - received_seconds if received_seconds is not None else None
        if meter_offset is not None and reading.meter_timestamp_unix != 0:
            if meter_offset > threshold:
                warnings.append("METER_TIMESTAMP_FUTURE")
            elif meter_offset < -threshold:
                warnings.append("MEASUREMENT_AGE_EXCEEDS_THRESHOLD")
        metadata = up.get("rx_metadata", [])
        if not isinstance(metadata, list):
            raise ValueError("rx_metadata must be a list")
        gateways = []
        for item in metadata:
            gateway_ids = item.get("gateway_ids", {})
            gwtime = item.get("time")
            offset = None
            if gwtime is not None:
                seconds = _seconds(gwtime)
                if received_seconds is not None:
                    offset = seconds - received_seconds
                    if abs(offset) > threshold:
                        warnings.append("GATEWAY_TTN_CLOCK_SKEW")
            gateways.append(Gateway(gateway_ids.get("gateway_id"), gateway_ids.get("eui"), gwtime,
                                    item.get("rssi"), item.get("snr"), copy.deepcopy(item), offset))
        settings = up.get("settings", {})
        lora = settings.get("data_rate", {}).get("lora", {})
        return NormalizedUplink(copy.deepcopy(event), application_id, device_id, dev_eui.upper(), ids.get("join_eui"),
            ids.get("dev_addr"), up.get("session_key_id"), f_port, up.get("f_cnt"), encoded,
            reading.raw_payload, copy.deepcopy(up.get("decoded_payload")), reading, received, tuple(gateways),
            settings.get("frequency"), lora.get("spreading_factor"), lora.get("bandwidth"), up.get("consumed_airtime"),
            meter_offset, reading.meter_timestamp_unix - reading.history_timestamp_unix, tuple(warnings))
    except DecodeError:
        raise
    except (KeyError, TypeError, ValueError, AttributeError, ArithmeticError) as exc:
        raise DecodeError("invalid TTN event: " + str(exc)) from exc
