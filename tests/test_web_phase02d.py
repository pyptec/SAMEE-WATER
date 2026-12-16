"""Synthetic offline tests for the read-only web prototype."""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime, timezone
import yaml
from fastapi.testclient import TestClient
from samee_water.web.app import create_app
from samee_water.web.data_provider import DataProvider
from samee_water.web.data_provider import ProjectionProvider
from samee_water.web.projection import publish

class WebTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name); self.config=self.root/'meters.yml'
        self.configure(1)
        self.provider=DataProvider(self.config,self.root,cache_seconds=0)
        self.client=TestClient(create_app(self.provider))
    def configure(self,n,disabled=False):
        values=[dict(id=f'meter-{i}',name=f'Sintético {i}',dev_eui=f'{i+1:016X}',model='W1',enabled=not(disabled and i==0),profile='LEGACY_TTN',historical_interval_seconds=None,f_port=100) for i in range(n)]
        self.config.write_text(yaml.safe_dump({'meters':values}),encoding='utf-8')
    def test_counts_and_disabled(self):
        for n in (0,1,2,5,10):
            self.configure(n)
            self.assertEqual(len(self.client.get('/api/v0/medidores').json()['medidores']),n)
        self.configure(2,True)
        self.assertEqual(len(self.client.get('/api/v0/medidores').json()['medidores']),1)
        self.assertEqual(self.client.get('/medidores/meter-0').status_code,404)
    def test_page_logo_and_missing(self):
        self.assertEqual(self.client.get('/').status_code,200)
        self.assertEqual(self.client.get('/assets/img/logo_pyp.png').status_code,200)
        self.assertEqual(self.client.get('/medidores/meter-0').status_code,200)
        self.assertEqual(self.client.get('/medidores/missing').status_code,404)
        self.assertEqual(self.client.get('/api/v0/medidores/meter-0').json()['status'],'sin_datos')
        self.assertEqual(self.client.get('/assets/README.md').status_code,404)
    def test_capture_synthetic_incomplete_invalid_and_duplicate(self):
        record={'classification':'reading','dev_eui':'0000000000000001','meter_id':'meter-0','received_local_utc':'2020-01-01T00:00:00+00:00','reading':{'volume_liters':341},'rssi':-30,'snr':5}
        path=self.root/'uplinks.jsonl'; line=json.dumps(record)+'\n'
        path.write_text('not-json\n'+line+line+'{',encoding='utf-8')
        result=self.client.get('/api/v0/medidores/meter-0').json()
        self.assertEqual((result['volume_liters'],result['status']),(341,'atrasada'))
        self.assertEqual(len(self.client.get('/api/v0/medidores').json()['medidores']),1)
    def test_filter_validation(self):
        url='/api/v0/medidores/meter-0/lecturas'
        self.assertEqual(self.client.get(url,params={'desde':'bad','hasta':'bad'}).status_code,422)
        self.assertEqual(self.client.get(url,params={'desde':'2026-01-01T00:00:00+00:00','hasta':'2026-01-02T00:00:00+00:00'}).status_code,200)
        self.assertEqual(self.client.get(url,params={'desde':'2026-01-02T00:00:00+00:00','hasta':'2026-01-01T00:00:00+00:00'}).status_code,422)
    def test_no_raw_or_private_data(self):
        self.assertNotIn('dev_eui',self.client.get('/api/v0/medidores/meter-0').json())
        self.assertEqual(self.client.get('/health').json(),{'status':'ok'})

    def test_projection_and_invalid_timestamps(self):
        record={'classification':'reading','dev_eui':'0000000000000001','meter_id':'meter-0','received_local_utc':123,'reading':{'volume_liters':1}}
        (self.root/'uplinks.jsonl').write_text(json.dumps(record)+'\n',encoding='utf-8')
        out=self.root/'meters.json'
        publish(self.config,self.root,out)
        data=ProjectionProvider(out).snapshot()
        self.assertEqual(data[0]['status'],'sin_datos')
        self.assertNotIn('dev_eui',data[0])
        out.write_text('{',encoding='utf-8')
        with self.assertRaises(OSError): ProjectionProvider(out).snapshot()

    def test_bounded_rotation_and_counter_reset(self):
        path=self.root/'uplinks.jsonl.1'
        def record(liters,stamp):
            return json.dumps({'classification':'reading','dev_eui':'0000000000000001','meter_id':'meter-0','received_local_utc':stamp,'reading':{'volume_liters':liters}})+'\n'
        path.write_text(record(900,'2020-01-01T00:00:00+00:00'),encoding='utf-8')
        (self.root/'uplinks.jsonl').write_text(record(10,'2020-01-02T00:00:00+00:00'),encoding='utf-8')
        self.assertEqual(self.provider.snapshot()[0]['volume_liters'],10)
        limited=DataProvider(self.config,self.root,cache_seconds=0,max_bytes=10)
        self.assertIsNone(limited.snapshot()[0]['volume_liters'])
