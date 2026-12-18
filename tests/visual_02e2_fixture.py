"""Synthetic local servers for 02E.2 visual checks; temporary keys only."""
import base64
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import yaml
from samee_water.web.admin_credentials import create_record
from samee_water.web.identity_registry import change_registry
from samee_water.web.projection import publish


def main():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        cert, key, auth = root/'cert.pem', root/'key.pem', root/'auth.json'
        subprocess.run(['openssl','req','-x509','-newkey','rsa:2048','-nodes','-keyout',str(key),'-out',str(cert),'-days','1','-subj','/CN=127.0.0.1','-addext','subjectAltName=IP:127.0.0.1'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        public_key = subprocess.run(['openssl','x509','-in',str(cert),'-pubkey','-noout'], capture_output=True, check=True).stdout
        der = subprocess.run(['openssl','pkey','-pubin','-outform','der'], input=public_key, capture_output=True, check=True).stdout
        pin = base64.b64encode(hashlib.sha256(der).digest()).decode()
        auth.write_text(json.dumps(create_record('visual-test', 'temporary-synthetic-password')), encoding='utf-8')
        config, registry, projection = root/'meters.yml', root/'identities.json', root/'projection.json'
        config.write_text(yaml.safe_dump({'meters':[dict(id='m1', name='Original sintético', dev_eui='0000000000000001', model='W1', enabled=True, profile='LEGACY_TTN', historical_interval_seconds=None, f_port=100)]}),encoding='utf-8')
        change_registry(config, root, registry, 'm1')
        publish(config, root, projection, root/'metadata.json', registry)
        env = dict(os.environ, SAMEE_ADMIN_CERT=str(cert), SAMEE_ADMIN_KEY=str(key), SAMEE_ADMIN_AUTH=str(auth), SAMEE_ADMIN_ORIGIN='https://127.0.0.1:18443', SAMEE_ADMIN_DATA=tmp, SAMEE_ADMIN_REGISTRY=str(registry), SAMEE_ADMIN_PROJECTION=str(projection), SAMEE_WEB_PROJECTION=str(projection), SAMEE_ADMIN_URL='https://127.0.0.1:18443')
        admin = subprocess.Popen([sys.executable,'-m','uvicorn','samee_water.web.admin_app:application','--factory','--host','127.0.0.1','--port','18443','--ssl-certfile',str(cert),'--ssl-keyfile',str(key)],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        web = subprocess.Popen([sys.executable,'-m','uvicorn','samee_water.web.app:app','--host','127.0.0.1','--port','18000'],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        try:
            print(json.dumps({'pin':pin}),flush=True)
            while admin.poll() is None and web.poll() is None:
                publish(config, root, projection, root/'metadata.json', registry)
                time.sleep(1)
        finally:
            for process in (admin, web):
                process.terminate()
                process.wait(timeout=10)


if __name__ == '__main__':
    main()
