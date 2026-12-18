# 02E: actualización propuesta en la Raspberry de laboratorio

Procedimiento preparado en PC, **no ejecutado ni validado en Linux o Raspberry**. La publicación no autoriza su ejecución ni aprueba 02E.2 o producción. Ejecuta el administrador solo después de una autorización separada, revisando cada salida. No ejecutar bloques que fallen ni sustituir servicios o ACL a ciegas. Las rutas y el acceso `http://10.195.6.105:8000/` son específicos del laboratorio informado; `http://192.168.5.169:8000/` es una dirección futura y no se configura aquí. La recepción puede continuar, pero debe comprobarse: ningún paso detiene o reinicia `ttn-gateway.service`, `lorawan-queue.service` ni `samee-water.service`.

## Inspección y respaldo previo

Como `pi`, en una sesión Bash; registrar el hash instalado y detenerse si hay cambios locales, servicios protegidos inactivos o configuración distinta de la esperada. El repositorio es compartido por el receptor: no editar decoder ni configuración MQTT y no modificar la rama del receptor.

```bash
set -eu
cd /home/pi/SAMEE-WATER
git status --short --branch
test -z "$(git status --porcelain)"
test "$(git branch --show-current)" = feature/fase02-mqtt-ttn
git rev-parse HEAD | tee /tmp/samee-02e-hash-anterior.txt
git remote -v
git ls-remote --heads origin refs/heads/feature/fase02-mqtt-ttn
systemctl is-active ttn-gateway.service lorawan-queue.service samee-water.service
systemctl status samee-water-web.service samee-water-projection.timer --no-pager
systemctl cat samee-water-web.service samee-water-projection.service samee-water-projection.timer
sudo systemctl cat samee-water-admin.service || true
id pi; id samee-web; getent group samee-registry || true; id samee-admin || true
sudo stat -c '%a %U:%G %n' /etc/samee-water /var/lib/samee-water/captures /var/lib/samee-water-web
ss -ltn | grep ':8000' || true
curl --fail --silent --show-error http://10.195.6.105:8000/health
```

Comprobar que la unidad o un drop-in ya existente mantenga el bind de laboratorio; la unidad versionada escucha en loopback y **no debe sustituirse sin revisar el drop-in LAN**. En un directorio privado nuevo, respaldar código web, venv, unidades y metadatos, sin imprimir secretos; el tar puede contener información sensible y no pertenece a Git. Comprobar espacio y ACL de origen y del respaldo.

```bash
backup="/var/backups/samee-02e-$(date -u +%Y%m%dT%H%M%SZ)"
sudo install -d -o root -g root -m 0700 "$backup"
sudo cp /tmp/samee-02e-hash-anterior.txt "$backup/hash-anterior.txt"
sudo tar --acls --xattrs -cpf "$backup/web-anterior.tar" -C /home/pi/SAMEE-WATER dashboard src/samee_water/web .venv-web
sudo tar --acls --xattrs --ignore-failed-read -cpf "$backup/configuracion-privada.tar" -C / etc/samee-water etc/samee-water-admin var/lib/samee-water-admin etc/systemd/system/samee-water-web.service etc/systemd/system/samee-water-web.service.d etc/systemd/system/samee-water-projection.service etc/systemd/system/samee-water-projection.service.d etc/systemd/system/samee-water-projection.timer etc/systemd/system/samee-water-projection.timer.d etc/systemd/system/samee-water-admin.service etc/systemd/system/samee-water-admin.service.d
sudo chmod 0600 "$backup"/*.tar
sudo tar -tf "$backup/web-anterior.tar" >/dev/null
sudo tar -tf "$backup/configuracion-privada.tar" >/dev/null
printf 'Respaldo privado: %s\n' "$backup"
```

Si `tar` informa rutas ausentes, revisar la lista y repetir el respaldo manualmente con solo rutas existentes; no tratar `--ignore-failed-read` como garantía de respaldo completo. Anotar también qué unidades no existían. No incluir capturas en Git ni sustituir YAML, credenciales, certificados, tarifas o metadatos.

## Actualización Git y pruebas

Comparar manualmente el hash remoto con el comunicado en el cierre de publicación; no continuar si difiere. En particular, no confiar en el nombre de rama como identificación inmutable. Los comandos siguientes actualizan archivos compartidos; el receptor activo mantiene su proceso, pero no se garantiza continuidad sin observación real.

```bash
cd /home/pi/SAMEE-WATER
test -z "$(git status --porcelain)"
git fetch origin feature/fase02-mqtt-ttn
git merge --ff-only FETCH_HEAD
git rev-parse HEAD
python3.11 --version
.venv-web/bin/python --version
.venv-web/bin/python -m pip install -e '.[web]'
PYTHONPATH=src .venv-web/bin/python -m unittest discover -s tests
sha256sum dashboard/img/logo_pyp.png
sudo systemd-analyze verify systemd/samee-water-projection.service systemd/samee-water-projection.timer systemd/samee-water-web.service systemd/samee-water-admin.service
```

Detenerse si Python no es 3.11, las dependencias no pueden instalarse, el hash difiere, alguna prueba falla o el logo no coincide con `15038971c06a40e3a6a5714c3e07beade298c48d777e14c81a154dfe75a839c1`. Los paquetes requieren una fuente aprobada; no se presupone Internet. Antes de aplicar la proyección, confirmar `samee-registry`, cuentas, permisos, configuración privada y el efecto de todos los drop-ins. La matriz y las pruebas negativas necesarias están en `fase02e2_administracion.md`; su configuración POSIX sigue sin validarse. No activar la administración hasta resolver esos controles, certificado confiable y prueba visual; usar `admin_credentials` sin argumentos sensibles solo tras preparar permisos.

La sustitución de unidades depende del inventario real; **no hay un comando seguro de aplicación universal todavía**. Tras revisar diferencias, respaldos y autorización, instalar las unidades web y proyección aprobadas conservando drop-ins, verificar las rutas instaladas y ejecutar solo:

```bash
sudo systemctl daemon-reload
sudo systemd-analyze verify /etc/systemd/system/samee-water-projection.service /etc/systemd/system/samee-water-web.service
sudo systemctl start samee-water-projection.service
sudo systemctl restart samee-water-web.service
systemctl is-active ttn-gateway.service lorawan-queue.service samee-water.service
systemctl status samee-water-projection.service samee-water-web.service --no-pager
curl --fail --silent --show-error http://10.195.6.105:8000/health
curl --fail --silent --show-error http://10.195.6.105:8000/api/v0/medidores
sudo journalctl -u samee-water.service --since '10 minutes ago' --no-pager
```

Inspeccionar el journal y la API solo en consola autorizada y sin publicar lecturas ni identificadores. Confirmar la aparición de un uplink real nuevo y su fecha; servicio activo o consulta HTTP no prueban recepción. Si posteriormente se autoriza administración, verificar HTTPS con CA confiable y SAN correspondiente, `curl --cacert /ruta/ca-autorizada.crt https://NOMBRE_AUTORIZADO:8443/`, login y CSRF; no usar `-k`. Las pruebas de permisos deben demostrar que web pública no accede a fuentes privadas y que proyector no lee contraseñas ni claves TLS.

## Reversión propuesta

Detener solo web y temporizador de proyección; restaurar desde el respaldo exacto seleccionado, conservando el estado privado actual y comparando la configuración antes de sustituir unidades. No restaurar todo `configuracion-privada.tar` sobre datos comerciales nuevos: primero revisar y preservar sus cambios. El siguiente bloque restaura código web y entorno en la misma ruta y requiere que `backup` sea la ruta absoluta correcta del respaldo anterior:

```bash
test -f "$backup/web-anterior.tar"
sudo systemctl stop samee-water-web.service samee-water-projection.timer
sudo tar --acls --xattrs -xpf "$backup/web-anterior.tar" -C /home/pi/SAMEE-WATER
sudo systemctl daemon-reload
sudo systemctl start samee-water-projection.timer
sudo systemctl start samee-water-projection.service
sudo systemctl start samee-water-web.service
systemctl is-active ttn-gateway.service lorawan-queue.service samee-water.service
curl --fail --silent --show-error http://10.195.6.105:8000/health
git -C /home/pi/SAMEE-WATER status --short --branch
```

Si se cambiaron unidades, restaurar únicamente las unidades y drop-ins identificados en el inventario desde el respaldo privado antes de `daemon-reload`, respetando cuáles no existían. Si se activó el servicio administrativo nuevo, detenerlo antes de restaurar y conservar auditoría y metadatos. Restaurar el código anterior sobre la rama actual deja diferencias locales deliberadas y puede dejar archivos nuevos inactivos: no hacer `git reset --hard`, limpiar ni borrar datos; resolver posteriormente mediante procedimiento revisado. La reversión no se ha ensayado y exige validar que el antiguo entorno, proyección y bind funcionen juntos.
