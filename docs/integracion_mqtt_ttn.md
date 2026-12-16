# Recepción MQTT de laboratorio — FASE 02

Una sola conexión MQTT 3.1.1 con Paho 2.1.0; TLS usando el almacén de CA del sistema, verificación de host obligatoria y mínimo TLS 1.2. Callback API VERSION2, reconexión exponencial configurada en Paho y suscripción QoS 0 en cada conexión; el estado solo pasa a conectado tras SUBACK. [Referencia oficial TTN](https://www.thethingsindustries.com/docs/integrations/other-integrations/mqtt/) y [API Paho](https://eclipse.dev/paho/files/paho.mqtt.python/html/client.html). La distribución Paho 2.1.0 declara Python >=3.7; se probó aquí en 3.10 y 3.12, no en 3.11 ni ARM.

Copiar `config/mqtt.example.yml` y `config/medidores.example.yml` a `config/private/`, completar el endpoint, aplicación, usuario y medidores autorizados. El ejemplo usa dominio inválido y diez medidores sintéticos deshabilitados. La clave solo se suministra como variable del entorno cuya denominación está en `password_env`. Nunca colocarla en YAML, argumentos, logs o Git.

```powershell
$env:TTN_API_KEY = '<clave suministrada por administrador>'
$env:PYTHONPATH = 'src'
.\.venv\Scripts\python.exe -m samee_water.ingestion --mqtt config/private/mqtt.yml --meters config/private/medidores.yml
```

El proceso se detiene con Ctrl+C y muestra un snapshot de diagnóstico; programáticamente `Receiver.snapshot()` informa estado, última conexión/desconexión, hasta 100 intervalos cerrados, reconexiones, cantidad de mensajes, clasificaciones, errores, descartes, FPorts, cola y última recepción/RSSI/SNR de medidores conocidos. Las alarmas son provisionales. No se implementan downlinks.

El callback añade hora UTC y bytes a una cola acotada; el worker valida tópico, tamaño, JSON, identidad y DevEUI. FPort 100 usa el perfil configurado; 101, 103 y otros se conservan sin decodificar. Desconocidos y deshabilitados se clasifican por separado. La identidad conservada incluye aplicación, DevEUI, sesión opaca, contador, FPort y SHA-256 del payload; no es deduplicación. El registro contiene el JSON MQTT original en Base64, y puede contener identificadores y datos personales: proteger como dato privado. Las señales de credenciales en payload se rechazan sin guardar bytes originales; mensajes excesivos y cola llena se descartan con contador y log, no se promete preservación de mensajes rechazados.

`JsonlSink` limita el tamaño de cada archivo y rota un número configurable; la rotación elimina el archivo más antiguo y advierte mediante logging. Se solicita modo 0600 en archivos nuevos y 0700 en directorios nuevos en POSIX; Windows depende de ACL heredadas, que deben revisarse antes de usar datos reales. Los directorios preexistentes conservan sus permisos. No hay fsync ni transacciones: apagón, caída del proceso, cola en RAM, disco lleno, límites y rotación pueden perder datos; errores de escritura y descartes se cuentan y registran sin imprimir secretos. Configurar captura en una ubicación privada y no compartida.

QoS 0 no ofrece recuperación garantizada tras desconexión, reinicio ni saturación. No reconstruir datos con deltas sin validar configuración, firmware y semántica. La captura no sustituye el futuro almacenamiento transaccional. Sin credencial autorizada, no iniciar una conexión de producción. La prueba real TTN y broker local permanecen pendientes hasta disponer de entorno y autorización verificables.

## FASE 02A: ejecución con tiempo limitado

La configuración privada local está preparada para `nam1.cloud.thethings.network:8883`, aplicación `medidor-agua-jp`, TLS y QoS 0. El medidor 1 usa el DevEUI indicado y el perfil provisional `LEGACY_TTN`; nueve posiciones son marcadores sintéticos deshabilitados. `name` conserva el Device ID de referencia, pero la autorización y selección se basan en DevEUI y el tópico valida que Device ID coincida con el mensaje. No cargar la API key en archivos ni en la bitácora.

En PowerShell desde la raíz del proyecto, ingresar la clave autorizada sin mostrarla:

```powershell
$claveSegura = Read-Host 'API Key TTN' -AsSecureString
$env:TTN_API_KEY = [System.Net.NetworkCredential]::new('', $claveSegura).Password
$env:PYTHONPATH = 'src'
.\.venv\Scripts\python.exe -m samee_water.ingestion --mqtt config/private/mqtt.yml --meters config/private/medidores.yml --duration-seconds 300
```

Omitir `--duration-seconds 300` para ejecutar continuamente y detener con Ctrl+C. Al terminar, ejecutar `Remove-Item Env:TTN_API_KEY` y eliminar la variable local `$claveSegura`. El estado de autenticación y suscripción se consulta en el resumen de diagnóstico al finalizar; una prueba sin uplinks no verifica recepción. La demora máxima es configurable y debe ser un número finito positivo.

`icacls` detectó herencia amplia en config/private y captures. Se deshabilitó esa herencia y se otorgó acceso al propietario del workspace, la identidad de ejecución, SYSTEM y Administradores. Las ACL de los dos YAML y de un archivo temporal nuevo heredado desde captures reflejaron esas cuatro identidades; el archivo de prueba se eliminó y no contiene datos reales. No se ha comprobado el acceso efectivo usando la sesión interactiva del usuario ni la ACL de una captura real. Antes de procesar datos reales verificar con el administrador la identidad autorizada y los permisos efectivos; cualquier administrador de Windows puede acceder. El entorno del proceso de Codex puede no ser el mismo de la sesión PowerShell del usuario: definir la variable en la misma sesión que ejecuta el receptor.

La clave no estaba disponible en el entorno examinado; CONNACK, SUBACK, recepción real y reconexión real quedan pendientes. Los tests con fixtures no son evidencia de tráfico real.

## FASE 02B: diagnóstico

El proceso informa inicio, CONNACK/SUBACK, desconexiones, lecturas, capturas y resumen cada 60 segundos; `--status-interval-seconds` ajusta el intervalo. `--preflight` comprueba DNS, TCP y TLS sin transmitir credenciales; el fallo del callback asíncrono por sí solo no identifica cuál de las tres etapas falló. Consulte [preparación revisable de Raspberry](instalacion_raspberry.md). Los logs muestran identificadores y volúmenes; proteja el journal.

## Candidata FASE 02B

Los registros son JSON con timestamps UTC y resumen periódico; la captura nueva guarda separadamente tiempos MQTT local, TTN, medidor y gateway disponibles. El administrador informa TLS 1.3 desde Raspberry y un desfase creciente de rxpk.time; no se ha comprobado conexión MQTT ni causa del desfase. Consulte instalación, capacidad, separación de evidencias y reversión en [instalación Raspberry](instalacion_raspberry.md).

## FASE 02C: evidencia comunicada

El administrador informa TLS_OK, CONNACK y SUBACK reales aceptados el 16-12-2026 20:34:32 UTC tras reemplazar una clave rechazada. No se recibió aún un uplink mediante SAMEE-WATER. La transmisión de seis horas es provisional y no determina el intervalo de deltas. La captura de laboratorio pasa a 24 horas iniciales y al menos 48 horas de estabilidad, con resumen de servicio de 300 segundos mediante drop-in revisable. Véase [procedimiento 02C](instalacion_raspberry.md#fase-02c-operación-continua-de-laboratorio).
