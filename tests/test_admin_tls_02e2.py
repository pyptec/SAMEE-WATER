"""Real loopback TLS smoke test with disposable synthetic credentials and CA."""
import json
import os
import shutil
import socket
import ssl
import subprocess
import sys
import tempfile
import time
import unittest
import urllib.error
import urllib.request
import yaml
from http.cookiejar import CookieJar
from pathlib import Path

from samee_water.web.admin_credentials import create_record
from samee_water.web.identity_registry import change_registry
from samee_water.web.projection import publish
from samee_water.web.data_provider import ProjectionProvider
from samee_water.web.app import create_app
from fastapi.testclient import TestClient


class LocalTLSTests(unittest.TestCase):
    def test_https_certificate_validation_and_login(self):
        openssl = shutil.which('openssl')
        if not openssl:
            self.skipTest('OpenSSL not available for disposable TLS certificate')
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cert, key, auth = root/'cert.pem', root/'key.pem', root/'auth.json'
            result = subprocess.run([openssl, 'req', '-x509', '-newkey', 'rsa:2048', '-nodes', '-keyout', str(key), '-out', str(cert), '-days', '1', '-subj', '/CN=127.0.0.1', '-addext', 'subjectAltName=IP:127.0.0.1'], capture_output=True, timeout=30)
            if result.returncode:
                self.fail('OpenSSL certificate generation failed')
            auth.write_text(json.dumps(create_record('testadmin', 'synthetic-password-123')), encoding='utf-8')
            config, registry, projection = root/'meters.yml', root/'identities.json', root/'projection.json'
            config.write_text(yaml.safe_dump({'meters': [dict(id='m1', name='Original', dev_eui='0000000000000001', model='W1', enabled=True, profile='LEGACY_TTN', historical_interval_seconds=None, f_port=100)]}), encoding='utf-8')
            change_registry(config, root, registry, 'm1')
            publish(config, root, projection, root/'metadata.json', registry)
            with socket.socket() as sock:
                sock.bind(('127.0.0.1', 0))
                port = sock.getsockname()[1]
            origin = f'https://127.0.0.1:{port}'
            env = dict(os.environ, SAMEE_ADMIN_CERT=str(cert), SAMEE_ADMIN_KEY=str(key), SAMEE_ADMIN_AUTH=str(auth), SAMEE_ADMIN_ORIGIN=origin, SAMEE_ADMIN_DATA=tmp, SAMEE_ADMIN_REGISTRY=str(registry), SAMEE_ADMIN_PROJECTION=str(projection))
            server = subprocess.Popen([sys.executable, '-m', 'uvicorn', 'samee_water.web.admin_app:application', '--factory', '--host', '127.0.0.1', '--port', str(port), '--ssl-certfile', str(cert), '--ssl-keyfile', str(key)], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            try:
                context = ssl.create_default_context(cafile=str(cert))
                opener = urllib.request.build_opener(urllib.request.HTTPSHandler(context=context), urllib.request.HTTPCookieProcessor(CookieJar()))
                for _ in range(100):
                    if server.poll() is not None:
                        self.fail('TLS server exited before starting')
                    try:
                        with opener.open(origin+'/', timeout=1) as response:
                            self.assertEqual(response.status, 200)
                        break
                    except urllib.error.URLError:
                        time.sleep(.1)
                else:
                    self.fail('TLS server did not start')
                with self.assertRaises(urllib.error.URLError):
                    urllib.request.urlopen(origin+'/', timeout=3)
                with socket.create_connection(('127.0.0.1', port), timeout=3) as raw:
                    with self.assertRaises(ssl.SSLCertVerificationError):
                        context.wrap_socket(raw, server_hostname='wrong.invalid')
                request = urllib.request.Request(origin+'/api/login', data=json.dumps({'username': 'testadmin', 'password': 'synthetic-password-123'}).encode(), headers={'Origin': origin, 'Content-Type': 'application/json'}, method='POST')
                with opener.open(request, timeout=3) as response:
                    csrf = json.load(response)['csrf']
                with opener.open(origin+'/api/meters/m1', timeout=3) as response:
                    version = json.load(response)['version']
                fields = {'name':'Apartamento 101', 'location':'Primer piso', 'description':'Sintético', 'reference':'AP-101'}
                headers = {'Origin': origin, 'Content-Type': 'application/json', 'X-CSRF-Token': csrf}
                request = urllib.request.Request(origin+'/api/meters/m1', data=json.dumps({'fields':fields,'version':version,'reset':False}).encode(), headers=headers, method='PUT')
                with opener.open(request, timeout=3) as response:
                    self.assertTrue(json.load(response)['saved'])
                doc = json.loads((root/'metadata.json').read_text(encoding='utf-8'))
                self.assertEqual(doc['meters']['m1'], fields)
                self.assertEqual(doc['audit'][-1]['actor'], 'testadmin')
                publish(config, root, projection, root/'metadata.json', registry)
                public = TestClient(create_app(ProjectionProvider(projection)))
                self.assertEqual(public.get('/api/v0/medidores/m1').json()['name'], 'Apartamento 101')
                with opener.open(origin+'/api/meters/m1', timeout=3) as response:
                    version = json.load(response)['version']
                request = urllib.request.Request(origin+'/api/meters/m1', data=json.dumps({'fields':{},'version':version,'reset':True}).encode(), headers=headers, method='PUT')
                with opener.open(request, timeout=3) as response:
                    self.assertTrue(json.load(response)['saved'])
                request = urllib.request.Request(origin+'/api/logout', data=b'{}', headers={'Origin': origin, 'Content-Type': 'application/json', 'X-CSRF-Token': csrf}, method='POST')
                with opener.open(request, timeout=3) as response:
                    self.assertEqual(response.status, 200)
            finally:
                server.terminate()
                try:
                    server.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    server.kill()
                    server.wait()
