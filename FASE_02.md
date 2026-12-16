# SAMEE-WATER — FASE 02: Recepción segura MQTT desde TTN

## ROL

Actúa como arquitecto senior de software IoT e ingeniero especialista en Python, MQTT, LoRaWAN, The Things Network, Raspberry Pi, ciberseguridad, comunicaciones industriales, telemetría y sistemas de medición de agua.

## 1. CONTEXTO

Proyecto: SAMEE-WATER.

Empresa: PYP Tecnología Electrónica S.A.S.

Directorio oficial:

D:\promate\raspberry\SAMEE-WATER

Repositorio remoto:

https://github.com/pyptec/SAMEE-WATER.git

Rama actual:

feature/fase01-axioma-decoder

Estado:

- FASE 00 publicada en GitHub.
- FASE 01 aprobada con observaciones.
- FASE 01A aprobada con observaciones.
- 24 pruebas aprobadas en Python 3.10.6.
- 24 pruebas aprobadas en Python 3.12.1.
- Validación física de alarmas pendiente.
- Intervalo histórico pendiente de confirmación.
- Python 3.11 en Raspberry pendiente de validación.
- Configuración privada de tarifas incorporada como requisito obligatorio.

Hardware objetivo:

- Raspberry Pi 4 de 2 GB.
- Concentrador RAK5146 SPI.
- LoRaWAN AU915.
- Diez medidores Axioma Qalcosonic W1 configurables.

## 2. LECTURA OBLIGATORIA

Antes de modificar archivos, leer íntegramente:

- AGENTS.md
- prompt.md
- codexrules.md
- FASE_00.md
- FASE_01.md
- FASE_01A.md
- docs/arquitectura.md
- docs/protocolo_axioma_w1.md
- docs/bitacora/bitacora_maestra.md
- pyproject.toml
- .gitignore
- config/medidores.example.yml
- src/samee_water/decoders/axioma_w1.py
- src/samee_water/decoders/ttn.py
- src/samee_water/config/meters.py
- tests/test_axioma_w1.py
- tests/test_phase01a.py
- tests/fixtures/axioma_uplink.json

Inspeccionar el repositorio y verificar su estado real.

## 3. AUDITORÍA PREVIA AL CIERRE DE FASE 01 Y 01A

Ejecutar nuevamente las pruebas existentes.

Confirmar:

- Integridad del fixture original.
- Procedencia y versiones instaladas de PyYAML.
- Dependencias instaladas en cada entorno.
- Ausencia de credenciales en archivos que se publicarán.
- Exclusión de las configuraciones privadas.
- Conservación de los perfiles de protocolo.
- Cumplimiento de las reglas de Git.
- Consistencia de la documentación.

Revisar si el perfil LEGACY_TTN coincide con el JavaScript originalmente suministrado.

Si el JavaScript completo no está disponible en el repositorio o bitácora, dejar esta comprobación pendiente. No inventar equivalencias.

No bloquear la recepción de paquetes por la falta de validación física de las alarmas, pero mantener dichas alarmas como interpretaciones provisionales.

## 4. CIERRE GIT DE FASE 01 Y 01A

Se autoriza publicar exclusivamente los cambios correspondientes a FASE 01 y FASE 01A, después de superar las comprobaciones anteriores.

Registrar:

- Archivos incluidos.
- Resultado de las pruebas.
- Revisión de seguridad.
- Hash del fixture.
- Hash del commit.
- Rama publicada.
- Verificación local y remota.

No utilizar force push.

No eliminar ramas.

No publicar archivos privados.

No integrar automáticamente en main.

Una vez publicado el cierre, crear desde ese commit una rama:

feature/fase02-mqtt-ttn

No realizar commit ni push de los cambios de FASE 02 hasta recibir autorización.

## 5. OBJETIVO DE FASE 02

Implementar un servicio Python independiente que reciba mensajes MQTT de The Things Network mediante TLS.

El servicio deberá permitir recibir información de hasta diez medidores inicialmente, utilizando una sola conexión MQTT.

La recepción deberá mantenerse completamente independiente del software original RAK.

No modificar el packet forwarder.

No modificar /opt/ttn-gateway.

No modificar TTN ni el JavaScript existente.

## 6. CONFIGURACIÓN MQTT

Utilizar como referencia:

Servidor:

nam1.cloud.thethings.network

Puerto:

8883

Protocolo:

MQTT 3.1.1

Usuario:

medidor-agua-jp@ttn

Tópico:

v3/medidor-agua-jp@ttn/devices/+/up

QoS:

0

Autenticación:

API Key obtenida mediante variable de entorno TTN_API_KEY.

Consultar y documentar la referencia oficial:

https://www.thethingsindustries.com/docs/integrations/other-integrations/mqtt/

Crear config/mqtt.example.yml.

El archivo deberá permitir configurar:

- Servidor.
- Puerto.
- Application ID.
- Tenant ID.
- Client ID.
- Usuario.
- Variable de entorno de la contraseña.
- Tópico.
- TLS obligatorio.
- Keepalive.
- Tiempo de conexión.
- Tiempo mínimo y máximo de reconexión.
- Tamaño máximo de mensaje.
- Capacidad de cola.
- Nivel de logging.

Los parámetros comerciales y técnicos reales deberán permanecer fuera de Git.

## 7. CLIENTE MQTT

Utilizar preferiblemente paho-mqtt.

Seleccionar una versión compatible con Python 3.10, 3.11 y 3.12, verificando documentalmente la compatibilidad y ejecutando pruebas en las versiones disponibles.

No declarar compatibilidad ejecutada en Python 3.11 si no se ha probado.

Implementar:

- Conexión TLS con validación de certificado.
- Autenticación.
- Suscripción automática al conectar.
- Reconexión con backoff configurable.
- Recuperación de suscripciones después de una desconexión.
- Inicio y cierre controlado.
- Gestión de errores.
- Timeouts.
- Identificación del estado de conexión.
- Manejo de mensajes inválidos sin detener el servicio.
- Validación del tópico.
- Protección contra mensajes excesivamente grandes.

Utilizar la API de callbacks apropiada para la versión instalada de paho-mqtt.

No deshabilitar la validación TLS.

No registrar API Keys, contraseñas ni tokens sensibles.

## 8. PROCESAMIENTO DE MENSAJES

Para cada mensaje recibido:

1. Registrar el timestamp local de recepción en UTC.
2. Conservar los bytes originales del mensaje MQTT.
3. Validar el tamaño.
4. Interpretar el JSON.
5. Normalizar ApplicationUp utilizando el módulo existente.
6. Extraer Application ID, Device ID y DevEUI.
7. Verificar si el medidor está configurado.
8. Seleccionar su perfil de protocolo.
9. Identificar el FPort.
10. Decodificar FPort 100 cuando corresponda.
11. Conservar los mensajes de otros FPort.
12. Identificar advertencias y errores.
13. Entregar el resultado a una interfaz de almacenamiento desacoplada.

El callback MQTT no deberá realizar operaciones prolongadas que bloqueen la recepción.

Utilizar un mecanismo de cola acotada y procesamiento independiente.

## 9. CONFIGURACIÓN DE MEDIDORES

Reutilizar el validador YAML existente.

Cada medidor se identificará mediante DevEUI y tendrá una configuración independiente.

Utilizar inicialmente como referencia el medidor real:

- Device ID: calle3sur-103-nuevo.
- DevEUI: 8C83FC0500935731.
- Application ID: medidor-agua-jp.
- Modelo: QALCOSONIC_W1.
- FPort principal: 100.
- Intervalo histórico: pendiente de confirmar.
- Perfil: explícitamente configurado y provisional hasta validación física.

No seleccionar automáticamente un perfil basándose en un único estado de alarma.

Preparar capacidad para diez medidores configurables.

No asignar mensajes desconocidos a otro medidor.

Los dispositivos desconocidos o deshabilitados deberán tratarse mediante una política explícita, conservando evidencia cuando corresponda, sin afectar el histórico de los medidores autorizados.

## 10. TRATAMIENTO POR FPORT

FPort 100:

- Decodificar utilizando los perfiles existentes.
- Conservar lectura actual, lectura histórica y deltas.
- No reconstruir todavía el histórico definitivo.

FPort 101:

- Conservar el paquete original.
- Identificarlo como mensaje de configuración pendiente de interpretación.

FPort 103:

- Conservar el paquete original.
- Identificarlo como mensaje de alarma pendiente de validación.

Otros FPort:

- Clasificar como no soportados.
- Conservar evidencia.
- No interpretar como consumo cero.

No enviar downlinks.

## 11. INTERFAZ DE ALMACENAMIENTO

Crear una interfaz desacoplada para entregar los mensajes recibidos a la futura capa de persistencia.

Preparar un almacenamiento temporal local limitado y configurable, exclusivamente como mecanismo de captura y validación de esta fase.

Puede utilizarse un archivo JSONL con rotación y permisos restringidos.

Requisitos:

- Conservar payload original.
- Conservar identificación del dispositivo.
- Conservar timestamps.
- Conservar resultado decodificado.
- Conservar advertencias.
- Conservar mensajes no soportados.
- Establecer límite de tamaño.
- Establecer política de rotación.
- Registrar fallos de escritura.
- No perder mensajes silenciosamente.
- Evitar exposición de tokens sensibles.

No implementar todavía la base de datos SQLite definitiva.

La persistencia transaccional y reconstrucción histórica corresponden a FASE 03.

Documentar las limitaciones del almacenamiento temporal frente a reinicios, pérdida de energía o saturación de disco.

## 12. DUPLICADOS Y PÉRDIDA DE INFORMACIÓN

No utilizar únicamente f_cnt como identificador global.

Preparar una identificación de mensajes basada en:

- Application ID.
- DevEUI.
- Identificador de sesión, cuando exista.
- Frame counter.
- FPort.
- Hash del payload.

Conservar el registro original.

No implementar todavía la deduplicación definitiva de lecturas históricas.

TTN MQTT utiliza QoS 0.

No prometer recuperación automática de todos los mensajes perdidos durante desconexiones.

Registrar los intervalos de desconexión y los posibles descartes por saturación de cola.

La recuperación posterior mediante deltas históricos dependerá de la configuración y validación del medidor.

## 13. INDICADORES DE DIAGNÓSTICO

Implementar indicadores consultables desde el propio servicio o su herramienta de diagnóstico:

- Estado MQTT.
- Última conexión exitosa.
- Última desconexión.
- Número de reconexiones.
- Mensajes recibidos.
- Mensajes válidos.
- Mensajes inválidos.
- Mensajes de medidores desconocidos.
- Mensajes de medidores deshabilitados.
- Mensajes por FPort.
- Errores de decodificación.
- Errores de almacenamiento.
- Mensajes descartados.
- Ocupación de la cola.
- Última recepción por medidor.
- Último RSSI y SNR disponibles.

No implementar dashboard ni API REST en esta fase.

## 14. SEGURIDAD Y TARIFAS PRIVADAS

Mantener vigentes todos los requisitos incorporados durante FASE 01A.

En particular:

- Las tarifas reales se administrarán exclusivamente mediante YAML privado.
- Solamente PYP tendrá autorización de escritura.
- El servicio de facturación tendrá lectura restringida.
- Ningún cliente podrá modificar tarifas.
- Los archivos reales permanecerán fuera de Git.
- No sobrescribir configuraciones privadas mediante actualizaciones.
- Cada liquidación conservará una copia inmutable de las tarifas aplicadas.
- No implementar todavía el motor de facturación.

Verificar las exclusiones de Git para archivos de credenciales, configuraciones privadas, logs y capturas MQTT.

## 15. PRUEBAS UNITARIAS Y DE INTEGRACIÓN

Conservar las 24 pruebas existentes.

Agregar pruebas para:

1. Configuración MQTT válida.
2. Configuración MQTT inválida.
3. Variable TTN_API_KEY ausente.
4. Protección de secretos en logs.
5. Configuración TLS segura.
6. Construcción correcta del tópico.
7. Suscripción automática.
8. Reconexión.
9. Recuperación de suscripciones.
10. Recepción del fixture real.
11. JSON inválido.
12. Mensaje excesivamente grande.
13. ApplicationUp inválido.
14. FPort 100 válido.
15. FPort 101 conservado.
16. FPort 103 conservado.
17. FPort no soportado.
18. Medidor desconocido.
19. Medidor deshabilitado.
20. Independencia entre diez medidores.
21. Sesiones diferentes con el mismo frame counter.
22. Saturación de cola.
23. Errores de almacenamiento.
24. Rotación de archivos temporales.
25. Cierre controlado del servicio.
26. Indicadores de diagnóstico.
27. Exclusión de credenciales en Git.

Utilizar mocks y fixtures para las pruebas offline.

Cuando sea posible, utilizar un broker MQTT de laboratorio local para comprobar conexiones y reconexiones reales, sin modificar otros servicios instalados.

Diferenciar claramente pruebas unitarias, pruebas simuladas y pruebas de integración reales.

Ejecutar toda la batería en Python 3.10.6 y Python 3.12.1.

## 16. PRUEBA REAL CON TTN

Preparar un comando de ejecución de laboratorio que permita iniciar el receptor desde el PC.

No obtener ni inventar credenciales.

No crear claves de TTN automáticamente.

Si TTN_API_KEY no está configurada, finalizar la implementación offline y reportar la prueba real como pendiente.

Si existe una credencial previamente suministrada por el administrador y autorizada para esta aplicación, realizar únicamente una prueba de suscripción y recepción.

No enviar downlinks.

No modificar dispositivos.

No generar tráfico artificial en producción.

La prueba real deberá demostrar, cuando existan paquetes:

- Conexión TLS.
- Suscripción correcta.
- Recepción de un uplink real.
- Identificación del DevEUI.
- Decodificación.
- Captura local.
- Conservación de datos originales.

No afirmar que se recibió un paquete real si solamente se utilizó el fixture.

## 17. DOCUMENTACIÓN

Crear:

- FASE_02.md
- docs/integracion_mqtt_ttn.md
- config/mqtt.example.yml

Actualizar:

- README.md
- pyproject.toml
- .gitignore
- docs/arquitectura.md
- docs/bitacora/bitacora_maestra.md

La bitácora deberá incluir íntegramente este prompt, comandos, código relevante, pruebas, resultados, errores, correcciones y evidencias.

No crear bitácoras paralelas.

## 18. RESTRICCIONES

- No inventar resultados.
- No modificar RAK.
- No modificar TTN.
- No modificar el JavaScript existente.
- No enviar downlinks.
- No intervenir la Raspberry Pi.
- No implementar SQLite definitiva.
- No reconstruir todavía históricos definitivos.
- No implementar API REST.
- No implementar dashboard.
- No implementar facturación.
- No publicar secretos.
- No utilizar force push.
- No realizar commit ni push de FASE 02.
- No iniciar FASE 03.

Todo el desarrollo se realiza desde el PC.

La Raspberry Pi únicamente realizará git pull cuando se autorice el despliegue.

## 19. CRITERIOS DE ACEPTACIÓN

- Cierre Git de las fases anteriores correctamente verificado.
- Cliente MQTT implementado.
- Configuración TLS segura.
- Credenciales privadas.
- Recepción y normalización desacopladas.
- Compatibilidad con diez medidores.
- Manejo de mensajes inválidos.
- Conservación de todos los FPort.
- Reconexión implementada y probada.
- Captura temporal controlada.
- Indicadores de diagnóstico.
- Pruebas ejecutadas satisfactoriamente.
- Limitaciones de QoS 0 documentadas.
- Bitácora actualizada.
- Software RAK y TTN intactos.

La validación real con TTN deberá identificarse como aprobada o pendiente, independientemente del resultado de las pruebas offline.

## 20. FORMATO DE ENTREGA

Presentar:

1. Resumen ejecutivo.
2. Auditoría de FASE 01 y FASE 01A.
3. Cierre Git y hashes.
4. Rama actual.
5. Arquitectura MQTT implementada.
6. Árbol de archivos.
7. Dependencias y versiones.
8. Configuración YAML.
9. Procesamiento de mensajes.
10. Reconexión y tratamiento de errores.
11. Indicadores de diagnóstico.
12. Resultados de pruebas por versión de Python.
13. Evidencias de integración.
14. Estado de la prueba real TTN.
15. Seguridad y exclusiones.
16. Riesgos y limitaciones.
17. Cumplimiento individual de criterios de aceptación.
18. Estado final de Git.
19. Actualización de la bitácora maestra.
20. Dictamen final: APROBADA, APROBADA CON OBSERVACIONES o BLOQUEADA.

Detenerse al finalizar FASE 02. No iniciar FASE 03 sin autorización.
