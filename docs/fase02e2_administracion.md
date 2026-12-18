# 02E.2 — candidata administrativa en desarrollo

La preparación multiproveedor no cambia esta candidata ni modifica el receptor; véase `arquitectura_multiproveedor_lorawan.md`.

**No aprobada ni autorizada para instalación.** Existe un registro comercial independiente, administrado por PYP, que vincula ID interno y DevEUI y controla altas y retiros. La aplicación rechaza escrituras cuando el registro falta, es inválido, la identidad fue retirada o la proyección contiene un vínculo anterior. La habilitación técnica y la autorización comercial son decisiones independientes: una edición comercial nunca habilita un dispositivo. No se garantiza sincronización instantánea con ediciones externas de la configuración técnica. Faltan pruebas visuales completas y comprobación de permisos Linux.

La aplicación administrativa separada usa HTTPS directo previsto en Uvicorn, un usuario dedicado, contraseñas derivadas mediante scrypt con salt aleatorio y sin credenciales predeterminadas, sesiones en memoria con cookie Secure/HttpOnly/SameSite Strict, comprobación de origen, CSRF y versión del formulario bajo el bloqueo de escritura. Las sesiones y el limitador de intentos son locales a un solo proceso y se pierden al reiniciarlo; no son un control distribuido ni protegen contra intentos distribuidos. No ejecutar más de un worker. La herramienta local conserva su interfaz. La fuente de medidores habilitados es la proyección con su límite de antigüedad; sus riesgos se indican arriba.

Una prueba automatizada arrancó Uvicorn en loopback con certificado temporal y verificó confianza, SAN, rechazo de certificado no confiable y nombre incorrecto, inicio de sesión, edición y persistencia de cuatro campos, auditoría, nueva proyección, consulta pública, restauración y cierre de sesión. Los datos y el certificado eran sintéticos. Las cookies se asignan por dominio y ruta, no por puerto: cualquier aplicación HTTPS del mismo host puede recibirlas según sus atributos; aislar el host administrativo y servicios HTTPS confiables, además de las defensas CSRF, Origin y Host. Los puertos 8000 y 8443 por sí solos no son un límite de aislamiento de cookies. La topología AP y celular prevista se documenta en `arquitectura_conectividad.md`.

En la verificación visual de 02E.2, Chrome headless abrió el detalle público y encontró el enlace HTTPS, pero mostró una página de privacidad al acceder a la administración con el certificado temporal, incluso con el intento de excepción SPKI. Esa excepción no valida la cadena ni equivale a instalar una CA confiable. El flujo visual y las resoluciones administrativas no se consideran probados; no se guardaron capturas de una sesión no confiable. La prueba TLS independiente sí valida explícitamente el certificado. En este PC, WSL devolvió acceso denegado al enumerar distribuciones y Docker no pudo conectar con un daemon; no se ejecutaron permisos POSIX ni `systemd-analyze`.

## Registro comercial PYP

`identity_registry` mantiene `/etc/samee-water-admin/identities.json`, con huella ID–DevEUI, vínculo opaco aleatorio, estado activo e historial. Solo PYP puede escribirlo. El proyector compara la huella con la configuración técnica y publica el vínculo opaco solo si coincide; no publica el DevEUI ni la huella. La app comprueba el vínculo en el registro al listar y nuevamente bajo `.metadata.lock` antes de escribir. La herramienta PYP usa el mismo bloqueo al modificar el registro. Una proyección antigua no permite editar una identidad retirada o sustituida. Editores externos que ignoren el bloqueo quedan fuera de esta garantía.

Para registrar un medidor habilitado existente, el administrador local autorizado ejecutará, tras validar rutas y permisos:

```bash
sudo env PYTHONPATH=/home/pi/SAMEE-WATER/src /home/pi/SAMEE-WATER/.venv-web/bin/python -m samee_water.web.identity_registry ID_MEDIDOR --register
sudo env PYTHONPATH=/home/pi/SAMEE-WATER/src /home/pi/SAMEE-WATER/.venv-web/bin/python -m samee_water.web.identity_registry ID_MEDIDOR --retire
```

Si hay metadatos previos, `--register` los rechaza para evitar una transferencia silenciosa. Tras comprobar que corresponde conservarlos, PYP puede autorizarlo expresamente añadiendo `--adopt` al registro. Para un reemplazo físico con DevEUI distinto, la proyección oculta los metadatos anteriores hasta que PYP registre la nueva identidad. Para conservar la información antigua sin transferirla, respaldar el documento privado y su auditoría, restaurar los campos del medidor con la herramienta local y registrar la nueva identidad sin `--adopt`; para reasignarla, revisar y usar `--adopt`. El historial del registro conserva las vinculaciones retiradas y sustituidas. El proceso requiere revisión operativa y POSIX en Raspberry.

El documento comercial y su auditoría siguen siendo una sola unidad atómica de hasta 4 MiB. Cuando una escritura falla tras reemplazar el documento, su resultado puede ser incierto; comprobar la auditoría antes de reintentar. Las credenciales, claves TLS y datos permanecen fuera de Git. La cuenta autenticada se registra en la auditoría; jamás registrar contraseñas, cookies ni tokens.

## Creación local de credenciales

Preparar un directorio privado `/etc/samee-water-admin` de lectura restringida y propiedad administrativa. La herramienta `PYTHONPATH=src .venv-web/bin/python -m samee_water.web.admin_credentials` solicita usuario y contraseña mediante entrada interactiva; la contraseña no va en argumentos ni historial. Para cambiarla, repetir el procedimiento bajo la identidad administradora del sistema; reiniciar la aplicación invalida sesiones, y una modificación del archivo también las invalida al siguiente acceso. Recuperación: un administrador local autorizado establece una nueva contraseña. No ejecutar este procedimiento en Raspberry hasta su aprobación.

## TLS y servicio propuesto

El archivo `systemd/samee-water-admin.service` es una propuesta no instalada; escucha por defecto en `127.0.0.1:8443`, una instancia. Requiere `/etc/samee-water-admin/tls.crt`, `tls.key` y `auth.json`. Para laboratorio se debe emitir un certificado con SAN de la IP o nombre realmente autorizado, mantener la clave privada con acceso exclusivo al usuario/grupo administrativo, distribuir el certificado de la CA al almacén de confianza de los equipos autorizados y comprobar el nombre y la cadena. Renovar y sustituir certificado y clave antes del vencimiento, revocar o retirar la confianza cuando sea necesario y reiniciar exclusivamente el servicio administrativo tras revisar cambios. No ignorar advertencias permanentes del navegador. La configuración LAN requiere un drop-in con dirección concreta y `SAMEE_ADMIN_ORIGIN` coincidente; no se han validado los comandos ni el comportamiento de arranque en Raspberry.

Coordinar cuidadosamente propiedad y grupo del directorio `samee-water-admin`, archivos temporales, herramienta local, usuario `samee-admin` y grupo de lectura del proyector: el reemplazo atómico cambia el propietario al del proceso que escribe. La configuración POSIX que permita ambas escrituras sin ampliar privilegios no está validada; impedir la activación hasta demostrar que cada identidad puede operar correctamente y que `samee-web` no puede escribir ni leer la fuente privada. No basta con ensayar permisos en Windows.

Las unidades propuestas requieren que exista el grupo de solo lectura `samee-registry` antes de instalarlas. Propuesta de matriz: `/etc/samee-water-admin` root:samee-registry 2750, `identities.json` root:samee-registry 0640; `auth.json` y `tls.key` root:samee-admin 0640, de modo que el proyector pueda atravesar el directorio y leer el registro pero no las credenciales o la clave. `samee-admin` recibe `samee-registry` y `samee-web` como grupos suplementarios; el proyector recibe `pi` y `samee-registry`. El directorio de metadatos requiere un grupo de escritura compartido por la herramienta local y samee-admin y una ACL restringida de lectura para el proyector; deben comprobarse la herencia de ACL y el reemplazo por ambas identidades antes de activar. Esta matriz es propuesta no validada: verificar propietarios, directorios padre y lectura/escritura efectivas, incluyendo tras el reemplazo atómico. No agregar samee-admin al grupo pi ni permitir acceso de samee-web al registro privado.

Para habilitar el enlace desde el dashboard, `SAMEE_ADMIN_URL` debe ser un origen HTTPS válido configurado localmente en la unidad web; por defecto no se muestra el enlace. El servicio público no necesita acceder a secretos ni escribir en el directorio administrativo.

## Matriz POSIX propuesta, pendiente de prueba

| Recurso | Propietario y acceso propuestos | Comprobación indispensable |
|---|---|---|
| Código y `.venv-web` | `pi`, lectura y recorrido de `samee-web` y `samee-admin` | Comprobar componentes de ruta; ACL de recorrido, sin listado, en `/home/pi` cuando haga falta. |
| `/etc/samee-water-admin` | `root:samee-registry` 2750 | proyector y admin recorren; web pública no. |
| `identities.json` y temporales de registro | `root:samee-registry` 0640 | proyector y admin leen; ninguno escribe ni reemplaza; root conserva escritura del directorio. |
| `auth.json`, `tls.key` | `root:samee-admin` 0640 | admin lee; proyector y web no. El creador de credenciales asigna el grupo antes de publicar. |
| `/var/lib/samee-water-admin` | `samee-admin:samee-admin` 2770; ACL de recorrido y lectura para `pi` | admin y root escriben; `pi` solo lee; web no accede. |
| `metadata.json`, auditoría integrada, temporales | grupo `samee-admin`, 0640; ACL heredada `u:pi:r--` | repetir lectura de `pi` después de reemplazos por root y samee-admin; auditar ACL efectiva y máscara. |
| `.metadata.lock` | creado por escritor, 0600; directorio compartido | escritores coordinan exclusión; `pi` y `samee-web` no pueden crear ni borrar. |
| `/var/lib/samee-water-web/meters.json` | `pi:samee-web` 0640, directorio 0750 | web y admin leen, solo proyector reemplaza. |

Las ACL por defecto y el bit setgid se deben verificar tras cada reemplazo atómico, no solo al crear el directorio. Las unidades necesitan el grupo `samee-registry` creado antes de instalarse. Ninguna de estas pruebas de permisos fue ejecutada en este PC.

## Protocolo de actualización de laboratorio — no ejecutado

No ejecutar hasta publicar una revisión autorizada y completar los pendientes; detenerse ante cualquier fallo o diferencia. Los ejemplos suponen la instalación informada en `/home/pi/SAMEE-WATER`, pero las identidades, versiones, ACL, rutas y certificados existentes deben revisarse antes. Los bloques no sustituyen la validación funcional en Raspberry.

```bash
set -eu
systemctl is-active samee-water.service ttn-gateway.service lorawan-queue.service
systemctl is-active samee-water-projection.timer samee-water-web.service
cd /home/pi/SAMEE-WATER
git status --short --branch
git rev-parse HEAD
sha256sum dashboard/img/logo_pyp.png
```

Detenerse si hay cambios locales no esperados, servicios esenciales inactivos o el hash del logo no es `15038971c06a40e3a6a5714c3e07beade298c48d777e14c81a154dfe75a839c1`. Respaldar con permisos restrictivos la configuración de unidades y drop-ins existentes y, si existen, los directorios administrativos; no copiar credenciales ni capturas al repositorio. Después del respaldo y solo con un hash publicado autorizado:

```bash
git pull --ff-only
git rev-parse HEAD
PYTHONPATH=src .venv-web/bin/python -m unittest discover -s tests
sudo systemd-analyze verify systemd/samee-water-projection.service systemd/samee-water-projection.timer systemd/samee-water-web.service systemd/samee-water-admin.service
```

Comparar el hash con el autorizado y detenerse si falla cualquier prueba o `systemd-analyze`. Crear cuentas y directorios solo si no existen; si existen, inspeccionarlos en vez de sobreescribirlos. Instalar previamente `acl` mediante el procedimiento de paquetes aprobado del sistema si `setfacl` no existe.

```bash
getent group samee-registry || sudo groupadd --system samee-registry
getent group samee-admin || sudo groupadd --system samee-admin
id samee-admin || sudo useradd --system --gid samee-admin --no-create-home --shell /usr/sbin/nologin samee-admin
sudo test ! -e /etc/samee-water-admin && sudo install -d -o root -g samee-registry -m 2750 /etc/samee-water-admin
sudo test ! -e /var/lib/samee-water-admin && sudo install -d -o samee-admin -g samee-admin -m 2770 /var/lib/samee-water-admin
sudo setfacl -m u:pi:rx -m d:u:pi:r-x /var/lib/samee-water-admin
sudo setfacl -m u:samee-web:--x -m u:samee-admin:--x /home/pi
```

Si un directorio ya existe, el bloque se detiene: comparar primero sus propietarios, ACL y datos con la matriz y migrar mediante un procedimiento revisado. Las ACL de `/home/pi` conceden recorrido de nombres conocidos, no listado. Confirmar que el código y el entorno sean legibles sin ampliar permisos globales.

Crear credenciales una sola vez: `sudo test ! -e /etc/samee-water-admin/auth.json` seguido de `sudo env PYTHONPATH=/home/pi/SAMEE-WATER/src /home/pi/SAMEE-WATER/.venv-web/bin/python -m samee_water.web.admin_credentials`. Comprobar `root:samee-admin 0640`. Generar certificado únicamente si no existen clave ni certificado, sustituyendo la IP por la realmente autorizada:

```bash
sudo test ! -e /etc/samee-water-admin/tls.key
sudo test ! -e /etc/samee-water-admin/tls.crt
sudo openssl req -x509 -newkey rsa:3072 -nodes -days 365 -subj '/CN=SAMEE-WATER laboratorio' -addext 'subjectAltName=IP:192.168.5.169' -keyout /etc/samee-water-admin/tls.key -out /etc/samee-water-admin/tls.crt
sudo chown root:samee-admin /etc/samee-water-admin/tls.key /etc/samee-water-admin/tls.crt
sudo chmod 0640 /etc/samee-water-admin/tls.key /etc/samee-water-admin/tls.crt
```

Verificar SAN y huella del certificado y confiarlo en el almacén de cada equipo administrativo por un canal autorizado. Registrar explícitamente cada ID real con el comando `identity_registry ... --register` documentado arriba; `--adopt` requiere decisión expresa. Antes de instalar unidades, comprobar que `samee-admin` no pueda escribir el registro, que `pi` no pueda leer credenciales y que `samee-web` no acceda al directorio privado. Repetir comprobaciones tras modificaciones comerciales hechas por root y samee-admin. Un fallo de estos controles impide continuar.

La instalación de unidades sobre una Raspberry 02D.1 existente debe preservar sus drop-ins. Comparar y respaldar cada unidad instalada, revisar la presencia del drop-in `SupplementaryGroups=pi` y sustituir únicamente las unidades de proyección y web autorizadas y añadir la administrativa; ejecutar `systemctl daemon-reload`, `systemd-analyze verify` sobre las rutas instaladas y activar exclusivamente el nuevo servicio después de comprobar la proyección. No reiniciar el receptor ni los servicios LoRaWAN. Los comandos específicos de sustitución y del bind LAN deben adaptarse al estado observado y validarse antes de cualquier ejecución; este protocolo aún no está aprobado como reproducible.

## Reversión limitada — no ejecutada

Si se aprueba una instalación posterior y falla, el administrador debe detener y deshabilitar solo `samee-water-admin.service`, restaurar desde el respaldo revisado las unidades y drop-ins web y de proyección, ejecutar `systemctl daemon-reload` y verificar la proyección y el servicio web anteriores. Conservar los directorios comerciales, auditoría, credenciales y capturas. Comprobar los tres servicios originales; no detenerlos ni reiniciarlos. El procedimiento debe ensayarse en laboratorio antes de considerarlo validado.
