"""Offline decoder for the project-specific 47-byte W1 profile.

Status mapping follows the requested legacy formatter contract, not the
conflicting Axioma V2.0 table. Never use these results alone for billing.
"""
from __future__ import annotations

import base64
import binascii
import struct
from dataclasses import dataclass
from datetime import datetime, timezone
from decimal import Decimal
from typing import Optional, Tuple

VERSION = "0.2.0"
OPERATING = {0x00: None, 0x10: "DRY_PIPE", 0x20: "LEAK", 0x60: "BACKFLOW", 0x80: "FREEZE", 0xA0: "BURST"}
PROFILES = {"LEGACY_TTN", "W1_EXTENDED_V018", "W1_F1_EXTENDED_V20"}
V20 = {0: None, 0x10: "DRY_PIPE", 0x30: "LEAK", 0x70: "BACKFLOW", 0x90: "LOW_TEMPERATURE", 0xB0: "BURST", 0xD0: "TAMPER"}
V018 = {0: None, 0x20: "LEAK", 0x60: "BACKFLOW", 0x80: "FREEZE", 0xA0: "BURST"}


class DecodeError(ValueError):
    """Invalid input, unsupported format or malformed TTN event."""


@dataclass(frozen=True)
class Reading:
    raw_payload: bytes
    f_port: int
    meter_timestamp_unix: int
    meter_timestamp_utc: str
    status_raw: int
    operating_code: int
    unknown_status_bits: int
    unknown_operating_code: bool
    alarms: Tuple[str, ...]
    volume_liters: int
    volume_m3: Decimal
    history_timestamp_unix: int
    history_timestamp_utc: str
    history_volume_liters: int
    history_volume_m3: Decimal
    delta_values_raw: Tuple[int, ...]
    warnings: Tuple[str, ...]
    profile: str
    profile_validation: str
    ambiguous_status: bool
    decoder_version: str = VERSION


def decode(payload: bytes, f_port: int, *, profile: str = "LEGACY_TTN") -> Reading:
    """Decode exactly 47 bytes; retain timestamps even when untrusted."""
    if type(f_port) is not int or f_port != 100:
        raise DecodeError("unsupported FPort; expected 100")
    if not isinstance(payload, bytes) or len(payload) != 47:
        raise DecodeError("payload must be exactly 47 bytes")
    if profile not in PROFILES:
        raise DecodeError("unknown protocol profile")
    current, status, volume, history, history_volume, *deltas = struct.unpack("<IBIII15H", payload)
    code = status & (0xE0 if profile == "W1_EXTENDED_V018" else 0xF0)
    table = OPERATING if profile == "LEGACY_TTN" else V018 if profile == "W1_EXTENDED_V018" else V20
    unknown = code not in table
    reserved = status & 0x03
    alarms = (["LOW_BATTERY"] if status & 0x04 else []) + (["PERMANENT_ERROR"] if status & 0x08 else [])
    if profile == "W1_EXTENDED_V018" and status & 0x10:
        alarms.append("TEMPORARY_ERROR")
    if not unknown and table[code]:
        alarms.append(table[code])
    ambiguous = profile == "W1_EXTENDED_V018" and bool(status & 0x10) and code == 0
    warnings = ["PROFILE_NOT_PHYSICALLY_VALIDATED"]
    if profile == "LEGACY_TTN":
        warnings.append("STATUS_MAPPING_CONFLICTS_WITH_AXIOMA_V2")
    if ambiguous:
        warnings.append("TEMPORARY_ERROR_EMPTY_PIPE_POSSIBLE")
    if unknown:
        warnings.append("UNKNOWN_OPERATING_CODE")
    if reserved:
        warnings.append("UNKNOWN_LOW_STATUS_BITS")
    if current == 0 or history == 0:
        warnings.append("ZERO_TIMESTAMP")
    if history > current:
        warnings.append("HISTORY_AFTER_CURRENT")
    def iso(timestamp: int) -> str:
        return datetime.fromtimestamp(timestamp, timezone.utc).isoformat()
    return Reading(payload, f_port, current, iso(current), status, code, reserved, unknown,
                   tuple(alarms), volume, Decimal(volume) / 1000, history, iso(history),
                   history_volume, Decimal(history_volume) / 1000, tuple(deltas), tuple(warnings),
                   profile, "DOCUMENTED_NOT_DEVICE_VALIDATED" if profile != "LEGACY_TTN" else "LEGACY_NOT_VERIFIED", ambiguous)


def decode_base64(payload: str, f_port: int, *, profile: str = "LEGACY_TTN") -> Reading:
    """Decode strict ASCII base64 and validate the binary profile."""
    if not isinstance(payload, str):
        raise DecodeError("base64 payload must be a string")
    try:
        raw = base64.b64decode(payload, validate=True)
    except (ValueError, binascii.Error) as exc:
        raise DecodeError("invalid base64") from exc
    return decode(raw, f_port, profile=profile)
