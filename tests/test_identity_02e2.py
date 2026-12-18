import json
import tempfile
import unittest
from pathlib import Path
import yaml

from samee_water.web.admin import update, read_metadata
from samee_water.web.identity_registry import change_registry, read_registry, authorize
from samee_water.web.projection import publish
from samee_water.web.data_provider import ProjectionProvider


class IdentityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.config, self.registry = self.root/'meters.yml', self.root/'identities.json'
        self.write_config('0000000000000001')

    def write_config(self, eui):
        self.config.write_text(yaml.safe_dump({'meters': [dict(id='m1', name='Original', dev_eui=eui, model='W1', enabled=True, profile='LEGACY_TTN', historical_interval_seconds=None, f_port=100)]}), encoding='utf-8')

    def project(self):
        out = self.root/'projection.json'
        publish(self.config, self.root, out, self.root/'metadata.json', self.registry)
        return ProjectionProvider(out).snapshot()[0]

    def test_replacement_and_explicit_adoption(self):
        change_registry(self.config, self.root, self.registry, 'm1')
        original = self.project()
        self.assertTrue(authorize(self.registry, 'm1', original['commercial_identity']))
        update(self.config, self.root, 'm1', {'name':'Apartamento 101'})
        self.assertEqual(self.project()['name'], 'Apartamento 101')
        self.write_config('0000000000000002')
        replaced = self.project()
        self.assertEqual(replaced['name'], 'Original')
        self.assertIsNone(replaced['commercial_identity'])
        with self.assertRaises(ValueError):
            change_registry(self.config, self.root, self.registry, 'm1')
        change_registry(self.config, self.root, self.registry, 'm1', adopt=True)
        new = self.project()
        self.assertEqual(new['name'], 'Apartamento 101')
        self.assertFalse(authorize(self.registry, 'm1', original['commercial_identity']))
        self.assertTrue(authorize(self.registry, 'm1', new['commercial_identity']))
        self.assertEqual(len(read_registry(self.registry)['history']), 2)

    def test_retired_and_unknown_fail_closed(self):
        change_registry(self.config, self.root, self.registry, 'm1')
        old = self.project()
        change_registry(self.config, self.root, self.registry, 'm1', retire=True)
        self.assertFalse(authorize(self.registry, 'm1', old['commercial_identity']))
        self.assertFalse(authorize(self.registry, 'missing', old['commercial_identity']))
        self.assertIsNone(self.project()['commercial_identity'])

    def test_legacy_adoption_requires_decision(self):
        update(self.config, self.root, 'm1', {'name': 'Legacy'})
        with self.assertRaises(ValueError):
            change_registry(self.config, self.root, self.registry, 'm1')
        change_registry(self.config, self.root, self.registry, 'm1', adopt=True)
        self.assertEqual(read_metadata(self.root/'metadata.json')['m1']['name'], 'Legacy')
        self.assertEqual(self.project()['name'], 'Legacy')
