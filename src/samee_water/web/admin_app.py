"""Separate administrative API. Run only under direct TLS and a dedicated user."""
import hashlib
import hmac
import json
import os
import secrets
import time
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from samee_water.web.admin import ConflictError, metadata_version, read_metadata, update
from samee_water.web.admin_credentials import verify
from samee_water.web.data_provider import ProjectionProvider
from samee_water.web.identity_registry import authorize


def create_admin_app(projection, directory, credential_path, origin='https://localhost:8443', session_seconds=1800, authorization_check=None, registry_path=None):
    if not origin.startswith('https://') or '/' in origin[8:] or not 60 <= session_seconds <= 86400:
        raise ValueError('invalid administrative origin or session duration')
    host = origin[8:]
    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
    assets = Path(__file__).resolve().parents[3] / 'dashboard' / 'admin'
    app.mount('/assets', StaticFiles(directory=assets), name='admin-assets')
    sessions, attempts = {}, {}
    app.state.sessions = sessions

    @app.middleware('http')
    async def protect(request, call_next):
        if request.scope.get('scheme') != 'https' or request.headers.get('host', '').lower() != host.lower():
            return JSONResponse({'detail': 'Acceso no autorizado'}, status_code=403)
        if request.method in ('POST', 'PUT', 'PATCH', 'DELETE'):
            if request.headers.get('origin') != origin or request.headers.get('content-type', '').split(';')[0] != 'application/json':
                return JSONResponse({'detail': 'Solicitud rechazada'}, status_code=403)
            try:
                if 'content-length' not in request.headers:
                    return JSONResponse({'detail': 'Longitud requerida'}, status_code=411)
                if int(request.headers['content-length']) > 4096:
                    return JSONResponse({'detail': 'Solicitud demasiado grande'}, status_code=413)
                body = await request.body()
                if len(body) > 4096:
                    return JSONResponse({'detail': 'Solicitud demasiado grande'}, status_code=413)
            except Exception:
                return JSONResponse({'detail': 'Solicitud inválida'}, status_code=400)
        response = await call_next(request)
        response.headers.update({'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff', 'X-Frame-Options': 'DENY', 'Content-Security-Policy': "default-src 'self'; frame-ancestors 'none'; base-uri 'none'"})
        return response

    def require_session(request):
        token = request.cookies.get('__Host-samee-admin', '')
        session = sessions.get(token)
        if not session or session['expires'] <= time.monotonic():
            sessions.pop(token, None)
            raise HTTPException(401, 'Sesión no válida')
        try:
            current = hashlib.sha256(Path(credential_path).read_bytes()).hexdigest()
        except OSError:
            current = ''
        if not hmac.compare_digest(current, session['credential_version']):
            sessions.pop(token, None)
            raise HTTPException(401, 'Sesión no válida')
        return session

    def require_csrf(request, session):
        supplied = request.headers.get('x-csrf-token', '')
        if not hmac.compare_digest(supplied, session['csrf']):
            raise HTTPException(403, 'Solicitud rechazada')

    def meters():
        try:
            entries = ProjectionProvider(projection).snapshot()
            if registry_path:
                entries = [m for m in entries if authorize(registry_path, m.get('id'), m.get('commercial_identity'))]
            return entries
        except OSError:
            raise HTTPException(503, 'Proyección no disponible') from None

    @app.get('/')
    def index():
        return FileResponse(assets / 'index.html')

    @app.post('/api/login')
    async def login(request: Request):
        peer = request.client.host if request.client else 'unknown'
        current = time.monotonic()
        recent = [t for t in attempts.get(peer, []) if current - t < 300]
        if len(recent) >= 5:
            raise HTTPException(429, 'Demasiados intentos; espere cinco minutos')
        try:
            body = await request.json()
            if not isinstance(body, dict) or set(body) != {'username', 'password'}:
                raise ValueError()
            with Path(credential_path).open('rb') as stream:
                credential_bytes = stream.read(4097)
            if len(credential_bytes) > 4096:
                raise ValueError()
            record = json.loads(credential_bytes)
            valid = verify(record, body['username'], body['password'])
        except (OSError, ValueError, TypeError, KeyError):
            valid = False
        if not valid:
            attempts[peer] = recent + [current]
            raise HTTPException(401, 'Credenciales inválidas')
        attempts.pop(peer, None)
        token, csrf = secrets.token_urlsafe(32), secrets.token_urlsafe(32)
        credential_version = hashlib.sha256(credential_bytes).hexdigest()
        sessions[token] = {'username': record['username'], 'csrf': csrf, 'expires': current + session_seconds, 'credential_version': credential_version}
        response = JSONResponse({'csrf': csrf})
        response.set_cookie('__Host-samee-admin', token, secure=True, httponly=True, samesite='strict', path='/', max_age=session_seconds)
        return response

    @app.post('/api/logout')
    def logout(request: Request):
        session = require_session(request)
        require_csrf(request, session)
        sessions.pop(request.cookies.get('__Host-samee-admin'), None)
        response = JSONResponse({'ok': True})
        response.delete_cookie('__Host-samee-admin', secure=True, httponly=True, samesite='strict', path='/')
        return response

    @app.get('/api/meters')
    def list_meters(request: Request):
        require_session(request)
        metadata = read_metadata(Path(directory) / 'metadata.json')
        return [{'id': m['id'], 'name': metadata.get(m['id'], {}).get('name') or m['name'], 'location': metadata.get(m['id'], {}).get('location', ''), 'reference': metadata.get(m['id'], {}).get('reference', '')} for m in meters()]

    @app.get('/api/meters/{meter_id}')
    def get_meter(meter_id: str, request: Request):
        require_session(request)
        match = next((m for m in meters() if m['id'] == meter_id), None)
        if match is None:
            raise HTTPException(404, 'Medidor no disponible')
        values = read_metadata(Path(directory) / 'metadata.json').get(meter_id, {})
        return {'meter': match, 'commercial': values, 'version': metadata_version(values)}

    @app.put('/api/meters/{meter_id}')
    async def save_meter(meter_id: str, request: Request):
        session = require_session(request)
        require_csrf(request, session)
        try:
            body = await request.json()
            if not isinstance(body, dict) or set(body) != {'fields', 'version', 'reset'} or type(body['reset']) is not bool or not isinstance(body['version'], str):
                raise ValueError()
            entries = meters()
            allowed = {m['id'] for m in entries}
            if meter_id not in allowed:
                raise HTTPException(404, 'Medidor no disponible')
            binding = next(m.get('commercial_identity') for m in entries if m['id'] == meter_id)
            if registry_path:
                check = lambda current_id: authorize(registry_path, current_id, binding)
            elif authorization_check:
                check = authorization_check
            else:
                raise HTTPException(503, 'Autorización vigente no disponible; edición deshabilitada')
            update(None, directory, meter_id, body['fields'], reset=body['reset'], allowed_ids=allowed, expected_version=body['version'], actor=session['username'], authorization_check=check)
        except ConflictError:
            raise HTTPException(409, 'Los datos cambiaron; actualice el formulario') from None
        except FileExistsError:
            raise HTTPException(409, 'Otra operación está en curso') from None
        except (ValueError, TypeError, KeyError):
            raise HTTPException(422, 'Datos comerciales inválidos') from None
        except OSError:
            raise HTTPException(503, 'No se pudo guardar; compruebe el estado antes de reintentar') from None
        return {'saved': True, 'projection': 'Pendiente del siguiente ciclo de proyección'}

    return app


def application():
    """Uvicorn factory: require local credentials and TLS files before startup."""
    cert = Path(os.environ.get('SAMEE_ADMIN_CERT', '/etc/samee-water-admin/tls.crt'))
    key = Path(os.environ.get('SAMEE_ADMIN_KEY', '/etc/samee-water-admin/tls.key'))
    credentials = Path(os.environ.get('SAMEE_ADMIN_AUTH', '/etc/samee-water-admin/auth.json'))
    if not all(p.is_file() for p in (cert, key, credentials)):
        raise RuntimeError('administrative TLS or credentials unavailable')
    return create_admin_app(os.environ.get('SAMEE_ADMIN_PROJECTION', '/var/lib/samee-water-web/meters.json'), os.environ.get('SAMEE_ADMIN_DATA', '/var/lib/samee-water-admin'), credentials, os.environ.get('SAMEE_ADMIN_ORIGIN', 'https://localhost:8443'), int(os.environ.get('SAMEE_ADMIN_SESSION_SECONDS', '1800')), registry_path=os.environ.get('SAMEE_ADMIN_REGISTRY', '/etc/samee-water-admin/identities.json'))
