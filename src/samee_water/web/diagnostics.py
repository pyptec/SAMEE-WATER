"""Bounded, conservative diagnostics computed inside the private projector."""
import base64
import binascii
import json
import math
import os
import re
import statistics
from decimal import Decimal
from datetime import datetime, timedelta, timezone


def parse_time(value):
    if not isinstance(value, str) or len(value) > 64:
        return None
    try:
        canonical = re.sub(r'(\.\d{6})\d+(?=Z|[+-]\d{2}:\d{2}$)', r'\1', value)
        parsed = datetime.fromisoformat(canonical.replace('Z', '+00:00'))
        return parsed if parsed.tzinfo is not None and parsed.utcoffset() is not None else None
    except (ValueError, OverflowError):
        return None


def number(value):
    try:
        return value if type(value) in (int, float) and math.isfinite(value) else None
    except OverflowError:
        return None


def policy():
    """Read optional global thresholds; invalid configuration fails projection."""
    try:
        raw = os.getenv('SAMEE_DIAG_EXPECTED_SECONDS', '')
        expected = float(raw) if raw else None
        late = float(os.getenv('SAMEE_DIAG_LATE_FACTOR', '1.5'))
        missing = float(os.getenv('SAMEE_DIAG_MISSING_FACTOR', '3'))
        if (expected is not None and (not math.isfinite(expected) or not 60 <= expected <= 31536000)) or not (math.isfinite(late) and math.isfinite(missing) and 1 <= late < missing <= 100):
            raise ValueError()
        return expected, late, missing
    except ValueError:
        raise ValueError('invalid diagnostic policy') from None


def interval_details(entries):
    seen, previous, values = set(), None, []
    for stamp, rec in entries:
        counter, session = rec.get('frame_counter'), rec.get('session_key_id')
        if type(counter) is not int or not 0 <= counter <= 4294967295:
            previous = None
            values.clear()
            continue
        if session is not None and (not isinstance(session, str) or len(session) > 256):
            previous = None
            values.clear()
            continue
        key = (session, counter)
        if key in seen:
            continue
        seen.add(key)
        if previous is not None:
            old_stamp, old_counter, old_session = previous
            if session == old_session and counter == old_counter + 1 and stamp > old_stamp:
                values.append((stamp - old_stamp).total_seconds())
            else:
                # A gap, reset or session change cannot confirm continuity.
                values.clear()
        previous = (stamp, counter, session)
    return values, previous[0] if previous is not None else None


def intervals(entries):
    return interval_details(entries)[0]


def battery_data(entries):
    battery = None
    for stamp, rec in entries:
        try:
            encoded = rec['raw_mqtt_base64']
            if not isinstance(encoded, str) or len(encoded) > 1398104:
                continue
            raw = base64.b64decode(encoded, validate=True)
            if len(raw) > 1048576:
                continue
            event = json.loads(raw)
            event = event.get('data', event)
            uplink = event['uplink_message']
            field = uplink['last_battery_percentage']
            report = field.get('received_at') if isinstance(field, dict) else None
            report = report if parse_time(report) else None
            value = number(field.get('value') if isinstance(field, dict) else field)
            if value is None or not 0 <= value <= 100:
                continue
            old_report = battery['reported_at'] if battery else None
            def report_key(text):
                parsed = parse_time(text).astimezone(timezone.utc)
                fraction = re.search(r'\.(\d+)(?=Z|[+-]\d{2}:\d{2}$)', text)
                return (parsed.replace(microsecond=0), Decimal('0.' + fraction.group(1)) if fraction else Decimal(0))
            if report and old_report and report_key(report) < report_key(old_report):
                continue
            changed = battery is None or battery['percentage'] != value
            changed = changed or bool(report and (not old_report or report_key(report) != report_key(old_report)))
            if changed:
                # TTN's numeric last value does not prove when it was measured.
                provider_stamp = event.get('received_at')
                provider_stamp = provider_stamp if parse_time(provider_stamp) else None
                battery = {'percentage': value, 'reported_at': report, 'measurement_at': None,
                           'first_observed_provider_utc': provider_stamp,
                           'first_observed_utc': stamp.isoformat(),
                           'frame_counter': rec.get('frame_counter') if type(rec.get('frame_counter')) is int else None,
                           'source': 'TTN last_battery_percentage', 'availability': 'reported' if report else 'reported_original_date_unknown'}
        except (KeyError, ValueError, TypeError, AttributeError, UnicodeError, binascii.Error):
            continue
    return battery


def project_diagnostics(entries, now=None, meter_policy=None):
    now = now or datetime.now(timezone.utc)
    expected, late, missing = policy()
    settings = meter_policy or {}
    expected = settings.get('expected_interval_seconds', expected)
    late = settings.get('late_factor', late)
    missing = settings.get('missing_factor', missing)
    if not 1 <= late < missing <= 100:
        raise ValueError('invalid diagnostic policy')
    observed, anchor = interval_details(entries)
    last = entries[-1][0]
    age = (now - (anchor or last)).total_seconds()
    representative = statistics.median(observed) if len(observed) >= 3 else None
    estimated = expected or representative or (observed[-1] if observed else None)
    if expected is None or age < 0:
        status = 'recibida'
    elif age > expected * missing:
        status = 'sin_comunicacion'
    elif age > expected * late:
        status = 'atrasada'
    else:
        status = 'normal'
    try:
        next_at = ((anchor or last) + timedelta(seconds=estimated)).isoformat() if estimated else None
    except OverflowError:
        next_at = None
    battery = battery_data(entries)
    last_record = entries[-1][1]
    def below(field, value):
        threshold = settings.get(field)
        return value < threshold if threshold is not None and value is not None else None
    return {'battery': battery, 'status': status,
            'diagnostic_thresholds': settings,
            'battery_low': below('low_battery_percent', battery['percentage'] if battery else None),
            'rssi_low': below('rssi_min_dbm', number(last_record.get('rssi'))),
            'snr_low': below('snr_min_db', number(last_record.get('snr'))),
            'configured_interval_seconds': expected, 'observed_interval_seconds': observed[-1] if observed else None,
            'observed_interval_count': len(observed), 'representative_interval_seconds': representative,
            'next_estimated_at': next_at, 'estimate_basis': 'configurado' if expected else 'observado_preliminar' if observed and representative is None else 'observado' if representative else None,
            'interval_difference_seconds': observed[-1] - expected if observed and expected else None,
            'interval_confirmation': 'configurado' if expected else 'no_confirmado',
            'mqtt_status': None}
