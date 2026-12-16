# SAMEE-WATER — FASE 02A: Validación real de recepción MQTT

## ROL

Actúa como arquitecto senior de software IoT, especialista en Python, MQTT TLS, LoRaWAN, TTN, seguridad, Raspberry Pi y sistemas industriales de telemedición.

## CONTEXTO

Directorio oficial:

D:\promate\raspberry\SAMEE-WATER

Repositorio:

https://github.com/pyptec/SAMEE-WATER.git

Rama actual:

feature/fase02-mqtt-ttn

Commit de referencia:

ace3dc9bcd5c3a3f5f0a943c69243a131a13e76c

La FASE 02 fue aprobada con observaciones para evaluación offline, con 34 pruebas satisfactorias en Python 3.10.6 y 3.12.1.

La conexión real con TTN, TLS y la reconexión siguen pendientes.

## TAREA

### 1. Auditoría inicial

Leer AGENTS.md, prompt.md, codexrules.md, FASE_02.md, documentación MQTT, arquitectura, bitácora maestra y código implementado.

Verificar el estado Git y ejecutar nuevamente las 34 pruebas existentes.

### 2. Configuración privada

Preparar los archivos reales de configuración dentro de config/private/, excluidos de Git.

Utilizar los siguientes parámetros:

- Host: nam1.cloud.thethings.network
- Puerto: 8883
- MQTT: 3.1.1
- TLS: obligatorio, con validación de certificado y hostname.
- Application ID: medidor-agua-jp
- Usuario: medidor-agua-jp@ttn
- Tópico: v3/medidor-agua-jp@ttn/devices/+/up
- QoS: 0
- Variable de entorno: TTN_API_KEY

Configurar diez posiciones independientes para medidores.

Habilitar inicialmente únicamente el medidor:

- ID interno: 1.
- Device ID: calle3sur-103-nuevo.
- DevEUI: 8C83FC0500935731.
- Modelo: QALCOSONIC_W1.
- Perfil provisional: LEGACY_TTN.
- FPort principal: 100.
- Intervalo histórico: null, pendiente de confirmación.

Mantener los otros nueve medidores deshabilitados.

Verificar que las configuraciones privadas y capturas no puedan publicarse accidentalmente en Git.

### 3. Credenciales

Comprobar exclusivamente si TTN_API_KEY está disponible.

Nunca imprimir, registrar, copiar a la bitácora ni publicar su contenido.

Si la variable no está disponible, entregar al usuario los comandos exactos para configurarla y ejecutar el receptor desde PowerShell.

No inventar credenciales.

### 4. Prueba real

Cuando exista una credencial autorizada, ejecutar el receptor MQTT desde el PC.

Verificar mediante evidencias reales:

- Conexión TCP y TLS.
- Autenticación MQTT.
- Confirmación CONNACK.
- Suscripción y confirmación SUBACK.
- Recepción de mensajes reales.
- Identificación por DevEUI.
- Decodificación FPort 100.
- Conservación del payload original.
- Captura JSONL.
- Indicadores de diagnóstico.

Preparar un comando de ejecución continua y otro de prueba con tiempo máximo configurable.

Si durante la prueba no llega ningún uplink, informar conexión y suscripción exitosas, pero recepción pendiente.

No utilizar fixtures como evidencia de recepción real.

### 5. Reconexión

Comprobar la desconexión y reconexión controlada del cliente MQTT sin interrumpir el gateway RAK ni modificar la red de producción.

Verificar recuperación de suscripciones y registro de los intervalos de desconexión.

Si no puede ejecutarse una prueba real de reconexión, documentarla como pendiente.

### 6. Validación de datos

Comparar los paquetes reales recibidos con el contenido disponible en TTN.

Registrar:

- Fecha y hora de medición.
- Fecha y hora de recepción.
- Volumen acumulado en litros.
- Volumen histórico.
- Deltas originales.
- FPort.
- Frame counter.
- RSSI y SNR.
- Estado original.
- Perfil de protocolo.
- Advertencias.

Conservar FPort 101 y 103 si aparecen.

No asumir el intervalo histórico ni validar físicamente las alarmas sin evidencia.

### 7. Protección de información

Verificar los permisos efectivos de los archivos privados y las capturas en Windows.

Mantener la configuración económica exclusivamente mediante YAML privado administrado por PYP.

No implementar todavía tarifas ni facturación.

### 8. Documentación

Crear FASE_02A.md.

Actualizar la documentación MQTT y la bitácora maestra acumulativa.

Incorporar íntegramente este prompt, comandos, código relevante, resultados de pruebas, evidencias reales y limitaciones.

No crear bitácoras paralelas.

## RESTRICCIONES

- No inventar resultados.
- No modificar RAK ni /opt/ttn-gateway.
- No modificar el JavaScript de TTN.
- No modificar dispositivos LoRaWAN.
- No enviar downlinks.
- No intervenir la Raspberry Pi.
- No implementar SQLite.
- No implementar API ni dashboard.
- No implementar facturación.
- No realizar commit ni push.
- No iniciar FASE 03.

## CRITERIOS DE ACEPTACIÓN

- Pruebas anteriores conservadas y ejecutadas.
- Configuración privada válida.
- Credenciales protegidas.
- Conexión TLS real demostrada.
- Suscripción MQTT real confirmada.
- Recepción de al menos un uplink real del Axioma.
- Captura local verificada.
- Reconexión real comprobada o identificada como pendiente.
- Bitácora actualizada.
- RAK, TTN y Raspberry intactos.

## FORMATO DE ENTREGA

1. Diagnóstico inicial.
2. Configuración utilizada sin secretos.
3. Comando exacto de ejecución del receptor.
4. Resultado de conexión y suscripción.
5. Mensajes reales recibidos.
6. Comparación de datos.
7. Resultado de reconexión.
8. Capturas generadas.
9. Resultados de pruebas.
10. Archivos modificados.
11. Estado Git.
12. Cumplimiento de criterios de aceptación.
13. Riesgos y pendientes.
14. Dictamen final de FASE 02A.

Detenerse antes de iniciar FASE 03 y esperar autorización expresa.