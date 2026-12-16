# SAMEE-WATER — FASE 02B: Preparación definitiva, publicación y despliegue de laboratorio en Raspberry Pi

## ROL

Actúa como arquitecto senior de software IoT e ingeniero especialista en sistemas embebidos, Raspberry Pi, Linux Debian, Python, LoRaWAN, MQTT TLS, SQLite, systemd, Git, ciberseguridad y sistemas industriales de telemedición.

## 1. CONTEXTO DEL PROYECTO

Empresa: PYP Tecnología Electrónica S.A.S.

Producto: SAMEE-WATER.

Directorio de desarrollo en PC:

`D:\promate\raspberry\SAMEE-WATER`

Repositorio remoto:

`https://github.com/pyptec/SAMEE-WATER.git`

Rama actual:

`feature/fase02-mqtt-ttn`

Commit base publicado:

`ace3dc9bcd5c3a3f5f0a943c69243a131a13e76c`

Estado del desarrollo:

- FASE 00: aprobada.
- FASE 01: aprobada con observaciones.
- FASE 01A: aprobada con observaciones.
- FASE 02: aprobada offline.
- FASE 02A: bloqueada para validación real.
- FASE 02B: preparación para despliegue.
- FASE 03: no autorizada.

Último resultado reportado: 36 pruebas aprobadas en Python 3.10.6 y 3.12.1.

La validación MQTT desde Windows no mostró conexiones TCP establecidas ni capturas JSONL. La causa no está confirmada.

Se decide efectuar la validación real en la Raspberry Pi donde funciona el gateway RAK5146.

## 2. LECTURA OBLIGATORIA

Antes de realizar cambios, leer íntegramente:

- AGENTS.md
- prompt.md
- codexrules.md
- FASE_00.md
- FASE_01.md
- FASE_01A.md
- FASE_02.md
- FASE_02A.md
- FASE_02B.md, si existe.
- docs/arquitectura.md
- docs/protocolo_axioma_w1.md
- docs/integracion_mqtt_ttn.md
- docs/bitacora/bitacora_maestra.md
- pyproject.toml
- .gitignore

Inspeccionar todos los módulos de configuración, decodificación, ingesta MQTT y pruebas.

Verificar el estado Git real.

No duplicar componentes que ya estén implementados.

## 3. ENTORNO REAL DE LA RASPBERRY

Evidencias suministradas por el administrador:

- Hostname: rak-gateway.
- Hardware: Raspberry Pi 4 de 2 GB.
- Concentrador: RAK5146 SPI.
- Región LoRaWAN: AU915.
- Sistema operativo: Debian 12 Bookworm.
- Python: 3.11.2.
- RAM total: 1.8 GiB.
- RAM utilizada: 185 MiB.
- RAM disponible: 1.6 GiB.
- SWAP total: 511 MiB.
- SWAP utilizada: 0 bytes.
- Almacenamiento total: 57 GB.
- Almacenamiento disponible: 49 GB.
- Temperatura CPU: 47.7 °C.
- Load average: 0.21, 0.17, 0.12.
- Zona horaria: UTC.
- NTP activo.
- Reloj del sistema sincronizado según diagnóstico previo.

La conexión hacia nam1.cloud.thethings.network fue comprobada mediante:

- Resolución DNS satisfactoria.
- Conexión TCP al puerto 8883.
- Handshake TLS 1.3 mediante OpenSSL.
- Validación del certificado.
- Validación del hostname.
- Verify return code: 0 (ok).

Estas evidencias no demuestran todavía autenticación MQTT, CONNACK, SUBACK ni recepción de uplinks mediante SAMEE-WATER.

## 4. INFRAESTRUCTURA EXISTENTE PROTEGIDA

El packet forwarder original se encuentra en:

`/opt/ttn-gateway/packet_forwarder/lora_pkt_fwd/`

El archivo global_conf.json contiene:

- server_address: 127.0.0.1
- serv_port_up: 1700
- serv_port_down: 1700

El servicio lorawan-queue.service recibe los paquetes UDP locales y actúa como proxy de almacenamiento y reenvío.

Directorio:

`/home/pi/lorawan_queue/`

Base de datos:

`/home/pi/lorawan_queue/lorawan_queue.db`

Entorno virtual:

`/home/pi/lorawan_queue/.venv/`

Los siguientes servicios se encuentran activos y habilitados:

- ttn-gateway.service
- lorawan-queue.service

Está confirmado que el proxy escucha en 127.0.0.1:1700.

No detener, reiniciar, modificar ni reemplazar estos servicios.

SAMEE-WATER deberá operar independientemente y no acceder directamente al hardware SPI, GPIO ni al puerto UDP 1700.

Tampoco deberá escribir en la base de datos de lorawan_queue.

## 5. SERVICIOS ANTERIORES DESACTIVADOS

El administrador desactivó correctamente:

- dashboard.service
- mosquitto.service
- postgresql.service
- postgresql@15-main.service
- redis-server.service

El archivo:

`/etc/postgresql/15/main/start.conf`

fue respaldado y configurado en modo manual.

El clúster PostgreSQL está inactivo y deshabilitado.

No desinstalar estos programas.

No eliminar archivos, bases de datos ni código del proyecto de la Universidad.

No reactivar estos servicios durante el despliegue.

SAMEE-WATER no requiere un broker MQTT local, PostgreSQL ni Redis.

## 6. EVIDENCIAS DE RECEPCIÓN LORAWAN

La cola existente reportó:

- Total: 2953 paquetes.
- Pending: 0.
- Sent: 2953.

Últimos registros:

| Hora UTC | ID | Estado |
|---|---|---|
| 15:45:13 | 2950 | SENT |
| 16:05:12 | 2951 | SENT |
| 16:25:12 | 2952 | SENT |
| 16:45:12 | 2953 | SENT |

Gateway EUI:

`88A29EFFFEE16DB5`

Se observa una periodicidad aproximada de 20 minutos.

No afirmar que todos los paquetes corresponden al Axioma sin comprobar su identidad.

No interpretar el ACK UDP como evidencia de aceptación definitiva del uplink por la aplicación TTN.

No asumir que el intervalo de los deltas históricos es de 20 minutos.

## 7. ANOMALÍA TEMPORAL IDENTIFICADA

El proxy existente registró las siguientes diferencias para rxpk.time:

- 15:45:13 UTC: 340 segundos.
- 16:05:12 UTC: 1541 segundos.
- 16:25:12 UTC: 2741 segundos.
- 16:45:12 UTC: 3941 segundos.

El incremento progresivo sugiere una posible referencia temporal congelada o desactualizada.

La causa raíz no está confirmada.

El proxy reporta que utiliza el reloj local UTC cuando rxpk.time está fuera de rango.

SAMEE-WATER deberá:

- Conservar los timestamps originales disponibles.
- Diferenciar timestamp del medidor, recepción TTN, recepción MQTT local y gateway.
- Identificar diferencias temporales.
- No sustituir automáticamente el timestamp del medidor por el timestamp del gateway.
- No corregir silenciosamente datos históricos.
- No utilizar el timestamp del gateway como referencia definitiva de facturación.

No modificar el proxy ni el software RAK para corregir esta anomalía durante la presente fase.

Registrar el hallazgo como pendiente de investigación independiente.

## 8. AUDITORÍA Y MEJORAS DEL RECEPTOR MQTT

Ejecutar inicialmente todas las pruebas existentes.

Revisar el motivo por el que el receptor MQTT puede permanecer ejecutándose sin información visible en consola.

Implementar diagnóstico inmediato para:

- Inicio del programa.
- Versión de Python.
- Configuración cargada.
- Número de medidores configurados y habilitados.
- Host y puerto MQTT.
- Inicio de conexión.
- Errores DNS.
- Errores TCP.
- Errores TLS.
- Errores de autenticación.
- CONNACK.
- SUBACK.
- Desconexión.
- Reconexión.
- Recepción de uplinks.
- DevEUI.
- FPort.
- Volumen acumulado en litros y metros cúbicos.
- RSSI y SNR.
- Resultado de decodificación.
- Escritura de capturas.
- Errores y descartes.

Mostrar un resumen periódico configurable, inicialmente cada 60 segundos.

Utilizar logging estructurado, salida inmediata y timestamps UTC.

El diagnóstico deberá funcionar tanto en consola como en journald.

No registrar credenciales ni volcar configuraciones privadas completas.

## 9. CONFIGURACIÓN MQTT

Parámetros reales de referencia:

- Host: nam1.cloud.thethings.network.
- Puerto: 8883.
- Protocolo: MQTT 3.1.1.
- TLS obligatorio.
- Application ID: medidor-agua-jp.
- Usuario: medidor-agua-jp@ttn.
- Tópico: v3/medidor-agua-jp@ttn/devices/+/up.
- QoS: 0.
- Variable de entorno: TTN_API_KEY.

Verificar coherencia con la configuración privada existente y con la consola MQTT de TTN, cuando el administrador proporcione evidencia.

No modificar TTN.

No enviar downlinks.

Utilizar un Client ID independiente para evitar conflictos con otros receptores MQTT.

Mantener reconexión automática y recuperación de suscripciones.

No deshabilitar la validación TLS ni del hostname.

## 10. CONFIGURACIÓN DE MEDIDORES

Mantener diez posiciones configurables e independientes.

Inicialmente habilitar únicamente:

- ID interno: 1.
- Device ID: calle3sur-103-nuevo.
- DevEUI: 8C83FC0500935731.
- Modelo: Axioma Qalcosonic W1.
- Perfil: LEGACY_TTN provisional.
- FPort principal: 100.
- Intervalo histórico: null.

Mantener las nueve posiciones restantes deshabilitadas.

Conservar paquetes FPort 101 y 103 sin atribuirles interpretaciones definitivas no verificadas.

Las alarmas permanecen pendientes de validación física.

## 11. ESTRUCTURA DE INSTALACIÓN LINUX

Directorio del repositorio:

`/home/pi/SAMEE-WATER/`

Entorno virtual independiente:

`/home/pi/SAMEE-WATER/.venv/`

Configuraciones privadas:

`/etc/samee-water/medidores.yml`

`/etc/samee-water/mqtt.yml`

`/etc/samee-water/credentials.env`

Directorio de datos:

`/var/lib/samee-water/`

Directorio de capturas:

`/var/lib/samee-water/captures/`

Preparar scripts de instalación revisables e idempotentes.

No sobrescribir archivos privados existentes.

No utilizar el entorno virtual de lorawan_queue.

No instalar dependencias Python globalmente.

No utilizar sudo pip.

Verificar las dependencias necesarias para Python 3.11.2 y Debian 12.

No realizar una actualización general del sistema operativo.

## 12. TARIFAS PRIVADAS

Mantener como requisito obligatorio:

`/etc/samee-water/tarifas.yml`

Este archivo contendrá posteriormente:

- Precio del metro cúbico.
- Tarifas individuales o compartidas.
- Cargos fijos.
- Alcantarillado, cuando corresponda.
- Otros cargos configurables.
- Fechas de vigencia.
- Política de redondeo.

Solamente PYP tendrá permisos de modificación.

El servicio de facturación tendrá acceso de lectura restringido.

Los clientes no podrán acceder al YAML ni modificar tarifas.

Las configuraciones económicas reales permanecerán fuera de Git.

Cada liquidación futura conservará una copia inmutable de las tarifas aplicadas.

No implementar todavía el motor de liquidación.

## 13. SERVICIO SYSTEMD

Preparar o revisar:

`systemd/samee-water.service`

Requisitos:

- Servicio independiente.
- Usuario sin privilegios de root.
- Entorno virtual propio.
- Rutas absolutas.
- EnvironmentFile privado o mecanismo seguro equivalente.
- Reinicio automático ante fallos.
- Tiempo configurable entre reinicios.
- Registro en journald.
- PYTHONUNBUFFERED habilitado.
- Cierre controlado mediante SIGTERM.
- Permisos mínimos necesarios.
- Directorio persistente de capturas.
- UMask restrictiva.
- Protección del sistema de archivos.
- Sin privilegios de acceso al hardware.
- Sin dependencia de PostgreSQL, Redis o Mosquitto.

Revisar la compatibilidad de las directivas de seguridad con Debian 12 y la ubicación del entorno virtual.

No crear dependencias que puedan provocar la detención o reinicio del gateway o de lorawan_queue.

Preparar la instalación, pero no activar automáticamente el servicio antes de la prueba manual.

## 14. CAPTURA Y RETENCIÓN

Mantener el almacenamiento temporal JSONL de la FASE 02.

Verificar:

- Permisos restrictivos.
- Límites de tamaño.
- Rotación configurable.
- Registro de descartes.
- Registro de errores de almacenamiento.
- Conservación del payload original para mensajes admitidos.
- Registro de identificadores y timestamps.
- Independencia entre medidores.

Configurar una capacidad de captura suficiente para una prueba inicial de 24 a 48 horas.

Justificar la capacidad mediante estimaciones explícitas y posteriormente mediciones reales.

No garantizar ausencia de pérdida de paquetes con MQTT QoS 0.

No implementar todavía SQLite definitiva ni reconstrucción histórica.

## 15. PRUEBAS EN EL PC

Conservar las 36 pruebas existentes.

Agregar pruebas para:

- Diagnóstico inicial.
- CONNACK exitoso y fallido.
- SUBACK exitoso y fallido.
- Errores de conexión.
- Resumen periódico.
- Protección de credenciales.
- Cierre mediante señales cuando corresponda.
- Vaciado controlado de la cola.
- Configuración de rutas Linux.
- Captura y rotación.
- Conservación de timestamps.
- No exposición de archivos privados.

Ejecutar las pruebas en Python 3.10.6 y 3.12.1.

No declarar pruebas exitosas en Python 3.11.2 hasta ejecutarlas realmente en Raspberry.

## 16. GIT Y PUBLICACIÓN

Preparar una versión candidata de laboratorio que incluya las fases 02, 02A y 02B.

Antes de publicar:

- Ejecutar las pruebas.
- Revisar todos los archivos modificados.
- Comprobar integridad del fixture.
- Revisar secretos y credenciales.
- Verificar archivos privados excluidos.
- Verificar git diff --check.
- Revisar la bitácora.
- Confirmar la rama actual.

Publicar únicamente cuando exista autorización expresa en un mensaje directo del administrador.

No considerar este documento como autorización independiente de publicación.

La rama candidata será:

`feature/fase02-mqtt-ttn`

No integrar en main.

No utilizar force push.

Todo commit y push se realizará desde el PC.

En la Raspberry únicamente se permite clonar y descargar código mediante Git.

No realizar commits ni push desde la Raspberry.

## 17. PROCEDIMIENTO DE INSTALACIÓN EN RASPBERRY

Preparar los comandos exactos, completos y en orden para:

1. Verificar que los servicios protegidos continúan activos.
2. Comprobar el puerto UDP 1700.
3. Verificar Python 3.11.2.
4. Verificar DNS, TCP y TLS.
5. Clonar el repositorio en /home/pi/SAMEE-WATER.
6. Seleccionar la rama publicada.
7. Verificar hash local y remoto.
8. Crear el entorno virtual.
9. Instalar dependencias.
10. Ejecutar las pruebas unitarias.
11. Crear las rutas privadas.
12. Instalar los YAML sin sobrescribir configuraciones existentes.
13. Configurar la API Key sin exponerla.
14. Verificar permisos efectivos.
15. Ejecutar manualmente el receptor.
16. Consultar capturas.
17. Instalar el archivo systemd después de aprobación.
18. Habilitar el servicio.
19. Consultar journalctl.
20. Detener únicamente SAMEE-WATER cuando sea necesario.

Preparar también el procedimiento de reversión.

La reversión no deberá afectar ttn-gateway.service ni lorawan-queue.service.

No asumir acceso SSH de Codex a la Raspberry.

Si Codex no tiene acceso autorizado, proporcionar los comandos al administrador para que los ejecute.

## 18. VALIDACIÓN REAL EN RASPBERRY

La primera prueba manual tendrá una ventana propuesta de 60 minutos, debido al patrón observado de recepción cercano a 20 minutos.

Verificar:

- Conexión TLS real desde Python.
- Autenticación MQTT.
- CONNACK exitoso.
- SUBACK exitoso.
- Recepción de uplinks reales.
- DevEUI correcto.
- Decodificación FPort 100.
- Volumen acumulado.
- Captura JSONL.
- Permisos de captura.
- Consumo de memoria.
- Consumo de CPU.
- Temperatura de la Raspberry.
- Conservación de todos los timestamps.

Objetivo inicial: recibir al menos dos uplinks reales del medidor configurado.

Si no llegan mensajes, diferenciar entre fallo de conexión, fallo de suscripción y ausencia de transmisiones del dispositivo.

No utilizar fixtures como evidencia de recepción real.

Realizar posteriormente una prueba de reconexión exclusiva del receptor SAMEE-WATER.

No desconectar Ethernet, Wi-Fi o el módem.

No interrumpir el gateway ni el proxy LoRaWAN.

Una vez aprobada la prueba manual, instalar y activar systemd con autorización del administrador.

Preparar una prueba de estabilidad de 24 a 48 horas.

No ejecutar un reinicio general de la Raspberry sin autorización.

## 19. DOCUMENTACIÓN Y BITÁCORA

Crear o actualizar:

- FASE_02B.md
- docs/instalacion_raspberry.md
- docs/integracion_mqtt_ttn.md
- docs/arquitectura.md
- README.md
- systemd/samee-water.service
- Scripts de instalación correspondientes.
- docs/bitacora/bitacora_maestra.md

Mantener una sola bitácora acumulativa.

Registrar:

- Prompt completo.
- Evidencias entregadas por el administrador.
- Estado del entorno Raspberry.
- Servicios desactivados y protegidos.
- Anomalía temporal del gateway.
- Código relevante.
- Comandos realmente ejecutados.
- Resultados de pruebas.
- Fallos y correcciones.
- Limitaciones.
- Estado Git.
- Procedimiento de despliegue.
- Procedimiento de reversión.

Diferenciar evidencias ejecutadas por Codex, evidencias entregadas por el administrador y pruebas aún pendientes.

## 20. RESTRICCIONES

- Nunca inventar resultados.
- No modificar /opt/ttn-gateway.
- No modificar lorawan_queue.
- No detener servicios protegidos.
- No alterar la red.
- No modificar TTN.
- No modificar el JavaScript de TTN.
- No enviar downlinks.
- No acceder directamente al SPI ni GPIO.
- No eliminar bases de datos anteriores.
- No reactivar servicios deshabilitados.
- No publicar credenciales.
- No implementar SQLite definitiva.
- No implementar API REST.
- No implementar dashboard.
- No implementar facturación.
- No iniciar FASE 03.

## 21. CRITERIOS DE ACEPTACIÓN

Separar la evaluación en dos niveles.

### A. Versión candidata preparada

- Auditoría inicial completada.
- Pruebas del PC satisfactorias.
- Diagnóstico MQTT visible.
- Configuración privada protegida.
- Servicio systemd preparado.
- Procedimiento de instalación completo.
- Procedimiento de reversión documentado.
- Compatibilidad prevista con Debian 12.
- Infraestructura existente protegida.
- Bitácora actualizada.

### B. Despliegue real validado

- Repositorio instalado en Raspberry.
- Hash de la versión verificado.
- Pruebas reales ejecutadas en Python 3.11.2.
- Autenticación MQTT exitosa.
- SUBACK confirmado.
- Recepción de uplinks reales.
- Capturas verificadas.
- Permisos efectivos comprobados.
- Reconexión comprobada.
- Servicios RAK y lorawan_queue operativos.
- Servicio systemd funcionando después de autorización.

No declarar aprobado el despliegue real cuando solamente se haya preparado la versión candidata.

## 22. FORMATO DE ENTREGA

Presentar:

1. Resumen ejecutivo.
2. Auditoría inicial.
3. Estado real del código.
4. Mejoras realizadas.
5. Árbol de archivos.
6. Dependencias.
7. Resultados reales de pruebas.
8. Configuración systemd.
9. Comandos completos de instalación.
10. Procedimiento de configuración privada.
11. Procedimiento de validación MQTT.
12. Procedimiento de reversión.
13. Seguridad y permisos.
14. Estado Git.
15. Riesgos y limitaciones.
16. Cumplimiento individual de criterios.
17. Confirmación de actualización de bitácora.
18. Dictamen de versión candidata.
19. Dictamen independiente de despliegue real.

Finalizar la preparación de la versión candidata y detenerse antes del commit y push hasta recibir autorización directa.

No iniciar FASE 03.