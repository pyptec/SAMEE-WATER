# SAMEE-WATER

Plataforma local de telemedición y liquidación de agua en desarrollo. Incluye decodificación offline y receptor MQTT de laboratorio; la recepción real requiere configuración y validación. El desarrollo se realiza en `D:\promate\raspberry\SAMEE-WATER`, en el PC. La Raspberry actualizará el código mediante `git pull` una vez desplegado.

La meta inicial es administrar hasta diez medidores configurables, con históricos y liquidaciones individuales. Consulte [arquitectura](docs/arquitectura.md) y [bitácora maestra](docs/bitacora/bitacora_maestra.md).

## Entorno y prueba offline

Objetivo de despliegue: Python 3.11 en Raspberry Pi OS; requiere validación en el dispositivo. El esqueleto admite Python 3.10 o posterior, sin dependencias de ejecución en esta fase. En Windows, desde la raíz:

```powershell
py -3.12 -m venv .venv
$env:PYTHONPATH = "src"
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

`.env.example` contiene únicamente nombres y valores no secretos; las credenciales se suministrarán mediante variables de entorno. La conexión MQTT solo se inicia al ejecutar explícitamente el receptor.

## Fase 01: decoder offline

`samee_water.decoders.axioma_w1` ofrece `decode(bytes, f_port)` y `decode_base64(texto, f_port)`; `samee_water.decoders.ttn.normalize` acepta ApplicationUp directo o envuelto en `data`. Los resultados conservan payload, timestamps y advertencias. Consulte [protocolo y discrepancia de alarmas](docs/protocolo_axioma_w1.md) antes de usar cualquier resultado. Todavía no se implementa ingesta, persistencia ni liquidación.

## Fase 01A: perfiles y configuración

PyYAML se usa con `SafeLoader` estricto para validar `config/medidores.example.yml`, con diez posiciones sintéticas y deshabilitadas. Instale dependencias en el entorno local con `python -m pip install -e .`. La configuración real es privada; `config/private/` está ignorado. Cada medidor selecciona explícitamente un perfil al invocar el decoder o normalizador; el perfil legado por omisión conserva el comportamiento de FASE 01. Un intervalo `null` indica no confirmado. Los perfiles no están validados físicamente. Consulte [protocolo](docs/protocolo_axioma_w1.md).

## Fase 02: receptor MQTT

Consulte [integración MQTT y prueba de laboratorio](docs/integracion_mqtt_ttn.md). Se usan archivos privados y una clave por entorno; no se ha validado una conexión real a TTN.

## Fase 02B: laboratorio Raspberry

Véase [preparación y diagnóstico en Raspberry Pi](docs/instalacion_raspberry.md). El servicio es una propuesta sin instalar y requiere prueba manual y autorización.
