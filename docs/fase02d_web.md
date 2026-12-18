# Prototipo web y proyección de laboratorio

La proyección es un proceso oneshot separado del receptor: se ejecuta como `pi:samee-web`, lee medidores.yml y hasta 1 MiB de cada captura y rotación, filtra medidores habilitados y publica solo una selección de campos en JSON mediante reemplazo atómico. El directorio de salida propuesto pertenece a `pi:samee-web` con 0750; el archivo se crea 0640. El usuario web `samee-web` puede leerlo, pero no escribir ni eliminarlo. La web no requiere permisos sobre YAML privado ni capturas y su unidad bloquea esas rutas; tampoco recibe las credenciales. El proyector bloquea explícitamente credentials.env, mqtt.yml y tarifas.yml. El temporizador regenera cada 60 s; si la proyección supera 180 s de antigüedad, la API responde 503. La validación efectiva en Raspberry aún es obligatoria.

Las capturas se crean 0600 y se rotan por os.replace; una ACL predeterminada no garantiza lectura y no se altera el receptor. La proyección contiene nombres e identificadores de medidor y es información privada, no pública. No exponer Internet ni LAN sin autenticación y control de acceso. Para el acceso LAN se requerirán autenticación, autorización y controles de red, un bind explícito a la interfaz privada en un drop-in revisado y aprobación del administrador; no se configuran aquí cortafuegos ni red.

La app no reconstruye consumos ni liquida tarifas. La vista histórica es vacía. Sin intervalo confirmado solo se indica recepción registrada, sin inferir retraso. El lector tiene una ventana acotada; no equivale a una base histórica. La configuración actual admite hasta diez medidores. `SAMEE_WEB_REFRESH_SECONDS` admite 10–3600 y por defecto 60; no implica cambio del temporizador de proyección ni frecuencia del medidor. La continuación parcial de 02E y sus limitaciones se documentan en `fase02e_personalizacion_diagnostico.md`.

## PC con configuración sintética

```powershell
$env:PYTHONPATH='src'
$env:SAMEE_METERS='config/medidores.example.yml'
$env:SAMEE_CAPTURES='ruta-sintetica-sin-capturas'
.\.venv\Scripts\python.exe -m uvicorn samee_water.web.app:app --host 127.0.0.1 --port 8000
```

## Despliegue posterior en Raspberry — no ejecutado

No ejecutar hasta autorizar y publicar la candidata y completar la revisión de permisos. Los comandos siguientes requieren privilegios administrativos; detenerse ante cualquier error, cambio local no esperado, puerto ocupado, usuario o archivo existente incompatible. No tocan el receptor ni los servicios de gateway.

```bash
systemctl is-active samee-water.service ttn-gateway.service lorawan-queue.service
cd /home/pi/SAMEE-WATER
git status --short --branch
git pull --ff-only
git rev-parse HEAD
sha256sum dashboard/img/logo_pyp.png
```

Comparar el hash Git con el aprobado y el logo con `15038971c06a40e3a6a5714c3e07beade298c48d777e14c81a154dfe75a839c1`. Detenerse si no coinciden. Crear el entorno aislado y probar en Python 3.11, sin alterar `.venv` del receptor:

```bash
python3 --version
python3 -m venv .venv-web
.venv-web/bin/pip install 'fastapi>=0.115.12,<0.116' 'uvicorn>=0.34.2,<0.35' 'PyYAML>=6.0.2,<7' 'paho-mqtt==2.1.0' 'httpx==0.28.1'
PYTHONPATH=src .venv-web/bin/python -m unittest discover -s tests
```

Detenerse si las pruebas fallan. Preparar identidad y directorio sin sobrescribir uno existente:

```bash
getent group samee-web || sudo groupadd --system samee-web
id samee-web || sudo useradd --system --gid samee-web --no-create-home --shell /usr/sbin/nologin samee-web
if sudo test -e /var/lib/samee-water-web; then echo 'Directorio existente: revisar y detener'; false; else sudo install -d -o pi -g samee-web -m 0750 /var/lib/samee-water-web; fi
sudo -u pi test -r /etc/samee-water/medidores.yml
sudo -u pi test -x /var/lib/samee-water/captures
sudo -u samee-web test ! -w /var/lib/samee-water-web
sudo -u samee-web test ! -r /etc/samee-water/credentials.env
sudo -u samee-web test ! -r /etc/samee-water/mqtt.yml
sudo -u samee-web test ! -r /etc/samee-water/tarifas.yml
sudo -u samee-web test ! -r /etc/samee-water/medidores.yml
```

Inspeccionar el propietario y modo del directorio padre y de cada captura/rotación con `sudo stat`; el usuario pi debe poder leerlas. Verificar que samee-web no pueda leerlas, escribirlas ni borrar archivos en el directorio. Si alguna comprobación falla, detenerse y revisar ACL y permisos efectivos; no aplicar chmod amplio. Confirmar que el código y venv sean transitables por samee-web y que el puerto esté libre:

```bash
sudo -u samee-web test -x /home/pi/SAMEE-WATER/.venv-web/bin/uvicorn
ss -ltn '( sport = :8000 )'
sudo systemd-analyze verify /home/pi/SAMEE-WATER/systemd/samee-water-projection.service /home/pi/SAMEE-WATER/systemd/samee-water-projection.timer /home/pi/SAMEE-WATER/systemd/samee-water-web.service
```

Si `ss` muestra un oyente o `verify` falla, detenerse. Instalar solo si no existen los destinos:

```bash
for unit in samee-water-projection.service samee-water-projection.timer samee-water-web.service; do
  if sudo test -e /etc/systemd/system/$unit; then echo "Existe $unit: detener"; exit 1; fi
done
for unit in samee-water-projection.service samee-water-projection.timer samee-water-web.service; do
  sudo cp -n "/home/pi/SAMEE-WATER/systemd/$unit" "/etc/systemd/system/$unit" || exit 1
done
sudo systemctl daemon-reload
sudo systemctl start samee-water-projection.service
sudo systemctl status samee-water-projection.service --no-pager
sudo -u samee-web test -r /var/lib/samee-water-web/meters.json
sudo -u samee-web test ! -w /var/lib/samee-water-web/meters.json
sudo systemctl enable --now samee-water-projection.timer
sudo systemctl enable --now samee-water-web.service
curl --fail http://127.0.0.1:8000/health
sudo journalctl -u samee-water-projection.service -u samee-water-web.service -n 100 --no-pager
systemctl is-active samee-water.service ttn-gateway.service lorawan-queue.service
hostname -I
web_pid=$(systemctl show --value -p MainPID samee-water-web.service); ps -p "$web_pid" -o pid,%cpu,%mem,rss,etime
free -h
```

Verificar después de nuevas capturas y rotación que la proyección se actualiza y que samee-web no puede leer, escribir o eliminar fuentes; el éxito inicial no demuestra ese caso. Para acceder desde Windows: `ssh -N -L 8000:127.0.0.1:8000 pi@IP-RASPBERRY`, luego abrir `http://127.0.0.1:8000`.

Reversión limitada: `sudo systemctl disable --now samee-water-web.service samee-water-projection.timer`; comprobar los tres servicios originales, conservar datos y unidades para auditoría. No ejecutar esto sobre samee-water.service.
