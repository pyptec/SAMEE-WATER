"""Synthetic HTTP-only diagnostic fixture for local headless inspection."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
METER = {'id':'m1', 'name':'Medidor sintético', 'model':'W1', 'status':'recibida', 'volume_liters':341,
         'last_received':'2026-12-17T07:06:06.244478+00:00', 'rssi':-9, 'snr':13.2,
         'frame_counter':3, 'f_port':100, 'payload_length':47, 'provider':'TTN', 'profile':'LEGACY_TTN',
         'battery':{'percentage':96.837944,'reported_at':None,'first_observed_provider_utc':'2026-12-16T23:06:04.529233759Z','frame_counter':2,'source':'TTN last_battery_percentage'},
         'alarms':['DRY_PIPE'], 'alarm_state':'interpreted', 'observed_interval_seconds':28801.443348,
         'observed_interval_count':1, 'next_estimated_at':'2026-12-17T15:06:07.687826+00:00',
         'estimate_basis':'observado_preliminar', 'warnings':['PROFILE_NOT_PHYSICALLY_VALIDATED','STATUS_MAPPING_CONFLICTS_WITH_AXIOMA_V2']}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split('?', 1)[0]
        if path == '/api/v0/estado':
            data, mime = {'refresh_seconds':60}, 'application/json'
        elif path == '/api/v0/medidores/m1':
            data, mime = METER, 'application/json'
        elif path == '/medidores/m1':
            data, mime = (ROOT/'dashboard/index.html').read_bytes(), 'text/html; charset=utf-8'
            script = b'<script>setTimeout(()=>document.querySelector("[data-tab=diagnostico]")?.click(),600)</script>'
            data = data.replace(b'</body>', script+b'</body>')
        elif path.startswith('/assets/') and '..' not in path:
            file = ROOT/'dashboard'/path.removeprefix('/assets/')
            if not file.is_file():
                self.send_error(404); return
            data = file.read_bytes()
            mime = {'.css':'text/css','.js':'text/javascript','.png':'image/png'}.get(file.suffix,'application/octet-stream')
        else:
            self.send_error(404); return
        if isinstance(data, dict):
            data = json.dumps(data).encode()
        self.send_response(200); self.send_header('Content-Type', mime); self.send_header('Content-Length', str(len(data))); self.end_headers(); self.wfile.write(data)


if __name__ == '__main__':
    HTTPServer(('127.0.0.1', 18766), Handler).serve_forever()
