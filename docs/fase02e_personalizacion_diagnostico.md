# Fase 02E: estado de desarrollo

La candidata está incompleta y no está aprobada para despliegue. La edición web permanece deshabilitada: el sitio de consulta no autentica administradores y HTTP no protege contraseñas. No se implementó HTTPS administrativo.

Existe una candidata administrativa HTTPS independiente con registro comercial administrado por PYP; sin registro válido la escritura se rechaza. Estado, prueba TLS y límites: `fase02e2_administracion.md`.

La verificación final 02E.2 en Windows no logró completar la navegación visual con certificado confiable: Chrome mostró una advertencia de privacidad. Las 75 pruebas automatizadas pasaron en ambas versiones Python; los permisos POSIX y las pruebas visuales administrativas siguen pendientes.

La preparación multiproveedor es independiente del receptor MQTT y se documenta en `arquitectura_multiproveedor_lorawan.md`.

El diagnóstico 02E.3, su política configurable y sus límites se documentan en `fase02e3_diagnostico.md`.

## Administración local propuesta

Los metadatos son independientes de las identidades técnicas y de las tarifas. La herramienta local `python -m samee_water.web.admin` conserva los metadatos y su auditoría en un único `metadata.json`, que sustituye mediante archivo temporal, fsync y reemplazo atómico. Cada operación confirmada incluye UUID, fecha UTC, identificador, UID efectivo, `SUDO_UID` cuando está disponible, valores anteriores, nuevos y resultado. El archivo contiene datos comerciales e historial: protegerlo y respaldarlo como información privada. El documento anterior de solo metadatos se lee y migra al primer cambio. El archivo `audit.jsonl` de una versión anterior se conserva separado: sus entradas no se importan automáticamente y carecen de los valores históricos.

Solo acepta medidores habilitados y cuatro campos comerciales de longitud limitada. La exclusión por archivo de bloqueo impide escritores simultáneos; los rechazados deben reintentarse. Si una escritura falla antes del reemplazo, el documento anterior se conserva; si falla después, consultar el documento para determinar si la operación quedó confirmada. La durabilidad ante pérdida de alimentación y los permisos POSIX requieren prueba en Linux. El documento completo tiene límite de 4 MiB; al llenarse se rechazan cambios, sin truncar auditoría. No hay autenticación propia: la autorización depende de la cuenta y de los permisos del sistema.

Preparación propuesta, únicamente después de publicar y aprobar la candidata; requiere validar previamente permisos POSIX y que no exista el directorio:

```bash
sudo install -d -o root -g pi -m 2750 /var/lib/samee-water-admin
sudo -u samee-web test ! -r /var/lib/samee-water-admin/metadata.json
sudo -u samee-web test ! -w /var/lib/samee-water-admin
sudo -u pi test ! -w /var/lib/samee-water-admin
cd /home/pi/SAMEE-WATER
sudo env PYTHONPATH=/home/pi/SAMEE-WATER/src /home/pi/SAMEE-WATER/.venv-web/bin/python -m samee_water.web.admin ID_MEDIDOR --name 'Apartamento 101' --location 'Primer piso' --description 'Medidor independiente' --reference 'AP-101'
```

El grupo heredado `pi` permite al proyector leer el archivo 0640; únicamente root escribe. Verificar el propietario y grupo efectivos antes de operar. El nombre se proyecta en la siguiente ejecución del temporizador; no se altera la configuración del receptor. No incluir información sensible en los argumentos de procesos ni en los campos comerciales. La proyección sigue conteniendo datos comerciales y requiere una LAN controlada.

Para cada uno de los hasta diez identificadores habilitados reales, sustituir `ID_MEDIDOR` por su ID interno, sin asumir numeración. Con el mismo prefijo `sudo env PYTHONPATH=/home/pi/SAMEE-WATER/src /home/pi/SAMEE-WATER/.venv-web/bin/python -m samee_water.web.admin`:

```bash
sudo env PYTHONPATH=/home/pi/SAMEE-WATER/src /home/pi/SAMEE-WATER/.venv-web/bin/python -m samee_water.web.admin ID_MEDIDOR --show
sudo env PYTHONPATH=/home/pi/SAMEE-WATER/src /home/pi/SAMEE-WATER/.venv-web/bin/python -m samee_water.web.admin ID_MEDIDOR --audit
sudo env PYTHONPATH=/home/pi/SAMEE-WATER/src /home/pi/SAMEE-WATER/.venv-web/bin/python -m samee_water.web.admin ID_MEDIDOR --reset
sudo env PYTHONPATH=/home/pi/SAMEE-WATER/src /home/pi/SAMEE-WATER/.venv-web/bin/python -m samee_water.web.admin ID_MEDIDOR --recover
```

`--reset` elimina la personalización y recupera el nombre configurado. `--recover` valida el documento confirmado y retira temporales no confirmados bajo bloqueo. Una caída puede dejar `.metadata.lock`; antes de retirarlo manualmente, el administrador debe comprobar que no existe ninguna operación activa y conservar evidencia. Después ejecutar `--recover` y consultar `--show` y `--audit`. Un error posterior al reemplazo puede significar que la operación sí quedó confirmada: consultar antes de reintentar.

El Device ID TTN mostrado en Configuración procede exclusivamente de una captura normalizada de lectura cuyo DevEUI e ID interno coinciden con la configuración; se selecciona el último valor válido disponible en la ventana acotada. Sin captura válida se muestra «No disponible». El nombre original de configuración se presenta como campo separado y no demuestra por sí mismo el Device ID.

### Validación Linux pendiente

Ejecutar solo después de aprobación y publicación, desde la copia revisada de laboratorio, con datos sintéticos de las pruebas. Ningún comando siguiente detiene el receptor:

```bash
cd /home/pi/SAMEE-WATER
PYTHONPATH=src .venv-web/bin/python -m unittest discover -s tests -p test_phase02e.py -v
sudo stat -c '%U:%G %a %n' /var/lib/samee-water-admin /var/lib/samee-water-admin/metadata.json
sudo -u pi test -r /var/lib/samee-water-admin/metadata.json && echo 'proyector: lectura permitida'
sudo -u pi test ! -w /var/lib/samee-water-admin && echo 'proyector: escritura denegada'
sudo -u samee-web test ! -r /var/lib/samee-water-admin/metadata.json && echo 'web: lectura directa denegada'
sudo -u samee-web test ! -w /var/lib/samee-water-admin && echo 'web: escritura denegada'
sudo -u samee-web test -r /var/lib/samee-water-web/meters.json && echo 'web: proyección legible'
sudo -u samee-web test ! -w /var/lib/samee-water-web/meters.json && echo 'web: proyección no escribible'
```

Detenerse ante un fallo. Para examinar durabilidad tras interrupción, usar exclusivamente un directorio y configuración sintéticos independientes, inyectar fallos antes y después de `os.replace` y comprobar que cada documento visible incluye el registro correspondiente; las pruebas automatizadas cubren esas excepciones, no una pérdida física de alimentación. Una prueba de corte de energía requiere un entorno desechable y autorización específica: no hacerla sobre la Raspberry operativa. Si el disco está lleno, la escritura temporal o el límite de 4 MiB pueden impedir cambios; verificar espacio con `df -h /var/lib/samee-water-admin`, respaldar de forma protegida y no borrar la auditoría automáticamente. Si el error ocurre después del reemplazo, inspeccionar `--show` y `--audit` antes de reintentar.

## Diagnóstico y límites

El proyector lee una ventana acotada de capturas y publica una lista permitida de campos. Un intervalo es observado, no configurado ni validado. La batería repetida conserva la primera fecha disponible en la ventana, que no necesariamente es la fecha real original del reporte. Si rota la captura anterior, no puede determinarse el origen histórico. Las alarmas se presentan como provisionales. Los filtros actuales usan UTC-05:00, válido para las fechas actuales de Colombia, pero aún falta verificar el comportamiento histórico y con navegadores de distintas zonas horarias. No hay predicción de próxima recepción ni estados configurables. La calidad temporal aún necesita validación y presentación completa.

## Sistema y recuperación

La unidad del proyector incorpora `SupplementaryGroups=pi` según la evidencia de laboratorio informada. La ACL `sudo setfacl -m u:samee-web:--x /home/pi` permite atravesar el directorio si se conoce la ruta, no listarlo; revisar `getfacl /home/pi`, permisos de todos los componentes y acceso efectivo. No usar chmod global 755 o 777. La unidad web conserva localhost. La instalación de laboratorio informó un drop-in LAN para `10.195.6.105`; esta dirección no es universal. Un bind específico puede fallar al arrancar si la dirección aún no existe; comprobar el journal y disponibilidad de red antes de reiniciar el servicio. No modificar las interfaces ni abrir Internet.

La actualización y reversión existentes en `fase02d_web.md` deben adaptarse a la instalación real y revisarse antes de ejecutarse. No se ha probado este procedimiento en Raspberry. Conservar capturas, credenciales, configuración y el directorio administrativo al revertir. No detener el receptor ni servicios RAK.
