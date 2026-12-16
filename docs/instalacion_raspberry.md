# Preparación revisable de laboratorio en Raspberry Pi

**No ejecutado por Codex.** Estos comandos son para el operador después de autorizar y publicar la rama candidata. No instalan ni inician automáticamente el servicio. No tocar `/opt/ttn-gateway`, servicios RAK, GPIO, SPI, red ni TTN; no enviar downlinks. Confirmar que `pi` existe y que `/home/pi` es su hogar; adaptar rutas y el archivo unitario si no es así.

## Inspección previa, sin cambios

```bash
systemctl is-active ttn-gateway.service lorawan-queue.service
systemctl is-enabled ttn-gateway.service lorawan-queue.service
ss -lun | grep ":1700"
cat /etc/os-release
uname -a
id pi
python3 --version
python3 -c 'import sys; print(sys.version); print("compatible >=3.10:", sys.version_info >= (3,10))'
df -h /home /var
free -h
date -Is
timedatectl status
getent ahosts nam1.cloud.thethings.network
timeout 10 bash -c 'echo > /dev/tcp/nam1.cloud.thethings.network/8883' && echo 'TCP OK'
timeout 15 openssl s_client -connect nam1.cloud.thethings.network:8883 -servername nam1.cloud.thethings.network -verify_hostname nam1.cloud.thethings.network -verify_return_error </dev/null
```

Verificar hora y certificado antes de continuar; los diagnósticos no garantizan autenticación MQTT. Raspberry Pi OS recomienda `venv` desde Bookworm; el administrador informa Python 3.11.2 en Debian 12; Codex no ha verificado esa instalación. El proyecto exige Python >=3.10. Si `venv` o las CA faltan, consultar al administrador antes de instalar paquetes del sistema. [Documentación oficial Raspberry Pi OS](https://www.raspberrypi.com/documentation/computers/os.html). Paho 2.1.0 se probó aquí en Windows 3.10/3.12; no se ha probado 3.11 o ARM.

## Código y entorno (después de publicar)

Para una instalación inicial sin directorio existente, como usuario `pi`:

```bash
cd /home/pi &&
git ls-remote --exit-code --heads https://github.com/pyptec/SAMEE-WATER.git refs/heads/feature/fase02-mqtt-ttn &&
test ! -e SAMEE-WATER &&
git clone --single-branch --branch feature/fase02-mqtt-ttn https://github.com/pyptec/SAMEE-WATER.git SAMEE-WATER &&
cd /home/pi/SAMEE-WATER &&
git status --short --branch &&
git rev-parse HEAD &&
test "$(git rev-parse HEAD)" = "$(git ls-remote --heads origin refs/heads/feature/fase02-mqtt-ttn | cut -f1)" &&
python3 -m venv .venv &&
.venv/bin/python -m pip install -e . &&
PYTHONPATH=src .venv/bin/python -m unittest discover -s tests -v
```

Si algún comando falla, detenerse: los pasos siguientes encadenados no se ejecutarán. Comparar también el hash mostrado con el comunicado tras la publicación. Si el directorio ya existe, no clonar encima ni descartar cambios: inspeccionar rama y estado; para actualizaciones de código usar `git pull --ff-only` en la rama autorizada. Registrar hash y resultados reales. No asumir que la rama candidata ya está publicada. Las pruebas no sustituyen una conexión real.

## Preparar configuración y credencial privada

**Revisar antes de ejecutar.** No sobrescribir archivos existentes. El servicio de ejemplo usa usuario/grupo `pi`; comprobar sus permisos y los grupos locales. El usuario `pi` podría tener sudo, por lo que es una cuenta sin UID root pero no necesariamente de privilegio mínimo; para producción usar cuenta dedicada y adaptar rutas y permisos. Los administradores/root pueden leer todos estos archivos.

```bash
cd /home/pi/SAMEE-WATER
sudo test -d /etc/samee-water || sudo install -d -o root -g pi -m 0750 /etc/samee-water
sudo test -d /var/lib/samee-water || sudo install -d -o pi -g pi -m 0700 /var/lib/samee-water
sudo test -d /var/lib/samee-water/captures || sudo install -d -o pi -g pi -m 0700 /var/lib/samee-water/captures
if sudo test -e /etc/samee-water/mqtt.yml || sudo test -e /etc/samee-water/medidores.yml; then
  echo "Ya existen archivos privados: revisar manualmente, sin reemplazarlos ni cambiar permisos"
else
  sudo sh -c 'umask 077; exec "$@"' -- /home/pi/SAMEE-WATER/.venv/bin/python /home/pi/SAMEE-WATER/scripts/prepare_raspberry_config.py --destination /etc/samee-water &&
  sudo chown root:pi /etc/samee-water/mqtt.yml /etc/samee-water/medidores.yml &&
  sudo chmod 0640 /etc/samee-water/mqtt.yml /etc/samee-water/medidores.yml
fi
sudo ls -ld /etc/samee-water /var/lib/samee-water /var/lib/samee-water/captures
sudo ls -l /etc/samee-water/mqtt.yml /etc/samee-water/medidores.yml
```

El script crea los YAML si ambos faltan; si ambos existen termina sin cambios y si hay una configuración parcial se detiene. No crea credenciales. Verificar los permisos efectivos con `sudo -u pi test -r /etc/samee-water/mqtt.yml && sudo -u pi test -w /var/lib/samee-water/captures`. El primer medidor está habilitado, nueve posiciones son sintéticas y deshabilitadas. Ajustes privados futuros se hacen fuera del repositorio. El `capture_path` es `/var/lib/samee-water/captures/uplinks.jsonl`. No crear tarifas reales ahora; su ruta futura es `/etc/samee-water/tarifas.yml`, exclusiva de PYP según política.

Para la prueba manual como `pi`, leer la clave sin eco y mantenerla solamente en el entorno del proceso y sesión:

```bash
cd /home/pi/SAMEE-WATER
read -r -s -p 'API Key TTN: ' TTN_API_KEY; echo
export TTN_API_KEY
PYTHONPATH=src .venv/bin/python -m samee_water.ingestion --mqtt /etc/samee-water/mqtt.yml --meters /etc/samee-water/medidores.yml --preflight --duration-seconds 3600 --status-interval-seconds 60
unset TTN_API_KEY
```

Omitir `--duration-seconds 3600` para ejecución continua y detener con Ctrl+C. `--preflight` diferencia DNS, TCP y TLS sin enviar credenciales; CONNACK y SUBACK son fases MQTT posteriores. Una suscripción exitosa sin uplinks no demuestra recepción. Consultar capturas solo con acceso autorizado: `ls -l /var/lib/samee-water/captures/` y `tail -n 1 /var/lib/samee-water/captures/uplinks.jsonl`; contienen datos privados. No copiar capturas ni claves a Git o bitácoras públicas.

## Servicio systemd, solo después de prueba manual y autorización

Crear `/etc/samee-water/credentials.env` solo si no existe. La API key TTN se obtiene del administrador, no se imprime ni se guarda en historial. Comprobar que no contiene saltos de línea y que es compatible con la sintaxis de `EnvironmentFile`; no publicar el archivo.

```bash
test ! -e /etc/samee-water/credentials.env || { echo 'Ya existe: revisar manualmente; no sobrescribir'; exit 1; }
read -r -s -p 'API Key TTN: ' TTN_API_KEY; echo
case "$TTN_API_KEY" in ''|*[!A-Za-z0-9._-]*) unset TTN_API_KEY; echo 'Formato no admitido'; exit 1;; esac
printf 'TTN_API_KEY=%s\n' "$TTN_API_KEY" | sudo sh -c 'umask 077; set -C; cat > /etc/samee-water/credentials.env'
unset TTN_API_KEY
sudo chown root:root /etc/samee-water/credentials.env
sudo chmod 0600 /etc/samee-water/credentials.env
sudo ls -l /etc/samee-water/credentials.env
sudo systemd-analyze verify /home/pi/SAMEE-WATER/systemd/samee-water.service
sudo install -o root -g root -m 0644 /home/pi/SAMEE-WATER/systemd/samee-water.service /etc/systemd/system/samee-water.service
sudo systemctl daemon-reload
sudo systemctl enable --now samee-water.service
sudo systemctl status samee-water.service
sudo journalctl -u samee-water.service -f
```

Detener solo este servicio con `sudo systemctl stop samee-water.service`; no detener servicios RAK. `EnvironmentFile` es leído por systemd como root antes de ejecutar bajo `pi`; la credencial pasa al entorno del proceso y puede ser accesible a root y procesos autorizados del mismo usuario. Para producción evaluar cuenta dedicada y `LoadCredential=` con código compatible. `ProtectSystem=strict` permite escribir únicamente en `/var/lib/samee-water`, `UMask=0077`, `NoNewPrivileges` y `PrivateTmp`; no son un reemplazo de revisión en el dispositivo. El servicio debe comprobarse en la versión real de systemd. No habilitar ni iniciar hasta completar la prueba manual y obtener autorización.

## Evidencias suministradas por el administrador

Se informa Debian 12, Python 3.11.2, NTP activo y DNS/TCP 8883/TLS 1.3 con certificado y hostname válidos. Esto no demuestra CONNACK, SUBACK ni uplinks en SAMEE-WATER. Se informa que `ttn-gateway.service` y `lorawan-queue.service` están activos y que la cola usa UDP local 127.0.0.1:1700; no detenerlos ni acceder a su base de datos. La observación de paquetes enviados aproximadamente cada 20 minutos no identifica el dispositivo ni el intervalo de deltas. Los desfases rxpk.time reportados de 340, 1541, 2741 y 3941 s sugieren una anomalía aún sin causa confirmada; no corregir el proxy ni usar tiempo de gateway como frontera definitiva.

## Capacidad y observación durante la prueba

La configuración nueva permite cuatro archivos de hasta 8 MiB (actual + tres rotados): máximo nominal 32 MiB. Estimación, no medición: diez medidores con un mensaje cada 20 minutos durante 48 horas producirían 1440 mensajes; a 4 KiB por registro serían aproximadamente 5.63 MiB. Esta hipótesis no está verificada para todos los medidores; payloads mayores, otros eventos y la rotación pueden reducir la ventana. Medir tamaños reales y espacio con `du -sh /var/lib/samee-water/captures` y `df -h /var`. No se garantiza ausencia de pérdidas QoS 0.

En otra consola durante la ventana manual de 60 minutos: `free -h`, `top -b -n 1 | head -n 20`, `vcgencmd measure_temp` si existe, `ls -l /var/lib/samee-water/captures/` y `systemctl is-active ttn-gateway.service lorawan-queue.service`. Verificar al menos dos uplinks reales del DevEUI configurado, tiempos originales, capturas y permisos; no usar fixture como evidencia. La prueba posterior de reconexión automática está detallada abajo y afecta únicamente su propio socket MQTT. La estabilidad de 24–48 h y systemd quedan para aprobación posterior.

## Prueba posterior de reconexión del receptor solamente

Ejecutar únicamente tras la prueba manual y su autorización, sin otro proceso SAMEE-WATER usando el mismo Client ID. Esta prueba cierra exclusivamente el socket del cliente creado por el propio script; no cambia la red ni detiene servicios protegidos. Puede perderse algún mensaje QoS 0. Si no se obtiene SUBACK inicial o el socket no existe, no se afirma reconexión. La API key se ingresa sin eco en la misma consola.

```bash
cd /home/pi/SAMEE-WATER
read -r -s -p 'API Key TTN: ' TTN_API_KEY; echo
export TTN_API_KEY
PYTHONPATH=src .venv/bin/python - <<'PYCODE'
import socket, time
from samee_water.config.meters import load_meters
from samee_water.ingestion.mqtt_config import load_config
from samee_water.ingestion.mqtt_service import Receiver
from samee_water.ingestion.capture import JsonlSink
c = load_config('/etc/samee-water/mqtt.yml')
r = Receiver(c, load_meters('/etc/samee-water/medidores.yml'), JsonlSink(c.capture_path, c.capture_max_bytes, c.capture_backups))
r.start()
try:
    deadline = time.monotonic() + 60
    while time.monotonic() < deadline and r.snapshot()['state'] != 'connected':
        time.sleep(1)
    if r.snapshot()['state'] != 'connected':
        raise RuntimeError('SUBACK inicial pendiente o fallido')
    sock = r.client.socket()
    if sock is None:
        raise RuntimeError('Socket MQTT no disponible')
    sock.shutdown(socket.SHUT_RDWR)
    deadline = time.monotonic() + 120
    while time.monotonic() < deadline:
        status = r.snapshot()
        if status['reconnections'] >= 1 and status['state'] == 'connected':
            print('Reconexión y SUBACK posteriores observados; intervalos:', status['disconnect_intervals'])
            break
        time.sleep(1)
    else:
        print('Reconexión o SUBACK posterior pendientes; estado:', r.snapshot()['state'])
finally:
    r.stop()
PYCODE
unset TTN_API_KEY
```

Es una prueba propuesta y no ejecutada. Una reanudación manual de un proceso nuevo no demuestra la reconexión automática del proceso anterior.

## Reversión controlada

Si se instaló después de autorización, `sudo systemctl stop samee-water.service` y, si corresponde, `sudo systemctl disable samee-water.service`. Confirmar `systemctl is-active ttn-gateway.service lorawan-queue.service` y consultar `sudo journalctl -u samee-water.service -n 100`. Conservar código, YAML, credenciales y capturas para revisión; no borrar bases ni cambiar RAK o lorawan_queue. Cualquier eliminación posterior requiere un procedimiento revisado.
