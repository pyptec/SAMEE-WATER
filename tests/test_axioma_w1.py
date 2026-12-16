"""Real fixture tests and explicitly synthetic protocol edge cases."""
import base64
import copy
import json
import struct
import unittest
from decimal import Decimal
from pathlib import Path

from samee_water.decoders.axioma_w1 import DecodeError, decode, decode_base64
from samee_water.decoders.ttn import normalize

FIXTURE = Path(__file__).parent / "fixtures" / "axioma_uplink.json"


def packet(status=0, current=1000, history=900, volume=123, old=100, deltas=None):
    return struct.pack("<IBIII15H", current, status, volume, history, old, *(deltas or [0] * 15))


class RealFixtureTests(unittest.TestCase):
    def setUp(self):
        self.event = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.up = self.event["uplink_message"]

    def test_real_fields_match_ttn(self):
        r = decode_base64(self.up["frm_payload"], self.up["f_port"])
        expected = self.up["decoded_payload"]
        comparisons = {"payload_length": len(r.raw_payload), "meter_timestamp_unix": r.meter_timestamp_unix,
                       "history_timestamp_unix": r.history_timestamp_unix, "volume_liters": r.volume_liters,
                       "history_volume_liters": r.history_volume_liters, "status_raw": r.status_raw,
                       "alarm_dry_pipe": "DRY_PIPE" in r.alarms, "delta_count": len(r.delta_values_raw),
                       "delta_liters": list(r.delta_values_raw)}
        for key, value in comparisons.items():
            with self.subTest(field=key):
                self.assertEqual(value, expected[key])
        self.assertEqual(r.volume_m3, Decimal("0.341"))

    def test_real_time_offsets(self):
        n = normalize(self.event)
        self.assertEqual(n.meter_minus_ttn_seconds, Decimal("-572.754519849"))
        self.assertEqual(n.gateways[0].offset_from_ttn_seconds, Decimal("2288.560480151"))
        self.assertEqual(n.current_minus_history_seconds, 57393)
        self.assertIn("MEASUREMENT_AGE_EXCEEDS_THRESHOLD", n.warnings)
        self.assertIn("GATEWAY_TTN_CLOCK_SKEW", n.warnings)


class SyntheticDecoderTests(unittest.TestCase):
    def test_base64_round_trip(self):
        raw = packet()
        self.assertEqual(decode_base64(base64.b64encode(raw).decode(), 100).raw_payload, raw)

    def test_bad_base64(self):
        for value in ("@@@", "a", "", 12):
            with self.subTest(value=value), self.assertRaises(DecodeError):
                decode_base64(value, 100)

    def test_bad_port_and_lengths(self):
        for raw, port in ((packet(), 1), (packet(), True), (b"", 100), (packet()[:-1], 100),
                          (packet() + b"x", 100), (b"x" * 45, 100), ("x" * 47, 100)):
            with self.subTest(length=len(raw), port=port), self.assertRaises(DecodeError):
                decode(raw, port)

    def test_little_endian_unsigned_and_deltas(self):
        deltas = [0x1234, 0xABCD] + list(range(13))
        r = decode(packet(current=0x12345678, history=123, volume=0xFEDCBA98, old=0x80000000, deltas=deltas), 100)
        self.assertEqual(r.meter_timestamp_unix, 0x12345678)
        self.assertEqual(r.volume_liters, 0xFEDCBA98)
        self.assertEqual(r.history_volume_liters, 0x80000000)
        self.assertEqual(r.delta_values_raw, tuple(deltas))
        self.assertEqual(r.volume_m3, Decimal(0xFEDCBA98) / 1000)

    def test_each_legacy_alarm_and_combinations(self):
        cases = {4: {"LOW_BATTERY"}, 8: {"PERMANENT_ERROR"}, 16: {"DRY_PIPE"}, 32: {"LEAK"},
                 96: {"BACKFLOW"}, 128: {"FREEZE"}, 160: {"BURST"},
                 0x1C: {"LOW_BATTERY", "PERMANENT_ERROR", "DRY_PIPE"}, 0: set()}
        for status, expected in cases.items():
            with self.subTest(status=status):
                self.assertEqual(set(decode(packet(status=status), 100).alarms), expected)

    def test_unknown_status(self):
        r = decode(packet(status=0x51), 100)
        self.assertTrue(r.unknown_operating_code)
        self.assertEqual(r.unknown_status_bits, 1)
        self.assertIn("UNKNOWN_OPERATING_CODE", r.warnings)
        self.assertIn("UNKNOWN_LOW_STATUS_BITS", r.warnings)
        self.assertEqual(r.alarms, ())

    def test_timestamp_quality(self):
        r = decode(packet(current=0, history=1), 100)
        self.assertIn("ZERO_TIMESTAMP", r.warnings)
        self.assertIn("HISTORY_AFTER_CURRENT", r.warnings)
        self.assertEqual(r.meter_timestamp_utc, "1970-01-01T00:00:00+00:00")


class SyntheticNormalizationTests(unittest.TestCase):
    def setUp(self):
        self.event = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def test_wrapped_and_direct(self):
        self.assertEqual(normalize(self.event).reading, normalize({"data": self.event}).reading)
        self.assertEqual(normalize(self.event).application_id, "medidor-agua-jp")

    def test_optional_fields_and_radio(self):
        up = self.event["uplink_message"]
        up.pop("rx_metadata")
        up["settings"] = {"frequency": "923200000", "data_rate": {"lora": {"spreading_factor": 10, "bandwidth": 125000}}}
        up["session_key_id"] = "opaque"
        up["consumed_airtime"] = "0.5s"
        n = normalize(self.event)
        self.assertEqual(n.gateways, ())
        self.assertEqual((n.frequency, n.spreading_factor, n.bandwidth, n.airtime), ("923200000", 10, 125000, "0.5s"))
        self.assertEqual(n.session_key_id, "opaque")

    def test_multiple_gateways_and_original_copy(self):
        second = {"gateway_ids": {"gateway_id": "second", "eui": "0123"}, "rssi": -50}
        self.event["uplink_message"]["rx_metadata"].append(second)
        original = copy.deepcopy(self.event)
        n = normalize(self.event)
        self.assertEqual(len(n.gateways), 2)
        self.assertEqual(n.gateways[1].gateway_eui, "0123")
        self.assertIsNone(n.gateways[1].offset_from_ttn_seconds)
        self.event.clear()
        self.assertEqual(n.raw_event, original)

    def test_invalid_structure_and_invalid_time(self):
        for item in (None, {}, {"data": []}, {"end_device_ids": {}, "uplink_message": {}}):
            with self.subTest(item=item), self.assertRaises(DecodeError):
                normalize(item)
        self.event["received_at"] = "2020-01-01T00:00:00"
        with self.assertRaises(DecodeError):
            normalize(self.event)

    def test_two_devices_independent(self):
        other = copy.deepcopy(self.event)
        other["end_device_ids"]["dev_eui"] = "0000000000000002"
        other["uplink_message"]["frm_payload"] = base64.b64encode(packet(volume=42)).decode()
        first, second = normalize(self.event), normalize(other)
        self.assertNotEqual(first.dev_eui, second.dev_eui)
        self.assertEqual((first.reading.volume_liters, second.reading.volume_liters), (341, 42))

    def test_configurable_clock_threshold(self):
        n = normalize(self.event, max_clock_skew_seconds=3000)
        self.assertNotIn("MEASUREMENT_AGE_EXCEEDS_THRESHOLD", n.warnings)
        self.assertNotIn("GATEWAY_TTN_CLOCK_SKEW", n.warnings)
        with self.assertRaises(DecodeError):
            normalize(self.event, max_clock_skew_seconds=-1)
