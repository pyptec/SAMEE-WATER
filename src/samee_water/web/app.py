"""Provisional local-only API; no credential or tariff access."""
import os
from urllib.parse import urlsplit
from datetime import datetime
from pathlib import Path
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from samee_water.config.meters import ConfigError
from samee_water.web.data_provider import DataProvider, ProjectionProvider, ID

ROOT = Path(__file__).resolve().parents[3]


def create_app(provider=None):
    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
    admin_url = os.getenv('SAMEE_ADMIN_URL', '')
    if admin_url:
        parsed = urlsplit(admin_url)
        if parsed.scheme != 'https' or not parsed.hostname or parsed.username or parsed.password or parsed.path not in ('', '/') or parsed.query or parsed.fragment:
            raise ValueError('SAMEE_ADMIN_URL must be a valid HTTPS origin')
    try:
        refresh = int(os.getenv('SAMEE_WEB_REFRESH_SECONDS', '60'))
        if not 10 <= refresh <= 3600:
            raise ValueError()
    except ValueError:
        raise ValueError('SAMEE_WEB_REFRESH_SECONDS must be between 10 and 3600') from None
    projection = os.getenv('SAMEE_WEB_PROJECTION')
    provider = provider or (ProjectionProvider(projection) if projection else DataProvider(os.getenv('SAMEE_METERS', '/etc/samee-water/medidores.yml'), os.getenv('SAMEE_CAPTURES', '/var/lib/samee-water/captures'), cache_seconds=refresh))
    for directory in ('css', 'js', 'img'):
        app.mount('/assets/' + directory, StaticFiles(directory=ROOT / 'dashboard' / directory), name='assets-' + directory)

    def meters():
        try:
            return provider.snapshot()
        except (ConfigError, OSError):
            raise HTTPException(503, 'Datos no disponibles') from None

    def meter(meter_id):
        if not ID.fullmatch(meter_id):
            raise HTTPException(404, 'Medidor no disponible')
        item = next((m for m in meters() if m['id'] == meter_id), None)
        if item is None:
            raise HTTPException(404, 'Medidor no disponible')
        return item

    @app.get('/')
    def home():
        return FileResponse(ROOT / 'dashboard/index.html')

    @app.get('/medidores/{meter_id}')
    def detail(meter_id: str):
        meter(meter_id)
        return FileResponse(ROOT / 'dashboard/index.html')

    @app.get('/api/v0/medidores')
    def list_meters():
        return {'medidores': meters()}

    @app.get('/api/v0/medidores/{meter_id}')
    def get_meter(meter_id: str):
        return meter(meter_id)

    @app.get('/api/v0/medidores/{meter_id}/lecturas')
    def readings(meter_id: str, desde: str = Query(..., max_length=32), hasta: str = Query(..., max_length=32)):
        meter(meter_id)
        try:
            start, end = datetime.fromisoformat(desde), datetime.fromisoformat(hasta)
            if start.tzinfo is None or end.tzinfo is None or start >= end or (end-start).days > 366:
                raise ValueError()
        except (ValueError, TypeError):
            raise HTTPException(422, 'Período inválido') from None
        return {'lecturas': [], 'estado': 'Histórico no disponible en el prototipo'}

    @app.get('/api/v0/estado')
    def status():
        return {'estado': 'prototipo', 'medidores_habilitados': len(meters()), 'refresh_seconds': refresh, 'admin_url': admin_url or None}

    @app.get('/health')
    def health():
        return {'status': 'ok'}

    return app


app = create_app()
