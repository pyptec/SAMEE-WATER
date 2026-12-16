"""Comprobar que los paquetes iniciales pueden importarse sin servicios."""
import importlib
import unittest


class ImportTests(unittest.TestCase):
    def test_packages_import(self):
        for name in ("samee_water", "samee_water.config", "samee_water.decoders",
                     "samee_water.ingestion", "samee_water.storage", "samee_water.api",
                     "samee_water.billing", "samee_water.reports"):
            with self.subTest(package=name):
                self.assertIsNotNone(importlib.import_module(name))


if __name__ == "__main__":
    unittest.main()
