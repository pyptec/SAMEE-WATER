"""Synthetic profiles and YAML validation; no physical alarm validation."""
import copy
import hashlib
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
import yaml

from samee_water.config.meters import ConfigError, load_meters
from samee_water.decoders.axioma_w1 import DecodeError, decode
from samee_water.decoders.ttn import normalize
from test_axioma_w1 import packet, FIXTURE


class ProfileTests(unittest.TestCase):
    def test_profiles_and_ambiguity(self):
        legacy = decode(packet(status=0x10), 100)
        v018 = decode(packet(status=0x10), 100, profile="W1_EXTENDED_V018")
        v20 = decode(packet(status=0x10), 100, profile="W1_F1_EXTENDED_V20")
        self.assertIn("DRY_PIPE", legacy.alarms)
        self.assertIn("TEMPORARY_ERROR", v018.alarms)
        self.assertTrue(v018.ambiguous_status)
        self.assertIn("DRY_PIPE", v20.alarms)
        self.assertNotEqual(legacy.profile, v018.profile)
        self.assertEqual(v20.status_raw, 0x10)

    def test_documented_tables_and_low_battery(self):
        for code, expected in {0x10:"DRY_PIPE",0x30:"LEAK",0x70:"BACKFLOW",0x90:"LOW_TEMPERATURE",0xB0:"BURST",0xD0:"TAMPER"}.items():
            with self.subTest(profile="v20", code=code):
                self.assertIn(expected, decode(packet(status=code | 4), 100, profile="W1_F1_EXTENDED_V20").alarms)
                self.assertIn("LOW_BATTERY", decode(packet(status=code | 4), 100, profile="W1_F1_EXTENDED_V20").alarms)
        for code, expected in {0x20:"LEAK",0x60:"BACKFLOW",0x80:"FREEZE",0xA0:"BURST"}.items():
            with self.subTest(profile="v018", code=code):
                r=decode(packet(status=code | 0x10 | 4),100,profile="W1_EXTENDED_V018")
                self.assertEqual(set(r.alarms), {expected,"TEMPORARY_ERROR","LOW_BATTERY"})
        self.assertTrue(decode(packet(status=0x50),100,profile="W1_F1_EXTENDED_V20").unknown_operating_code)
        with self.assertRaises(DecodeError): decode(packet(),100,profile="UNKNOWN")

    def test_fixture_preserved(self):
        self.assertEqual(hashlib.sha256(FIXTURE.read_bytes()).hexdigest(), "509d1c8e96e31801d35e23d1e7259f775011397f88f07dea33c7eece613c6097")
        j=json.loads(FIXTURE.read_text(encoding="utf-8"))
        for profile in ("LEGACY_TTN","W1_EXTENDED_V018","W1_F1_EXTENDED_V20"):
            self.assertEqual(normalize(j, profile=profile).reading.volume_liters,341)

    def test_time_categories(self):
        j=json.loads(FIXTURE.read_text(encoding="utf-8")); n=normalize(j)
        self.assertIn("MEASUREMENT_AGE_EXCEEDS_THRESHOLD",n.warnings)
        self.assertNotIn("METER_TTN_CLOCK_SKEW",n.warnings)
        j["received_at"]="2020-01-01T00:00:00Z"
        self.assertIn("METER_TIMESTAMP_FUTURE",normalize(j).warnings)
        self.assertIn("ZERO_TIMESTAMP",decode(packet(current=0),100).warnings)
        self.assertIn("HISTORY_AFTER_CURRENT",decode(packet(current=1,history=2),100).warnings)


class MeterConfigTests(unittest.TestCase):
    def setUp(self):
        self.data={"meters":[{"id":f"m{i}","name":f"Meter {i}","dev_eui":f"{i:016X}","model":"W1","enabled":True,"profile":"LEGACY_TTN","historical_interval_seconds":None,"f_port":100} for i in range(10)]}
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)/"meters.yml"

    def load(self, data):
        self.path.write_text(yaml.safe_dump(data),encoding="utf-8")
        return load_meters(self.path)

    def test_ten_independent(self):
        self.data["meters"][1]["profile"]="W1_EXTENDED_V018"
        result=self.load(self.data)
        self.assertEqual(len(result),10)
        self.assertIsNone(result[0].historical_interval_seconds)
        self.assertNotEqual(result[0].profile,result[1].profile)

    def test_reject_duplicates_and_bad_values(self):
        for field,value in (("id","m0"),("dev_eui","0000000000000000"),("profile","bad"),("historical_interval_seconds",0),("historical_interval_seconds",True),("f_port",103)):
            with self.subTest(field=field, value=value):
                data=copy.deepcopy(self.data); data["meters"][1][field]=value
                with self.assertRaises(ConfigError): self.load(data)

    def test_invalid_and_unsafe_yaml(self):
        for text in ("meters: [", "meters: !!python/object/apply:os.system ['echo unsafe']", "meters: []\nmeters: []\n", "meters: &x []\na: *x"):
            with self.subTest(text=text):
                self.path.write_text(text,encoding="utf-8")
                with self.assertRaises(ConfigError): load_meters(self.path)

    def test_private_files_ignored(self):
        result=subprocess.run(["git","check-ignore","config/private/meters.yml","config/tarifas.yml"],capture_output=True,text=True,check=True)
        self.assertEqual(len(result.stdout.splitlines()),2)
