"""Synthetic administrative security tests, no real passwords or meters."""
import json
import tempfile
import time
import unittest
from unittest.mock import patch
from datetime import datetime, timezone
from pathlib import Path

from fastapi.testclient import TestClient
from samee_water.web.admin import read_document
from samee_water.web.admin_app import create_admin_app, application
from samee_water.web.admin_credentials import create_record
from samee_water.web.app import create_app
from samee_water.web.data_provider import ProjectionProvider


class AdminWebTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.auth = self.root / 'auth.json'
        self.auth.write_text(json.dumps(create_record('operator', 'synthetic-password-123')), encoding='utf-8')
        self.projection = self.root / 'projection.json'
        self.projection.write_text(json.dumps({'generated_utc': datetime.now(timezone.utc).isoformat(), 'meters': [{'id': 'm1', 'name': 'Original', 'model': 'W1', 'technical_name': 'Original'}]}), encoding='utf-8')
        self.allowed = {'m1'}
        self.app = create_admin_app(self.projection, self.root, self.auth, authorization_check=lambda meter: meter in self.allowed)
        self.client = TestClient(self.app, base_url='https://localhost:8443')
        self.origin = {'origin': 'https://localhost:8443'}

    def login(self):
        return self.client.post('/api/login', headers=self.origin, json={'username': 'operator', 'password': 'synthetic-password-123'})

    def test_login_cookie_csrf_save_conflict_and_logout(self):
        self.assertEqual(self.client.get('/api/meters').status_code, 401)
        response = self.login()
        self.assertEqual(response.status_code, 200)
        cookie = response.headers['set-cookie'].lower()
        for flag in ('secure', 'httponly', 'samesite=strict'):
            self.assertIn(flag, cookie)
        csrf = response.json()['csrf']
        current = self.client.get('/api/meters/m1').json()
        data = {'fields': {'name': 'Apartamento 101', 'location': 'Piso', 'description': 'agua', 'reference': 'AP-101'}, 'version': current['version'], 'reset': False}
        self.assertEqual(self.client.put('/api/meters/m1', headers=self.origin, json=data).status_code, 403)
        headers = {**self.origin, 'x-csrf-token': csrf}
        self.assertEqual(self.client.put('/api/meters/m1', headers=headers, json=data).status_code, 200)
        self.assertEqual(self.client.put('/api/meters/m1', headers=headers, json=data).status_code, 409)
        self.assertEqual(self.client.put('/api/meters/missing', headers=headers, json=data).status_code, 404)
        doc = read_document(self.root / 'metadata.json')
        self.assertEqual(doc['audit'][-1]['actor'], 'operator')
        self.assertEqual(doc['meters']['m1']['name'], 'Apartamento 101')
        self.assertEqual(self.client.post('/api/logout', headers=headers, json={}).status_code, 200)
        self.assertEqual(self.client.get('/api/meters').status_code, 401)

    def test_wrong_origin_http_rate_and_expiry(self):
        self.assertEqual(self.client.post('/api/login', headers={'origin': 'https://evil.invalid'}, json={'username':'operator','password':'x'}).status_code, 403)
        insecure = TestClient(self.app, base_url='http://localhost:8443')
        self.assertEqual(insecure.get('/').status_code, 403)
        for _ in range(5):
            self.assertEqual(self.client.post('/api/login', headers=self.origin, json={'username':'wrong','password':'wrong'}).status_code, 401)
        self.assertEqual(self.login().status_code, 429)
        self.app = create_admin_app(self.projection, self.root, self.auth)
        self.client = TestClient(self.app, base_url='https://localhost:8443')
        self.assertEqual(self.login().status_code, 200)
        next(iter(self.app.state.sessions.values()))['expires'] = time.monotonic() - 1
        self.assertEqual(self.client.get('/api/meters').status_code, 401)

    def test_reset_validation_and_credentials_change(self):
        csrf = self.login().json()['csrf']
        headers = {**self.origin, 'x-csrf-token': csrf}
        state = self.client.get('/api/meters/m1').json()
        url = '/api/meters/m1'
        bad = {'fields': {'dev_eui': 'secret'}, 'version': state['version'], 'reset': False}
        self.assertEqual(self.client.put(url, headers=headers, json=bad).status_code, 422)
        good = {'fields': {'name': '<script>alert(1)</script>'}, 'version': state['version'], 'reset': False}
        self.assertEqual(self.client.put(url, headers=headers, json=good).status_code, 200)
        current = self.client.get(url).json()
        self.assertNotIn('synthetic-password', json.dumps(current))
        self.assertEqual(self.client.put(url, headers=headers, json={'fields': {}, 'version': current['version'], 'reset': True}).status_code, 200)
        self.assertNotIn('m1', read_document(self.root / 'metadata.json')['meters'])
        self.auth.write_text(json.dumps(create_record('operator', 'another-synthetic-password')), encoding='utf-8')
        self.assertEqual(self.client.get('/api/meters').status_code, 401)

    def test_missing_tls_fails_closed(self):
        with patch.dict('os.environ', {'SAMEE_ADMIN_CERT': str(self.root/'missing-cert'), 'SAMEE_ADMIN_KEY': str(self.root/'missing-key'), 'SAMEE_ADMIN_AUTH': str(self.auth)}):
            with self.assertRaises(RuntimeError):
                application()

    def test_revoked_after_form_loaded(self):
        csrf = self.login().json()['csrf']
        current = self.client.get('/api/meters/m1').json()
        self.allowed.clear()
        response = self.client.put('/api/meters/m1', headers={**self.origin, 'x-csrf-token': csrf}, json={'fields': {'name': 'x'}, 'version': current['version'], 'reset': False})
        self.assertEqual(response.status_code, 503)
        self.assertFalse((self.root / 'metadata.json').exists())

    def test_no_authority_fails_closed(self):
        app = create_admin_app(self.projection, self.root, self.auth)
        client = TestClient(app, base_url='https://localhost:8443')
        csrf = client.post('/api/login', headers=self.origin, json={'username': 'operator', 'password': 'synthetic-password-123'}).json()['csrf']
        version = client.get('/api/meters/m1').json()['version']
        response = client.put('/api/meters/m1', headers={**self.origin, 'x-csrf-token': csrf}, json={'fields': {'name': 'x'}, 'version': version, 'reset': False})
        self.assertEqual(response.status_code, 503)

    def test_local_resources_without_external_connection(self):
        client = TestClient(create_app(ProjectionProvider(self.projection)))
        with patch('socket.create_connection', side_effect=AssertionError('unexpected internet connection')):
            self.assertEqual(client.get('/').status_code, 200)
            self.assertEqual(client.get('/assets/css/style.css').status_code, 200)
            self.assertEqual(client.get('/assets/js/app.js').status_code, 200)
            self.assertEqual(client.get('/assets/img/logo_pyp.png').status_code, 200)
            self.assertEqual(client.get('/api/v0/medidores').json()['medidores'][0]['name'], 'Original')
            self.assertIn(client.put('/api/v0/medidores/m1', json={}).status_code, (404, 405))
