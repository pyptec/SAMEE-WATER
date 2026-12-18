"""Synthetic-only local fixture for manual Chrome headless verification."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import urlsplit, parse_qs

ROOT = Path(__file__).resolve().parents[1]
METER = {'id': '1', 'name': 'Apartamento 101', 'technical_name': 'nombre-original-sintetico', 'device_id_ttn': 'dispositivo-sintetico', 'location': 'Primer piso', 'description': 'Medidor independiente', 'reference': 'AP-101', 'status': 'sin_datos', 'volume_liters': None, 'model': 'W1'}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split('?', 1)[0]
        if path == '/harness':
            query = parse_qs(urlsplit(self.path).query)
            width = int(query.get('width', ['390'])[0])
            target = '/medidores/1' if query.get('detail') == ['1'] else '/'
            data = (f'<html><body style="margin:0"><iframe id="frame" src="{target}" style="width:{width}px;height:1100px;border:0"></iframe>'
                    '<pre id="result"></pre><script>setTimeout(()=>{let d=document.querySelector("iframe").contentDocument;document.querySelector("#result").textContent=d.querySelector("#visual-test-result")?.textContent||"MISSING"},2000)</script></body></html>').encode()
            mime = 'text/html; charset=utf-8'
        elif path == '/api/v0/estado':
            data, mime = {'refresh_seconds': 60}, 'application/json'
        elif path == '/api/v0/medidores':
            data, mime = {'medidores': [METER]}, 'application/json'
        elif path == '/api/v0/medidores/1':
            data, mime = METER, 'application/json'
        elif path == '/' or path == '/medidores/1':
            data, mime = (ROOT / 'dashboard/index.html').read_bytes(), 'text/html; charset=utf-8'
            probe = b'''<script>setTimeout(()=>{let result={name:document.body.innerText.includes('Apartamento 101'),width:innerWidth,overflow:document.documentElement.scrollWidth>innerWidth,tabs:{}};document.querySelectorAll('[data-tab]').forEach(b=>{b.click();result.tabs[b.dataset.tab]=document.body.innerText.includes('Apartamento 101')});let p=document.createElement('pre');p.id='visual-test-result';p.textContent=JSON.stringify(result);document.body.appendChild(p)},400)</script>'''
            data = data.replace(b'</body>', probe + b'</body>')
        elif path.startswith('/assets/') and '..' not in path:
            file = ROOT / 'dashboard' / path.removeprefix('/assets/')
            if not file.is_file():
                self.send_error(404)
                return
            data = file.read_bytes()
            mime = {'.css': 'text/css', '.js': 'text/javascript', '.png': 'image/png'}.get(file.suffix, 'application/octet-stream')
        else:
            self.send_error(404)
            return
        if isinstance(data, dict):
            data = json.dumps(data).encode()
        self.send_response(200)
        self.send_header('Content-Type', mime)
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == '__main__':
    HTTPServer(('127.0.0.1', 18765), Handler).serve_forever()
