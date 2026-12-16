# SAMEE-WATER

Inicialización de una plataforma local de telemedición y liquidación de agua. Esta fase solo proporciona estructura y documentación; no recibe ni procesa mediciones. El desarrollo se realiza en `D:\promate\raspberry\SAMEE-WATER`, en el PC. La Raspberry actualizará el código mediante `git pull` una vez desplegado.

La meta inicial es administrar hasta diez medidores configurables, con históricos y liquidaciones individuales. Consulte [arquitectura](docs/arquitectura.md) y [bitácora maestra](docs/bitacora/bitacora_maestra.md).

## Entorno y prueba offline

Objetivo de despliegue: Python 3.11 en Raspberry Pi OS; requiere validación en el dispositivo. El esqueleto admite Python 3.10 o posterior, sin dependencias de ejecución en esta fase. En Windows, desde la raíz:

```powershell
py -3.12 -m venv .venv
$env:PYTHONPATH = "src"
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

`.env.example` contiene únicamente nombres y valores no secretos; las credenciales se suministrarán mediante variables de entorno. No hay conexión MQTT ni servicios en esta fase.
