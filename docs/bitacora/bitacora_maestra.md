# Bitácora maestra SAMEE-WATER

## Preparación documental — 2026-12-16
Repositorio remoto indicado por el usuario: https://github.com/pyptec/SAMEE-WATER.git. Se entregan instrucciones iniciales, prompt fase 00 y fixture minimizado de un uplink real aportado por el usuario. En el entorno de preparación se ejecutó una comprobación Python con base64 y struct: longitud 47; campos (1797432993, 16, 341, 1797375600, 341). No se ejecutaron pruebas del repositorio, conexión MQTT, despliegue ni Git remoto. Pendiente fase 00 en el PC del usuario.

## Ejecución FASE 00 — 2026-12-16

### Bloqueo anterior y resolución
La primera inspección encontró únicamente `.git`, sin commits ni documentos; `git ls-remote origin` terminó correctamente sin referencias. La fase quedó bloqueada. El usuario informó que suministró y descomprimió SAMEE-WATER-inicio.zip; la nueva inspección confirmó los seis archivos solicitados. El remoto vacío corresponde a un proyecto nuevo, no a un fallo.

### Prompt original íntegro del usuario

# SAMEE-WATER — FASE 00

## ROL

Actúa como arquitecto senior de software IoT, especialista en Python, Raspberry Pi 4, LoRaWAN, MQTT, SQLite y sistemas de telemedición y facturación de agua.

## TAREA

El directorio oficial de desarrollo es:

D:\promate\raspberry\SAMEE-WATER

Repositorio remoto:

[https://github.com/pyptec/SAMEE-WATER.git](https://github.com/pyptec/SAMEE-WATER.git)

Lee íntegramente los archivos AGENTS.md, prompt.md, codexrules.md, FASE_00.md y la bitácora maestra.

Verifica el entorno de desarrollo y ejecuta exclusivamente la FASE 00.

El sistema deberá administrar inicialmente diez medidores Axioma Qalcosonic W1 configurables, con históricos independientes, consultas desde–hasta y generación de liquidaciones individuales de consumo.

## RESTRICCIONES

- No modificar el software original de RAK.
- No modificar la configuración de TTN.
- No modificar el decodificador JavaScript existente.
- No inventar resultados ni evidencias.
- Ejecutar realmente todas las pruebas.
- No realizar commit ni push sin autorización.
- Todo el desarrollo debe realizarse desde el PC.
- La Raspberry Pi únicamente realizará git pull para actualizar el código.
- Mantener una única bitácora maestra acumulativa, incluyendo el prompt completo y las evidencias de ejecución.

## FORMATO DE ENTREGA

Presentar:

1. Diagnóstico inicial.
2. Arquitectura implementada.
3. árbol de directorios.
4. Archivos creados y modificados.
5. Comandos ejecutados.
6. Resultados reales de las pruebas.
7. Estado de Git.
8. Riesgos y pendientes.
9. Cumplimiento de los criterios de aceptación.

Finalizar la FASE 00 sin iniciar la FASE 01 hasta recibir autorización.

### Prompt íntegro de reanudación del usuario

# SAMEE-WATER — REANUDACIÓN FASE 00

## ROL

Actúa como arquitecto senior de software IoT, especialista en Python, Raspberry Pi, LoRaWAN, MQTT, SQLite y sistemas de telemedición y liquidación de consumo de agua.

## CONTEXTO

La ejecución anterior de la FASE 00 quedó bloqueada porque el repositorio local únicamente contenía el directorio .git.

Los documentos iniciales del proyecto ya fueron suministrados mediante el paquete SAMEE-WATER-inicio.zip y descomprimidos en el directorio oficial:

D:\promate\raspberry\SAMEE-WATER

Repositorio remoto:

[https://github.com/pyptec/SAMEE-WATER.git](https://github.com/pyptec/SAMEE-WATER.git)

El repositorio remoto está vacío porque se trata de un proyecto nuevo. Esto no constituye un error ni un bloqueo.

## TAREA

1. Verificar nuevamente el directorio oficial.
2. Confirmar la existencia de:
   - AGENTS.md
   - prompt.md
   - codexrules.md
   - FASE_00.md
   - docs/bitacora/bitacora_maestra.md
   - tests/fixtures/axioma_uplink.json
3. Leer íntegramente dichos documentos.
4. Revisar y corregir referencias a rutas anteriores del proyecto, conservando el directorio oficial indicado.
5. Evaluar la compatibilidad de Python 3.10.6 y Python 3.12.1 con la arquitectura propuesta.
6. Ejecutar exclusivamente la FASE 00.
7. Crear la estructura inicial, entorno virtual, configuración, documentación y pruebas correspondientes.
8. Conservar el fixture del medidor Axioma como evidencia de datos reales.
9. Actualizar la bitácora maestra incluyendo el bloqueo anterior, su resolución, el prompt completo y las evidencias de ejecución.

## REGLAS OBLIGATORIAS

- No inventar resultados.
- Toda evidencia debe proceder de ejecutar realmente los comandos o pruebas.
- No modificar el software original de RAK.
- No modificar TTN ni el decodificador JavaScript existente.
- No afectar otros proyectos del directorio raspberry.
- No incluir credenciales o secretos en Git.
- No realizar commit ni push sin autorización expresa.
- Todo el desarrollo se realiza desde el PC.
- La Raspberry Pi únicamente realizará git pull para actualizar el proyecto una vez desplegado.
- Mantener una única bitácora maestra acumulativa.
- No iniciar la FASE 01.

## FORMATO DE ENTREGA

Presentar:

1. Resolución del bloqueo anterior.
2. Diagnóstico actualizado.
3. Arquitectura implementada.
4. árbol de directorios.
5. Archivos creados y modificados.
6. Entorno virtual y versión de Python seleccionada.
7. Comandos realmente ejecutados.
8. Resultados de las pruebas.
9. Estado de Git.
10. Cumplimiento individual de los criterios de aceptación de la FASE 00.
11. Riesgos, limitaciones y pendientes.
12. Confirmación de actualización de la bitácora maestra.

Finalizar con un dictamen de la FASE 00: APROBADA, APROBADA CON OBSERVACIONES o BLOQUEADA, sustentado exclusivamente en evidencias reales.

Detenerse antes de iniciar la FASE 01.

### Prompt íntegro FASE_00.md

# Prompt de ejecución — Fase 00

## Rol
Arquitecto de software IoT y responsable de inicialización del repositorio SAMEE-WATER.

## Tarea
Lee AGENTS.md, prompt.md, codexrules.md y la bitácora. Inspecciona el directorio actual, Git remoto, rama, archivos existentes y versiones de Python/Git. Confirma que estás en SAMEE-WATER y no en el proyecto RAK. Ejecuta exclusivamente fase 00.

1. Crea o completa README.md, .gitignore, .env.example, pyproject.toml con configuración mínima compatible con Python 3.11 (sin instalar dependencias globales). No sobrescribas documentación entregada.
2. Organiza esqueleto modular `src/samee_water/` con módulos config, decoders, ingestion, storage, api, billing y reports; `tests/`, `config/`, `dashboard/`, `systemd/`, `docs/`. Usa paquetes Python válidos y no implementes funcionalidades de fases futuras.
3. Documenta arquitectura, flujo TTN, modelo lógico de datos y decisiones pendientes en `docs/arquitectura.md`. Define estrategia de calidad, privacidad, deduplicación, seguridad y respaldo. Mantén el fixture real entregado intacto.
4. Crea una prueba mínima de importación y ejecuta pruebas en entorno virtual local si es posible. Reporta cualquier bloqueo real. No declares validación del decoder hasta fase 01.
5. Verifica git status y que no se incluyan secretos o artefactos temporales. No hagas commit, push, despliegue ni conexiones MQTT reales.
6. Agrega a `docs/bitacora/bitacora_maestra.md` el texto íntegro de este prompt, comandos y salidas reales, archivos creados y pruebas, riesgos y pendientes.

## Criterios de aceptación
Repositorio correcto, estructura importable, documentación coherente, fixture preservado, secretos excluidos, prueba ejecutada o bloqueo explicado y bitácora actualizada. No modificar RAK ni TTN. No iniciar fase 01.

## Formato de respuesta
Resumen, árbol de archivos, entorno detectado, resultados de pruebas reales, estado Git, pendientes y recomendación de aprobación. Detente al finalizar.

### Evidencias y comandos ejecutados

- `Get-ChildItem -Force`, `rg --files --hidden -g '!.git/**'`, `git status --short --branch`, `git remote -v`: seis archivos suministrados presentes; `main` sin commits; remoto origin coincide con el indicado; archivos sin seguimiento.
- Lectura íntegra con `Get-Content -Raw -Encoding UTF8` de AGENTS.md, prompt.md, codexrules.md, FASE_00.md, bitácora y fixture.
- `py -0p`: Python 3.12 de Miniconda registrado; `python --version`: 3.10.6; `git --version`: 2.46.0.windows.1. El lanzador reportó 3.12.1. Python 3.11 no figura en el listado del lanzador; no se ha verificado en Raspberry.
- `rg -n -i 'D:\\|/opt/|raspberry|gateway-lora' ...`: no se identificó ruta de proyecto anterior; `/opt/ttn-gateway` es una restricción que se conserva. README indica el directorio oficial.
- `Get-FileHash -Algorithm SHA256 tests/fixtures/axioma_uplink.json` antes y después: `509D1C8E96E31801D35E23D1E7259F775011397F88F07DEA33C7EECE613C6097` en ambas ocasiones.
- Se creó el esqueleto con script Python estándar y `py -3.12 -m venv .venv`: salida vacía, código 0; sin instalación global.
- `$env:PYTHONPATH='src'; .\.venv\Scripts\python.exe -m unittest discover -s tests -v`: `test_packages_import ... ok`; `Ran 1 test in 0.038s`; `OK`; Python 3.12.1. `tomllib` leyó `requires-python: >=3.10`.
- `$env:PYTHONPATH='src'; python -m unittest discover -s tests -v`: `test_packages_import ... ok`; `Ran 1 test in 0.038s`; `OK`; Python 3.10.6. Son pruebas del esqueleto, no de las futuras dependencias o del decoder.
- `git check-ignore -v .venv/Scripts/python.exe .env example.db example.sqlite-wal`: las cuatro rutas quedaron cubiertas por reglas de `.gitignore`.
- `git status --short --untracked-files=all`: todos los archivos del proyecto están sin seguimiento; sin commits. No se ejecutaron conexiones MQTT, despliegue, commit ni push.

### Archivos y pendientes

Creados: README.md, .gitignore, .env.example, pyproject.toml, docs/arquitectura.md, siete paquetes y paquete raíz en src/samee_water, tests/test_imports.py, README de config, dashboard y systemd. Modificada: esta bitácora. Fixture y demás documentos entregados conservados. `.venv` es local e ignorado.

La compatibilidad de las dependencias futuras y Python 3.11 en Raspberry no se ha ensayado. Pendientes por sus fases: decoder y semántica de deltas y alarmas, relojes, deduplicación, persistencia, seguridad, tarifas y política Decimal, prueba de restauración y despliegue. El reloj del gateway del fixture requiere revisión. No se inició FASE 01.

Se detectó y corrigió una conversión de caracteres de PowerShell al generar documentación; se comprobó que no quedan signos de interrogación de sustitución en los cuatro archivos afectados. Se volvió a ejecutar la prueba del entorno virtual tras la corrección.

## Revisión de cierre de FASE 00

Se revisaron los archivos candidatos, incluido el fixture: contiene identificadores de dispositivo, aplicación y gateway y datos de medición, sin credenciales ni tokens evidentes; se conservó intacto. SHA-256: `509D1C8E96E31801D35E23D1E7259F775011397F88F07DEA33C7EECE613C6097`. Búsqueda `rg` de patrones habituales de secretos: solo referencias documentales y variable vacía. `.env.example` no contiene claves. Se corrigió un carácter dañado en su comentario.

`git check-ignore -v .venv/Scripts/python.exe .env example.db example.sqlite-wal` confirmó exclusiones. Se repitió `unittest discover -s tests -v` con PYTHONPATH=src: Python 3.12.1, 1 prueba OK en 0.010 s; Python 3.10.6, 1 prueba OK en 0.008 s. `git ls-remote --heads origin` no devolvió ramas. El usuario autorizó expresamente el commit y push de cierre de FASE 00.

## FASE 01: cierre previo, prompt y evidencias

FASE 00: `git add`, `git diff --cached --check` y `git commit -m "Initialize SAMEE-WATER phase 00"`; `git push -u origin main` terminó con código 0. `git rev-parse HEAD` y `git ls-remote origin refs/heads/main` devolvieron `cd2877a6322f13c7099b03f9dd7e94af9e6edb31`. Creada rama `feature/fase01-axioma-decoder`. El primer intento de `git add` fue denegado por protección de .git; se repitió con acceso autorizado.

### Prompt completo de FASE 01

# SAMEE-WATER — FASE 01: Decodificación y validación del Axioma Qalcosonic W1

## ROL

Actúa como arquitecto senior de software IoT e ingeniero especialista en:

- Python.
- LoRaWAN.
- Protocolos binarios.
- The Things Network (TTN).
- Medidores ultrasónicos Axioma Qalcosonic W1.
- Metrología y telemedición de agua.
- Validación de datos.
- Pruebas unitarias.
- Trazabilidad de información destinada a liquidación de consumos.

## 1. CONTEXTO

Proyecto SAMEE-WATER de PYP Tecnología Electrónica S.A.S.

Directorio oficial:

D:\promate\raspberry\SAMEE-WATER

Repositorio remoto:

https://github.com/pyptec/SAMEE-WATER.git

La FASE 00 fue aprobada con observaciones.

La estructura inicial es importable en Python 3.10.6 y Python 3.12.1. Sigue pendiente la validación de Python 3.11 en Raspberry Pi OS.

El sistema deberá administrar inicialmente diez medidores configurables, con almacenamiento histórico independiente y generación posterior de liquidaciones de consumo similares a la estructura de facturación de la EAAB.

## 2. LECTURA OBLIGATORIA

Antes de modificar archivos, leer íntegramente:

- AGENTS.md
- prompt.md
- codexrules.md
- FASE_00.md
- docs/arquitectura.md
- docs/bitacora/bitacora_maestra.md
- tests/fixtures/axioma_uplink.json
- pyproject.toml

Inspeccionar la estructura existente y respetar las decisiones aprobadas en la FASE 00.

## 3. CIERRE Y PUBLICACIÓN DE LA FASE 00

Se autoriza exclusivamente el commit y push correspondiente al cierre de la FASE 00.

Antes de publicar:

1. Revisar todos los archivos que se incluirán.
2. Confirmar que no existan credenciales, claves MQTT, API Keys, AppKeys ni secretos.
3. Verificar las exclusiones de Git.
4. Revisar el fixture para descartar credenciales y tokens sensibles.
5. No modificar silenciosamente la evidencia original. Si requiere sanitización, conservar la evidencia original fuera de Git y documentar los cambios y hashes correspondientes.
6. Ejecutar nuevamente las pruebas de la FASE 00.
7. Registrar las evidencias en la bitácora.
8. Crear el primer commit con un mensaje descriptivo.
9. Publicar la rama main en origin sin utilizar force push.
10. Verificar el hash local y remoto.

Si existe un bloqueo de seguridad o autenticación, documentarlo y no intentar evadirlo.

Una vez publicado el cierre de la FASE 00, crear una rama de desarrollo:

feature/fase01-axioma-decoder

No publicar ni realizar commit de la FASE 01 hasta recibir autorización.

## 4. OBJETIVO DE LA FASE 01

Implementar un decodificador Python independiente para el medidor Axioma Qalcosonic W1, utilizando inicialmente el formato extendido LoRaWAN FPort 100 de 47 bytes.

El decodificador deberá funcionar independientemente de TTN, MQTT, SQLite y cualquier servicio externo.

No modificar el decodificador JavaScript existente en TTN.

## 5. ESTRUCTURA BINARIA

Utilizar como contrato inicial la estructura del JavaScript existente y el fixture suministrado:

| Offset | Bytes | Variable |
|---|---|---|
| 0 | 4 | Timestamp actual UINT32 LE |
| 4 | 1 | Estado del medidor |
| 5 | 4 | Volumen acumulado UINT32 LE |
| 9 | 4 | Timestamp histórico UINT32 LE |
| 13 | 4 | Volumen histórico UINT32 LE |
| 17 | 30 | Quince deltas UINT16 LE |

Longitud total: 47 bytes.

Puerto LoRaWAN: 100.

Contrastar esta estructura con la documentación disponible del fabricante.

Si no es posible acceder a la documentación oficial, identificar explícitamente qué aspectos se han verificado mediante el fixture y cuáles permanecen como supuestos.

## 6. IMPLEMENTACIÓN DEL DECODIFICADOR

Crear:

src/samee_water/decoders/axioma_w1.py

El decodificador deberá:

- Aceptar payload binario.
- Aceptar payload Base64 mediante una función independiente.
- Validar FPort.
- Validar estrictamente la longitud de 47 bytes para el formato soportado.
- Interpretar los campos little endian.
- Conservar volúmenes en litros enteros.
- Generar representación en metros cúbicos.
- Conservar timestamps UNIX.
- Generar fechas ISO 8601 UTC con zona horaria explícita.
- Extraer exactamente quince deltas.
- Conservar el estado original.
- Generar las alarmas conocidas.
- Identificar códigos de estado desconocidos.
- Diferenciar errores de decodificación y advertencias de calidad.
- Incluir versión del decodificador.
- Evitar dependencias externas innecesarias.

Utilizar tipos de datos explícitos y estructuras documentadas.

## 7. VALIDACIÓN DE ALARMAS

Implementar inicialmente las equivalencias utilizadas por el JavaScript suministrado:

- 0x04: LOW_BATTERY.
- 0x08: PERMANENT_ERROR.
- 0x10: DRY_PIPE.
- 0x20: LEAK.
- 0x60: BACKFLOW.
- 0x80: FREEZE.
- 0xA0: BURST.

El nibble superior deberá interpretarse inicialmente como código operativo, no como conjunto de bits independientes.

No considerar automáticamente un código desconocido como estado normal.

Verificar estas equivalencias contra documentación del fabricante cuando esté disponible. Las pruebas sintéticas de estas equivalencias no constituyen validación física del medidor.

## 8. NORMALIZACIÓN DEL MENSAJE TTN

Implementar una función independiente que acepte:

A. El evento completo exportado de la consola TTN, cuyo contenido ApplicationUp se encuentra dentro de data.

B. El formato ApplicationUp directo utilizado por MQTT.

Extraer:

- Application ID.
- Device ID.
- DevEUI.
- JoinEUI, si existe.
- DevAddr, si existe.
- Session Key ID como identificador opaco, si está disponible.
- FPort.
- Frame counter.
- Payload original.
- Payload decodificado.
- Timestamp de medición.
- Timestamp de recepción en TTN.
- Metadatos de todos los gateways receptores.
- Gateway ID.
- Gateway EUI.
- RSSI.
- SNR.
- Frecuencia.
- Spreading Factor.
- Ancho de banda.
- Tiempo en aire.

No exigir metadatos opcionales para poder decodificar una lectura válida.

No realizar conexiones reales a TTN ni MQTT en esta fase.

## 9. VALIDACIÓN CON EL PAQUETE REAL

Utilizar el fixture existente.

DevEUI:

8C83FC0500935731

Device ID:

calle3sur-103-nuevo

Application ID:

medidor-agua-jp

Payload Base64:

oaYiaxBVAQAAcMYha1UBAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA=

Valores de referencia:

- Longitud: 47 bytes.
- FPort: 100.
- Volumen actual: 341 litros.
- Volumen histórico: 341 litros.
- Timestamp actual: 1797432993.
- Timestamp histórico: 1797375600.
- Estado: 0x10.
- Deltas: quince valores de cero.
- Alarma reportada: DRY_PIPE.

Comparar programáticamente los resultados del decodificador Python contra los campos equivalentes del decoded_payload de TTN.

Reportar todas las coincidencias y discrepancias.

## 10. CALIDAD TEMPORAL

El paquete real presenta diferencias entre los timestamps del medidor, TTN y gateway.

Calcular programáticamente:

- Diferencia entre el reloj del medidor y la recepción TTN.
- Diferencia entre el reloj reportado por cada gateway y la recepción TTN.
- Diferencia entre timestamp actual e histórico del medidor.

Conservar todos los timestamps originales.

No corregir automáticamente los relojes.

No utilizar el timestamp del gateway como sustituto automático del timestamp de medición.

Generar advertencias configurables cuando existan inconsistencias temporales.

## 11. DELTAS HISTÓRICOS

En esta fase únicamente extraer y validar los deltas.

No implementar todavía persistencia ni reconstrucción histórica definitiva.

Documentar:

- Dirección cronológica de los deltas.
- Intervalo histórico.
- Unidad de medida.
- Posibles valores reservados.
- Comportamiento ante flujo inverso.
- Comportamiento ante reinicios o desbordamiento del contador.

No asumir que el intervalo es de una hora sin evidencia suficiente.

No utilizar el paquete con deltas cero para demostrar que el orden cronológico o la escala de los incrementos son correctos.

La reconstrucción definitiva queda reservada para la fase correspondiente.

## 12. PRUEBAS UNITARIAS OBLIGATORIAS

Crear pruebas para:

1. Decodificación del paquete real.
2. Comparación contra decoded_payload de TTN.
3. Conversión Base64.
4. Base64 inválido.
5. FPort incorrecto.
6. Payload vacío.
7. Payload truncado.
8. Payload de longitud superior a 47 bytes.
9. Longitud impar inesperada.
10. Conversión UINT16 little endian.
11. Conversión UINT32 little endian.
12. Valores de volumen superiores al límite de enteros con signo de 32 bits.
13. Deltas sintéticos distintos de cero.
14. Alarma de batería baja.
15. Error permanente.
16. Tubería seca.
17. Fuga.
18. Flujo inverso.
19. Congelamiento.
20. Rotura de tubería.
21. Combinaciones de estado conocidas.
22. Código operativo desconocido.
23. Timestamp cero.
24. Timestamp inconsistente.
25. Evento completo TTN.
26. ApplicationUp directo.
27. Ausencia de metadatos opcionales.
28. Múltiples gateways receptores.
29. Mensaje con estructura inválida.
30. Independencia entre dos dispositivos con DevEUI diferentes.

Agregar otras pruebas cuando se identifiquen casos relevantes.

Diferenciar claramente pruebas con datos reales y pruebas sintéticas.

Ejecutar todas las pruebas disponibles con Python 3.12.1 y Python 3.10.6.

No declarar compatibilidad con Python 3.11 si no se ejecutaron pruebas en esa versión.

## 13. DOCUMENTACIÓN

Crear o actualizar:

- FASE_01.md
- docs/protocolo_axioma_w1.md
- README.md
- docs/bitacora/bitacora_maestra.md

La documentación del protocolo deberá contener:

- Mapa de bytes.
- Tipos de datos.
- Unidades.
- Alarmas.
- Validaciones.
- Ejemplo real.
- Referencias técnicas verificadas.
- Aspectos pendientes de confirmación.

Actualizar la bitácora maestra existente.

No crear bitácoras paralelas.

Registrar íntegramente el presente prompt, código relevante, comandos ejecutados, resultados, errores encontrados, correcciones y evidencias.

## 14. RESTRICCIONES

- Nunca inventar resultados.
- Toda evidencia deberá proceder de ejecución real de código.
- No modificar RAK5146.
- No modificar /opt/ttn-gateway.
- No modificar TTN.
- No modificar el JavaScript de TTN.
- No implementar MQTT todavía.
- No implementar SQLite todavía.
- No implementar API ni dashboard.
- No implementar facturación todavía.
- No incluir secretos en Git.
- No modificar otros proyectos.
- No realizar cambios en la Raspberry Pi.
- No utilizar force push.
- No realizar commit ni push de la FASE 01.
- No iniciar la FASE 02.

## 15. CRITERIOS DE ACEPTACIÓN

La FASE 01 se considerará técnicamente aprobable cuando:

- El paquete real se decodifique correctamente.
- Los campos comparados contra TTN coincidan o las discrepancias estén justificadas.
- Los payloads inválidos se rechacen correctamente.
- Los códigos desconocidos se identifiquen explícitamente.
- Las pruebas unitarias hayan sido ejecutadas.
- Los formatos de eventos TTN se normalicen correctamente.
- Los datos originales se conserven.
- Las inconsistencias temporales se documenten.
- Las hipótesis sobre deltas no verificados permanezcan identificadas.
- La documentación y la bitácora estén actualizadas.
- No se hayan iniciado fases posteriores.

## 16. FORMATO DE ENTREGA

Presentar:

1. Resumen ejecutivo.
2. Cierre Git de la FASE 00.
3. Hash del commit local y remoto.
4. Rama actual.
5. Arquitectura del decodificador.
6. Árbol de archivos.
7. Código implementado.
8. Mapa de bytes verificado.
9. Tabla comparativa Python contra TTN.
10. Análisis de timestamps.
11. Resultados de pruebas por versión de Python.
12. Cantidad de pruebas aprobadas y fallidas.
13. Evidencias reales de ejecución.
14. Riesgos y limitaciones.
15. Cumplimiento individual de los criterios de aceptación.
16. Estado final de Git.
17. Confirmación de actualización de la bitácora maestra.
18. Dictamen final: APROBADA, APROBADA CON OBSERVACIONES o BLOQUEADA.

Detenerse al finalizar la FASE 01 y esperar autorización antes de comenzar la FASE 02.

### Código relevante de FASE 01

#### src/samee_water/decoders/axioma_w1.py

```python
"""Offline decoder for the project-specific 47-byte W1 profile.

Status mapping follows the requested legacy formatter contract, not the
conflicting Axioma V2.0 table. Never use these results alone for billing.
"""
from __future__ import annotations

import base64
import binascii
import struct
from dataclasses import dataclass
from datetime import datetime, timezone
from decimal import Decimal
from typing import Optional, Tuple

VERSION = "0.1.0"
OPERATING = {0x00: None, 0x10: "DRY_PIPE", 0x20: "LEAK", 0x60: "BACKFLOW", 0x80: "FREEZE", 0xA0: "BURST"}


class DecodeError(ValueError):
    """Invalid input, unsupported format or malformed TTN event."""


@dataclass(frozen=True)
class Reading:
    raw_payload: bytes
    f_port: int
    meter_timestamp_unix: int
    meter_timestamp_utc: str
    status_raw: int
    operating_code: int
    unknown_status_bits: int
    unknown_operating_code: bool
    alarms: Tuple[str, ...]
    volume_liters: int
    volume_m3: Decimal
    history_timestamp_unix: int
    history_timestamp_utc: str
    history_volume_liters: int
    history_volume_m3: Decimal
    delta_values_raw: Tuple[int, ...]
    warnings: Tuple[str, ...]
    decoder_version: str = VERSION


def decode(payload: bytes, f_port: int) -> Reading:
    """Decode exactly 47 bytes; retain timestamps even when untrusted."""
    if type(f_port) is not int or f_port != 100:
        raise DecodeError("unsupported FPort; expected 100")
    if not isinstance(payload, bytes) or len(payload) != 47:
        raise DecodeError("payload must be exactly 47 bytes")
    current, status, volume, history, history_volume, *deltas = struct.unpack("<IBIII15H", payload)
    code = status & 0xF0
    unknown = code not in OPERATING
    reserved = status & 0x03
    alarms = (["LOW_BATTERY"] if status & 0x04 else []) + (["PERMANENT_ERROR"] if status & 0x08 else [])
    if not unknown and OPERATING[code]:
        alarms.append(OPERATING[code])
    warnings = ["STATUS_MAPPING_CONFLICTS_WITH_AXIOMA_V2"]
    if unknown:
        warnings.append("UNKNOWN_OPERATING_CODE")
    if reserved:
        warnings.append("UNKNOWN_LOW_STATUS_BITS")
    if current == 0 or history == 0:
        warnings.append("ZERO_TIMESTAMP")
    if history > current:
        warnings.append("HISTORY_AFTER_CURRENT")
    def iso(timestamp: int) -> str:
        return datetime.fromtimestamp(timestamp, timezone.utc).isoformat()
    return Reading(payload, f_port, current, iso(current), status, code, reserved, unknown,
                   tuple(alarms), volume, Decimal(volume) / 1000, history, iso(history),
                   history_volume, Decimal(history_volume) / 1000, tuple(deltas), tuple(warnings))


def decode_base64(payload: str, f_port: int) -> Reading:
    """Decode strict ASCII base64 and validate the binary profile."""
    if not isinstance(payload, str):
        raise DecodeError("base64 payload must be a string")
    try:
        raw = base64.b64decode(payload, validate=True)
    except (ValueError, binascii.Error) as exc:
        raise DecodeError("invalid base64") from exc
    return decode(raw, f_port)
```

#### src/samee_water/decoders/ttn.py

```python
"""Normalize TTN console and ApplicationUp events without network access."""
from __future__ import annotations

import base64
import copy
import re
from dataclasses import dataclass
from datetime import datetime, timezone
from decimal import Decimal
from typing import Any, Mapping, Optional, Tuple

from .axioma_w1 import DecodeError, Reading, decode_base64


@dataclass(frozen=True)
class Gateway:
    gateway_id: Optional[str]
    gateway_eui: Optional[str]
    time: Optional[str]
    rssi: Any
    snr: Any
    raw: Mapping[str, Any]
    offset_from_ttn_seconds: Optional[Decimal]


@dataclass(frozen=True)
class NormalizedUplink:
    raw_event: Mapping[str, Any]
    application_id: str
    device_id: str
    dev_eui: str
    join_eui: Optional[str]
    dev_addr: Optional[str]
    session_key_id: Optional[str]
    f_port: int
    frame_counter: Optional[int]
    payload_base64: str
    payload_original: bytes
    ttn_decoded_payload: Any
    reading: Reading
    received_at: Optional[str]
    gateways: Tuple[Gateway, ...]
    frequency: Any
    spreading_factor: Any
    bandwidth: Any
    airtime: Any
    meter_minus_ttn_seconds: Optional[Decimal]
    current_minus_history_seconds: int
    warnings: Tuple[str, ...]


def _seconds(value: str) -> Decimal:
    """Parse an ISO timestamp without discarding sub-microsecond precision."""
    if not isinstance(value, str):
        raise ValueError("timestamp must be a string")
    match = re.fullmatch(r"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)(?:\.(\d+))?(Z|[+-]\d\d:\d\d)", value)
    if not match:
        raise ValueError("timestamp must have an explicit timezone")
    dt = datetime.fromisoformat(match.group(1) + ("+00:00" if match.group(3) == "Z" else match.group(3)))
    epoch = datetime(1970, 1, 1, tzinfo=timezone.utc)
    delta = dt.astimezone(timezone.utc) - epoch
    return Decimal(delta.days * 86400 + delta.seconds) + Decimal("0." + (match.group(2) or "0"))


def normalize(event: Mapping[str, Any], *, max_clock_skew_seconds: Decimal = Decimal(300)) -> NormalizedUplink:
    """Preserve event and metadata; signed offsets are source minus TTN."""
    if not isinstance(event, Mapping):
        raise DecodeError("event must be a mapping")
    try:
        threshold = Decimal(str(max_clock_skew_seconds))
        if not threshold.is_finite() or threshold < 0:
            raise ValueError("invalid skew threshold")
        app = event.get("data", event)
        ids = app["end_device_ids"]
        application_id = ids["application_ids"]["application_id"]
        device_id, dev_eui = ids["device_id"], ids["dev_eui"]
        if not all(isinstance(x, str) and x for x in (application_id, device_id, dev_eui)):
            raise ValueError("invalid device identifiers")
        up = app["uplink_message"]
        f_port, encoded = up["f_port"], up["frm_payload"]
        reading = decode_base64(encoded, f_port)
        received = app.get("received_at")
        received_seconds = _seconds(received) if received is not None else None
        warnings = list(reading.warnings)
        meter_offset = Decimal(reading.meter_timestamp_unix) - received_seconds if received_seconds is not None else None
        if meter_offset is not None and abs(meter_offset) > threshold:
            warnings.append("METER_TTN_CLOCK_SKEW")
        metadata = up.get("rx_metadata", [])
        if not isinstance(metadata, list):
            raise ValueError("rx_metadata must be a list")
        gateways = []
        for item in metadata:
            gateway_ids = item.get("gateway_ids", {})
            gwtime = item.get("time")
            offset = None
            if gwtime is not None:
                seconds = _seconds(gwtime)
                if received_seconds is not None:
                    offset = seconds - received_seconds
                    if abs(offset) > threshold:
                        warnings.append("GATEWAY_TTN_CLOCK_SKEW")
            gateways.append(Gateway(gateway_ids.get("gateway_id"), gateway_ids.get("eui"), gwtime,
                                    item.get("rssi"), item.get("snr"), copy.deepcopy(item), offset))
        settings = up.get("settings", {})
        lora = settings.get("data_rate", {}).get("lora", {})
        return NormalizedUplink(copy.deepcopy(event), application_id, device_id, dev_eui.upper(), ids.get("join_eui"),
            ids.get("dev_addr"), up.get("session_key_id"), f_port, up.get("f_cnt"), encoded,
            reading.raw_payload, copy.deepcopy(up.get("decoded_payload")), reading, received, tuple(gateways),
            settings.get("frequency"), lora.get("spreading_factor"), lora.get("bandwidth"), up.get("consumed_airtime"),
            meter_offset, reading.meter_timestamp_unix - reading.history_timestamp_unix, tuple(warnings))
    except DecodeError:
        raise
    except (KeyError, TypeError, ValueError, AttributeError, ArithmeticError) as exc:
        raise DecodeError("invalid TTN event: " + str(exc)) from exc
```

### Ejecución y resultados

El primer `unittest` en Python 3.12.1 ejecutó 16 pruebas con un fallo: una expectativa de diferencia medidor-TTN era -2482.754519849 s, pero el cálculo real fue -572.754519849 s. Se verificaron los tres timestamps y se corrigió la expectativa de la prueba.

`$env:PYTHONPATH='src'; .\.venv\Scripts\python.exe -m unittest discover -s tests -v`: Python 3.12.1, 16 pruebas, 0 fallos, OK, 0.051 s. `$env:PYTHONPATH='src'; python -m unittest discover -s tests -v`: Python 3.10.6, 16 pruebas, 0 fallos, OK, 0.053 s. Incluyen dos métodos sobre fixture real, métodos sintéticos y la prueba inicial.

Comparación programática contra TTN: longitud 47, timestamp 1797432993, histórico 1797375600, volúmenes 341 y 341, estado 16, dry pipe verdadero, cuenta 15 y quince deltas cero: todos coinciden. `device_type` es metadato y no se puede inferir del payload. Medidor UTC `2026-12-16T14:56:33+00:00`, histórico UTC `2026-12-15T23:00:00+00:00`; medidor-TTN -572.754519849 s, gateway-TTN +2288.560480151 s, actual-histórico 57393 s. Advertencias de desviación de ambos relojes y discrepancia de mapa de estado. Fixture SHA-256 `509D1C8E96E31801D35E23D1E7259F775011397F88F07DEA33C7EECE613C6097`.

El documento de Axioma V2.0 contrastado en docs/protocolo_axioma_w1.md discrepa del mapa solicitado para varias alarmas. Se mantiene el contrato solicitado con advertencia explícita, pendiente cotejar firmware y JavaScript real. No se validó físicamente ninguna alarma. Los deltas no se reconstruyen. Pendiente comprobar Python 3.11 en Raspberry. No hubo conexiones TTN/MQTT ni cambios RAK, TTN o Raspberry. FASE 01 sin commit ni push; no iniciada FASE 02.

## FASE 01A — auditoría y perfiles

### Prompt íntegro

# SAMEE-WATER — FASE 01A: Auditoría y perfiles configurables del protocolo Axioma

## ROL

Actúa como arquitecto senior de software IoT, especialista en Python, LoRaWAN, protocolos binarios, metrología, configuración YAML, pruebas unitarias y sistemas de facturación de agua.

## CONTEXTO

Proyecto SAMEE-WATER de PYP Tecnología Electrónica S.A.S.

Directorio oficial:

D:\promate\raspberry\SAMEE-WATER

Repositorio:

https://github.com/pyptec/SAMEE-WATER.git

Rama actual:

feature/fase01-axioma-decoder

Commit publicado de FASE 00:

cd2877a6322f13c7099b03f9dd7e94af9e6edb31

La FASE 01 presentó 16 pruebas aprobadas en Python 3.10.6 y 3.12.1, pero identificó discrepancias entre los códigos de alarma de diferentes documentos del fabricante.

La FASE 02 todavía no está autorizada.

## 1. LECTURA OBLIGATORIA

Leer íntegramente:

- AGENTS.md
- prompt.md
- codexrules.md
- FASE_00.md
- FASE_01.md
- docs/arquitectura.md
- docs/protocolo_axioma_w1.md
- docs/bitacora/bitacora_maestra.md
- src/samee_water/decoders/axioma_w1.py
- src/samee_water/decoders/ttn.py
- tests/test_axioma_w1.py
- tests/fixtures/axioma_uplink.json
- pyproject.toml

Verificar el estado actual de Git antes de modificar archivos.

## 2. AUDITORÍA DOCUMENTAL DEL PROTOCOLO

Contrastar los siguientes documentos:

Documento A:

Axioma W1/F1 LoRa Payload Extended V2.0, 26 de junio de 2019.

https://tanix.cz/documents/QalcosonicW1/1/Axioma_Lora_Payload_W1_F1_V2.0%20%281%29.pdf

Documento B:

Axioma W1 LoRa Payload Extended V01.8, 6 de abril de 2020.

https://www.heitland-gmbh.de/files/media/06-Smart%20Metering/Lora%20Payload%20W1%20V01.8%20Extended.pdf

No asumir que la numeración V2.0 implica que sea un documento posterior.

Verificar las tablas de alarmas, fechas, alcance, modelos compatibles y estructura binaria.

Si algún documento no puede consultarse directamente, registrar esta limitación.

## 3. PERFILES DE PROTOCOLO

Implementar perfiles independientes:

- W1_EXTENDED_V018.
- W1_F1_EXTENDED_V20.
- LEGACY_TTN, para mantener compatibilidad con el JavaScript suministrado.

Conservar el estado original del medidor, independientemente del perfil utilizado.

Para el documento V2.0, contrastar:

- 0x04: batería baja.
- 0x08: error permanente.
- 0x10: tubería seca.
- 0x30: fuga.
- 0x70: flujo inverso.
- 0x90: temperatura baja.
- 0xB0: rotura de tubería.
- 0xD0: manipulación.

Para el documento V01.8, contrastar:

- 0x04: batería baja.
- 0x08: error permanente.
- 0x10: error temporal.
- 0x20: fuga.
- 0x60: flujo inverso.
- 0x80: congelamiento.
- 0xA0: rotura de tubería.

No asignar automáticamente un significado definitivo a un código ambiguo.

No modificar silenciosamente el comportamiento actual.

Cada resultado deberá identificar:

- Perfil aplicado.
- Versión del decodificador.
- Estado original.
- Alarmas interpretadas.
- Estado desconocido o ambiguo.
- Advertencias.
- Nivel de validación del perfil.

No seleccionar automáticamente el perfil a partir de un único paquete con estado 0x10.

## 4. CONFIGURACIÓN YAML

Preparar la estructura de configuración para diez medidores independientes.

Cada medidor deberá permitir configurar:

- Identificador interno.
- Nombre.
- DevEUI.
- Modelo.
- Estado habilitado o deshabilitado.
- Perfil de protocolo.
- Intervalo histórico.
- FPort soportado.

Crear ejemplos de configuración sin introducir credenciales ni información económica real.

No implementar todavía la administración desde el dashboard.

La configuración YAML deberá validarse y rechazar perfiles desconocidos, DevEUI duplicados, identificadores duplicados e intervalos inválidos.

No permitir la ejecución arbitraria de código mediante YAML.

## 5. INVESTIGACIÓN DEL FPORT 101

Revisar documentalmente el formato utilizado para transmitir parámetros de configuración del dispositivo.

Determinar:

- Cómo identificar el intervalo histórico.
- Unidad temporal.
- Cantidad de deltas.
- Estructura DIF/VIF.
- Diferencias entre documentos.
- Posibles formatos de configuración.

En esta subfase no realizar downlinks ni modificar la configuración física del medidor.

No declarar que el intervalo del dispositivo actual es de una hora sin evidencia.

Si existe información suficiente, preparar un parser independiente con pruebas sintéticas claramente identificadas.

Si la documentación resulta insuficiente, limitarse a documentar el contrato y los datos necesarios para validarlo posteriormente.

## 6. FPORT 103

Documentar el formato de mensajes de alarma.

No mezclar los mensajes FPort 103 con las lecturas de volumen FPort 100.

No declarar validación real de FPort 101 o FPort 103 mientras no existan paquetes reales de estos puertos.

## 7. CALIDAD TEMPORAL

Revisar las advertencias implementadas en FASE 01.

Diferenciar:

- Antigüedad de la medición respecto a la recepción TTN.
- Diferencia temporal del gateway.
- Timestamp inválido.
- Timestamp futuro.
- Orden temporal inconsistente.

La diferencia entre la medición y la recepción no debe clasificarse automáticamente como desajuste del reloj del medidor, ya que puede existir una demora normal de transmisión.

Conservar los valores originales.

No corregir automáticamente los relojes.

## 8. REQUISITO OBLIGATORIO DE TARIFAS PRIVADAS

Incorporar en AGENTS.md, prompt.md, codexrules.md y documentación de arquitectura los requisitos permanentes de facturación:

- Las tarifas reales se administrarán exclusivamente mediante YAML privado.
- Solamente PYP tendrá autorización de escritura.
- La configuración real permanecerá fuera de Git.
- Ubicación propuesta de producción: /etc/samee-water/tarifas.yml.
- El servicio de liquidación tendrá permisos de lectura restringidos.
- Los clientes no podrán modificar tarifas.
- Cada medidor tendrá una asignación de tarifa independiente.
- Las tarifas tendrán fechas de vigencia.
- Cada liquidación conservará una copia inmutable de las tarifas aplicadas.
- No emitir liquidaciones definitivas cuando falten tarifas o lecturas suficientes.
- Nunca interpretar ausencia de datos como consumo cero.

Crear únicamente el esquema de ejemplo si corresponde.

No implementar todavía el motor de facturación.

## 9. PRUEBAS

Conservar las 16 pruebas existentes y ampliar la cobertura para verificar:

1. Compatibilidad con el paquete real.
2. Perfil LEGACY_TTN.
3. Perfil V01.8.
4. Perfil V2.0.
5. Interpretación diferente del mismo código según perfil.
6. Códigos desconocidos.
7. Estados ambiguos.
8. Combinación de batería baja y estado operativo.
9. Configuración de diez medidores.
10. DevEUI duplicados.
11. Identificadores duplicados.
12. Perfil desconocido.
13. Intervalo histórico no confirmado.
14. Intervalo inválido.
15. YAML inválido o inseguro.
16. Independencia de configuración entre medidores.
17. Conservación del fixture.
18. Diferenciación de antigüedad y error temporal.
19. Exclusión de configuraciones privadas en Git.

Ejecutar todas las pruebas en Python 3.10.6 y 3.12.1.

Registrar las dependencias nuevas y justificar su utilización.

No inventar resultados ni pruebas.

## 10. DOCUMENTACIÓN

Crear FASE_01A.md.

Actualizar:

- docs/protocolo_axioma_w1.md
- docs/arquitectura.md
- README.md
- AGENTS.md
- prompt.md
- codexrules.md
- docs/bitacora/bitacora_maestra.md

La bitácora maestra deberá incluir íntegramente este prompt, diferencias documentales, código relevante, comandos, resultados y evidencias reales.

No crear bitácoras paralelas.

## 11. RESTRICCIONES

- No modificar el software RAK.
- No modificar TTN.
- No modificar el JavaScript existente.
- No realizar downlinks.
- No modificar la Raspberry Pi.
- No implementar MQTT.
- No implementar SQLite.
- No implementar dashboard.
- No implementar facturación.
- No realizar commit ni push.
- No iniciar FASE 02.
- No incorporar secretos en Git.

## 12. CRITERIOS DE ACEPTACIÓN

- Perfiles claramente diferenciados.
- Compatibilidad con el paquete real preservada.
- Interpretación de alarmas documentada.
- Códigos ambiguos tratados explícitamente.
- Configuración independiente de diez medidores.
- Pruebas ejecutadas satisfactoriamente.
- Fixture conservado.
- Tarifas privadas incorporadas a los requisitos permanentes.
- Incertidumbres sobre FPort 101 y FPort 103 documentadas.
- Bitácora actualizada.
- Sin modificaciones en RAK, TTN ni Raspberry.

## FORMATO DE ENTREGA

1. Resumen ejecutivo.
2. Diagnóstico inicial.
3. Comparación documental de protocolos.
4. Perfiles implementados.
5. Estructura YAML.
6. Cambios de código.
7. Resultados de pruebas por versión de Python.
8. Evidencias reales.
9. Investigación FPort 101 y FPort 103.
10. Requisitos de tarifas privadas incorporados.
11. Archivos creados y modificados.
12. Estado de Git.
13. Riesgos y pendientes.
14. Cumplimiento de criterios de aceptación.
15. Confirmación de actualización de la bitácora maestra.
16. Dictamen final de FASE 01A.

Detenerse al finalizar y esperar autorización antes de publicar o iniciar la FASE 02.

### Auditoría documental y ejecución

Documento V2.0: Axioma W1/F1, 2019-06-26, https://tanix.cz/documents/QalcosonicW1/1/Axioma_Lora_Payload_W1_F1_V2.0%20%281%29.pdf. Documento V01.8: W1, 2020-04-06, URL proporcionada Heitland no accesible directamente mediante web; consultada copia https://www.thethingsnetwork.org/forum/uploads/short-url/kuH5l32vPgjYAWsTwiNEHOXzmnm.pdf. V01.8 describe 0x10 temporal, en combinación con 0x20 fuga; V2.0 usa 0x10 seco y 0x30 fuga. El código 0x30 ejemplifica fuga más temporal en V01.8. El documento V2.0 también lista manipulación 0xD0. Ambos describen FPort 101 DIF/VIF con ejemplo de longitud 0x20, 0x62 de control y separación 1 hora, y FPort 103 de timestamp y estado. No se conoce el intervalo del equipo real ni hay muestras 101/103; no se implementó parser. Las referencias y límites constan en docs/protocolo_axioma_w1.md.

El primer `pip install` sin escalación quedó sin salida y fue interrumpido; `pip install --timeout 10 --retries 1 PyYAML>=6.0.2,<7` con acceso autorizado instaló PyYAML 6.0.5 en .venv, código 0. Python 3.10 ya disponía de PyYAML 6.0.3. `PYTHONPATH=src` y `python -m unittest discover -s tests -v`: Python 3.12.1, 24 pruebas, 0 fallos, 0.398 s; Python 3.10.6, 24 pruebas, 0 fallos, 0.417 s. Se mantuvieron los 16 métodos anteriores; dos aserciones de advertencia se actualizaron para distinguir antigüedad del reloj.

`load_meters(config/medidores.example.yml)` devolvió 10 medidores, 0 habilitados y 10 intervalos sin confirmar. `git check-ignore -v config/private/medidores.yml config/tarifas.yml` confirmó ambas exclusiones. El SHA-256 del fixture comprobado por prueba es `509d1c8e96e31801d35e23d1e7259f775011397f88f07dea33c7eece613c6097`. `git diff --check` no informó errores de espacios; sí advertencias de conversión LF a CRLF. Se preservó el perfil LEGACY_TTN como predeterminado de compatibilidad, sin asumir que corresponde al dispositivo real. Se cambió el aviso de lectura antigua por MEASUREMENT_AGE_EXCEEDS_THRESHOLD: no prueba desajuste del reloj. Los perfiles siguen sin validación física.

### Código relevante

#### src/samee_water/decoders/axioma_w1.py

```python
"""Offline decoder for the project-specific 47-byte W1 profile.

Status mapping follows the requested legacy formatter contract, not the
conflicting Axioma V2.0 table. Never use these results alone for billing.
"""
from __future__ import annotations

import base64
import binascii
import struct
from dataclasses import dataclass
from datetime import datetime, timezone
from decimal import Decimal
from typing import Optional, Tuple

VERSION = "0.2.0"
OPERATING = {0x00: None, 0x10: "DRY_PIPE", 0x20: "LEAK", 0x60: "BACKFLOW", 0x80: "FREEZE", 0xA0: "BURST"}
PROFILES = {"LEGACY_TTN", "W1_EXTENDED_V018", "W1_F1_EXTENDED_V20"}
V20 = {0: None, 0x10: "DRY_PIPE", 0x30: "LEAK", 0x70: "BACKFLOW", 0x90: "LOW_TEMPERATURE", 0xB0: "BURST", 0xD0: "TAMPER"}
V018 = {0: None, 0x20: "LEAK", 0x60: "BACKFLOW", 0x80: "FREEZE", 0xA0: "BURST"}


class DecodeError(ValueError):
    """Invalid input, unsupported format or malformed TTN event."""


@dataclass(frozen=True)
class Reading:
    raw_payload: bytes
    f_port: int
    meter_timestamp_unix: int
    meter_timestamp_utc: str
    status_raw: int
    operating_code: int
    unknown_status_bits: int
    unknown_operating_code: bool
    alarms: Tuple[str, ...]
    volume_liters: int
    volume_m3: Decimal
    history_timestamp_unix: int
    history_timestamp_utc: str
    history_volume_liters: int
    history_volume_m3: Decimal
    delta_values_raw: Tuple[int, ...]
    warnings: Tuple[str, ...]
    profile: str
    profile_validation: str
    ambiguous_status: bool
    decoder_version: str = VERSION


def decode(payload: bytes, f_port: int, *, profile: str = "LEGACY_TTN") -> Reading:
    """Decode exactly 47 bytes; retain timestamps even when untrusted."""
    if type(f_port) is not int or f_port != 100:
        raise DecodeError("unsupported FPort; expected 100")
    if not isinstance(payload, bytes) or len(payload) != 47:
        raise DecodeError("payload must be exactly 47 bytes")
    if profile not in PROFILES:
        raise DecodeError("unknown protocol profile")
    current, status, volume, history, history_volume, *deltas = struct.unpack("<IBIII15H", payload)
    code = status & (0xE0 if profile == "W1_EXTENDED_V018" else 0xF0)
    table = OPERATING if profile == "LEGACY_TTN" else V018 if profile == "W1_EXTENDED_V018" else V20
    unknown = code not in table
    reserved = status & 0x03
    alarms = (["LOW_BATTERY"] if status & 0x04 else []) + (["PERMANENT_ERROR"] if status & 0x08 else [])
    if profile == "W1_EXTENDED_V018" and status & 0x10:
        alarms.append("TEMPORARY_ERROR")
    if not unknown and table[code]:
        alarms.append(table[code])
    ambiguous = profile == "W1_EXTENDED_V018" and bool(status & 0x10) and code == 0
    warnings = ["PROFILE_NOT_PHYSICALLY_VALIDATED"]
    if profile == "LEGACY_TTN":
        warnings.append("STATUS_MAPPING_CONFLICTS_WITH_AXIOMA_V2")
    if ambiguous:
        warnings.append("TEMPORARY_ERROR_EMPTY_PIPE_POSSIBLE")
    if unknown:
        warnings.append("UNKNOWN_OPERATING_CODE")
    if reserved:
        warnings.append("UNKNOWN_LOW_STATUS_BITS")
    if current == 0 or history == 0:
        warnings.append("ZERO_TIMESTAMP")
    if history > current:
        warnings.append("HISTORY_AFTER_CURRENT")
    def iso(timestamp: int) -> str:
        return datetime.fromtimestamp(timestamp, timezone.utc).isoformat()
    return Reading(payload, f_port, current, iso(current), status, code, reserved, unknown,
                   tuple(alarms), volume, Decimal(volume) / 1000, history, iso(history),
                   history_volume, Decimal(history_volume) / 1000, tuple(deltas), tuple(warnings),
                   profile, "DOCUMENTED_NOT_DEVICE_VALIDATED" if profile != "LEGACY_TTN" else "LEGACY_NOT_VERIFIED", ambiguous)


def decode_base64(payload: str, f_port: int, *, profile: str = "LEGACY_TTN") -> Reading:
    """Decode strict ASCII base64 and validate the binary profile."""
    if not isinstance(payload, str):
        raise DecodeError("base64 payload must be a string")
    try:
        raw = base64.b64decode(payload, validate=True)
    except (ValueError, binascii.Error) as exc:
        raise DecodeError("invalid base64") from exc
    return decode(raw, f_port, profile=profile)
```

#### src/samee_water/decoders/ttn.py

```python
"""Normalize TTN console and ApplicationUp events without network access."""
from __future__ import annotations

import base64
import copy
import re
from dataclasses import dataclass
from datetime import datetime, timezone
from decimal import Decimal
from typing import Any, Mapping, Optional, Tuple

from .axioma_w1 import DecodeError, Reading, decode_base64


@dataclass(frozen=True)
class Gateway:
    gateway_id: Optional[str]
    gateway_eui: Optional[str]
    time: Optional[str]
    rssi: Any
    snr: Any
    raw: Mapping[str, Any]
    offset_from_ttn_seconds: Optional[Decimal]


@dataclass(frozen=True)
class NormalizedUplink:
    raw_event: Mapping[str, Any]
    application_id: str
    device_id: str
    dev_eui: str
    join_eui: Optional[str]
    dev_addr: Optional[str]
    session_key_id: Optional[str]
    f_port: int
    frame_counter: Optional[int]
    payload_base64: str
    payload_original: bytes
    ttn_decoded_payload: Any
    reading: Reading
    received_at: Optional[str]
    gateways: Tuple[Gateway, ...]
    frequency: Any
    spreading_factor: Any
    bandwidth: Any
    airtime: Any
    meter_minus_ttn_seconds: Optional[Decimal]
    current_minus_history_seconds: int
    warnings: Tuple[str, ...]


def _seconds(value: str) -> Decimal:
    """Parse an ISO timestamp without discarding sub-microsecond precision."""
    if not isinstance(value, str):
        raise ValueError("timestamp must be a string")
    match = re.fullmatch(r"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)(?:\.(\d+))?(Z|[+-]\d\d:\d\d)", value)
    if not match:
        raise ValueError("timestamp must have an explicit timezone")
    dt = datetime.fromisoformat(match.group(1) + ("+00:00" if match.group(3) == "Z" else match.group(3)))
    epoch = datetime(1970, 1, 1, tzinfo=timezone.utc)
    delta = dt.astimezone(timezone.utc) - epoch
    return Decimal(delta.days * 86400 + delta.seconds) + Decimal("0." + (match.group(2) or "0"))


def normalize(event: Mapping[str, Any], *, max_clock_skew_seconds: Decimal = Decimal(300), profile: str = "LEGACY_TTN") -> NormalizedUplink:
    """Preserve event and metadata; signed offsets are source minus TTN."""
    if not isinstance(event, Mapping):
        raise DecodeError("event must be a mapping")
    try:
        threshold = Decimal(str(max_clock_skew_seconds))
        if not threshold.is_finite() or threshold < 0:
            raise ValueError("invalid skew threshold")
        app = event.get("data", event)
        ids = app["end_device_ids"]
        application_id = ids["application_ids"]["application_id"]
        device_id, dev_eui = ids["device_id"], ids["dev_eui"]
        if not all(isinstance(x, str) and x for x in (application_id, device_id, dev_eui)):
            raise ValueError("invalid device identifiers")
        up = app["uplink_message"]
        f_port, encoded = up["f_port"], up["frm_payload"]
        reading = decode_base64(encoded, f_port, profile=profile)
        received = app.get("received_at")
        received_seconds = _seconds(received) if received is not None else None
        warnings = list(reading.warnings)
        meter_offset = Decimal(reading.meter_timestamp_unix) - received_seconds if received_seconds is not None else None
        if meter_offset is not None and reading.meter_timestamp_unix != 0:
            if meter_offset > threshold:
                warnings.append("METER_TIMESTAMP_FUTURE")
            elif meter_offset < -threshold:
                warnings.append("MEASUREMENT_AGE_EXCEEDS_THRESHOLD")
        metadata = up.get("rx_metadata", [])
        if not isinstance(metadata, list):
            raise ValueError("rx_metadata must be a list")
        gateways = []
        for item in metadata:
            gateway_ids = item.get("gateway_ids", {})
            gwtime = item.get("time")
            offset = None
            if gwtime is not None:
                seconds = _seconds(gwtime)
                if received_seconds is not None:
                    offset = seconds - received_seconds
                    if abs(offset) > threshold:
                        warnings.append("GATEWAY_TTN_CLOCK_SKEW")
            gateways.append(Gateway(gateway_ids.get("gateway_id"), gateway_ids.get("eui"), gwtime,
                                    item.get("rssi"), item.get("snr"), copy.deepcopy(item), offset))
        settings = up.get("settings", {})
        lora = settings.get("data_rate", {}).get("lora", {})
        return NormalizedUplink(copy.deepcopy(event), application_id, device_id, dev_eui.upper(), ids.get("join_eui"),
            ids.get("dev_addr"), up.get("session_key_id"), f_port, up.get("f_cnt"), encoded,
            reading.raw_payload, copy.deepcopy(up.get("decoded_payload")), reading, received, tuple(gateways),
            settings.get("frequency"), lora.get("spreading_factor"), lora.get("bandwidth"), up.get("consumed_airtime"),
            meter_offset, reading.meter_timestamp_unix - reading.history_timestamp_unix, tuple(warnings))
    except DecodeError:
        raise
    except (KeyError, TypeError, ValueError, AttributeError, ArithmeticError) as exc:
        raise DecodeError("invalid TTN event: " + str(exc)) from exc
```

#### src/samee_water/config/meters.py

```python
"""Safe offline validation of meter configuration; no device access."""
from dataclasses import dataclass
import re
from pathlib import Path
import yaml
from yaml.constructor import ConstructorError
from yaml.events import AliasEvent
from samee_water.decoders.axioma_w1 import PROFILES


class ConfigError(ValueError):
    pass


class StrictSafeLoader(yaml.SafeLoader):
    def compose_node(self, parent, index):
        if self.check_event(AliasEvent):
            raise ConfigError("YAML aliases are not supported")
        return super().compose_node(parent, index)

    def construct_mapping(self, node, deep=False):
        result = {}
        for key_node, value_node in node.value:
            key = self.construct_object(key_node, deep=deep)
            if not isinstance(key, str) or key in result:
                raise ConfigError("invalid or duplicate YAML key")
            result[key] = self.construct_object(value_node, deep=deep)
        return result


@dataclass(frozen=True)
class Meter:
    id: str
    name: str
    dev_eui: str
    model: str
    enabled: bool
    profile: str
    historical_interval_seconds: int | None
    f_port: int


def load_meters(path: str | Path) -> tuple[Meter, ...]:
    try:
        with open(path, encoding="utf-8") as stream:
            doc = yaml.load(stream, Loader=StrictSafeLoader)
        if not isinstance(doc, dict) or set(doc) != {"meters"} or not isinstance(doc["meters"], list):
            raise ConfigError("expected meters list")
        if len(doc["meters"]) > 10:
            raise ConfigError("at most ten meters supported initially")
        meters = []
        ids, euis = set(), set()
        for item in doc["meters"]:
            expected = {"id", "name", "dev_eui", "model", "enabled", "profile", "historical_interval_seconds", "f_port"}
            if not isinstance(item, dict) or set(item) != expected:
                raise ConfigError("missing or unexpected meter fields")
            if any(not isinstance(item[k], str) or not item[k].strip() for k in ("id", "name", "model", "profile", "dev_eui")):
                raise ConfigError("invalid string field")
            eui = item["dev_eui"].upper()
            if not re.fullmatch(r"[0-9A-F]{16}", eui):
                raise ConfigError("invalid DevEUI")
            if item["id"] in ids or eui in euis:
                raise ConfigError("duplicate id or DevEUI")
            if item["profile"] not in PROFILES or type(item["enabled"]) is not bool:
                raise ConfigError("invalid profile or enabled value")
            interval = item["historical_interval_seconds"]
            if interval is not None and (type(interval) is not int or interval <= 0):
                raise ConfigError("invalid historical interval")
            if type(item["f_port"]) is not int or item["f_port"] != 100:
                raise ConfigError("unsupported FPort")
            ids.add(item["id"]); euis.add(eui)
            meters.append(Meter(item["id"], item["name"], eui, item["model"], item["enabled"], item["profile"], interval, item["f_port"]))
        return tuple(meters)
    except ConfigError:
        raise
    except (yaml.YAMLError, OSError, UnicodeError) as exc:
        raise ConfigError("invalid YAML configuration") from exc
```

### Archivos y pendientes

Creados en esta subfase: FASE_01A.md, config/medidores.example.yml, src/samee_water/config/meters.py y tests/test_phase01a.py. Modificados: .gitignore, AGENTS.md, README.md, prompt.md, codexrules.md, pyproject.toml, docs/arquitectura.md, docs/protocolo_axioma_w1.md, docs/bitacora/bitacora_maestra.md, src/samee_water/decoders/axioma_w1.py, src/samee_water/decoders/ttn.py y tests/test_axioma_w1.py. FASE 01 permanece sin commit. Pendiente validación de perfiles, intervalos y alarmas en campo, política real de archivos y permisos, Python 3.11 y muestras de puertos 101/103. No se hicieron cambios RAK, TTN o Raspberry, downlinks, commit ni push, ni se inició FASE 02.

## Auditoría de cierre de FASE 01 y 01A antes de FASE 02

Pruebas repetidas con `PYTHONPATH=src` y `python -m unittest discover -s tests -v`: Python 3.12.1, 24 pruebas OK, 1.534 s; Python 3.10.6, 24 pruebas OK, 1.243 s. Fixture SHA-256 `509D1C8E96E31801D35E23D1E7259F775011397F88F07DEA33C7EECE613C6097`. `pip show PyYAML`: 6.0.5 en `.venv` (instalada del índice PyPI en FASE 01A); 6.0.3 en el directorio de usuario Python 3.10 (preexistente, procedencia de instalación no comprobada). `pip list`: .venv contiene pip 23.2.1 y PyYAML 6.0.5; el Python 3.10 de usuario tiene numerosos paquetes ajenos al proyecto, incluyendo paho-mqtt 1.6.1. No se instalaron dependencias globales.

`git check-ignore -v` confirmó exclusión de `.env`, `.venv`, `config/private/` y `config/tarifas.yml`; una búsqueda de patrones de claves y tokens no arrojó coincidencias. El fixture contiene identificadores y datos de medición, sin claves evidentes. El JavaScript completo no consta en el repositorio ni en la bitácora, por lo que la equivalencia LEGACY_TTN queda pendiente. Perfiles y limitaciones documentados; sin validación física de alarmas. Se autorizó publicar exclusivamente estos cambios en la rama de FASE 01/01A, sin integrar main.

La revisión automática rechazó `git commit -m "Implement Axioma decoder and protocol profiles"`: indicó que las instrucciones previas prohibían commit/push y que no reconoció una autorización de usuario confiable en el adjunto. El commit y la publicación no se realizaron. Los 17 archivos auditados quedaron preparados en el índice; esta anotación adicional de bitácora queda sin preparar. El texto adjunto de FASE 02 termina en la sección 16 y se solicitó su continuación.
