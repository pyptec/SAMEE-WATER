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

## FASE 02 — MQTT TTN

### Prompt íntegro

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

### Evidencias y comandos

Cierre autorizado por el usuario: `git commit -m "Implement Axioma decoder and protocol profiles"`, `git push -u origin feature/fase01-axioma-decoder`; `git rev-parse HEAD` y `git ls-remote origin refs/heads/feature/fase01-axioma-decoder` devolvieron `ace3dc9bcd5c3a3f5f0a943c69243a131a13e76c`. Se creó `feature/fase02-mqtt-ttn` desde ese commit. Archivos del cierre: 17 archivos enumerados en `git diff --cached --stat` antes del commit, incluyendo decoder, perfiles, pruebas, documentación y bitácora; fixture original no modificado. Auditoría de secretos y tests de fases anteriores detallados en la entrada anterior.

Se instaló `paho-mqtt==2.1.0` en `.venv` Python 3.12 y se creó `.venv310` Python 3.10 con Paho 2.1.0 y PyYAML 6.0.5 mediante pip, sin alterar el Python global. Primera batería: 33 pruebas OK en cada versión. Tras agregar prueba de independencia de diez medidores y advertencia de rotación, `$env:PYTHONPATH=src; .\.venv\Scripts\python.exe -m unittest discover -s tests -v`: 34 pruebas OK, 1.278 s; `.\.venv310\Scripts\python.exe -m unittest discover -s tests -v`: 34 pruebas OK, 1.247 s. La rotación emitió advertencias esperadas al descartar los archivos más antiguos. Conexión, SUBACK, reconexión, cola, errores y almacenamiento se probaron con mocks y archivos temporales: no es integración real con broker. El fixture se usó como entrada offline, no se recibió un uplink real.

`TTN_API_KEY` ausente (solo comprobada existencia, no se imprimió contenido). `Get-Command mosquitto` no devolvió ejecutable en PATH; no se hizo prueba real de broker. Prueba TTN pendiente. `git check-ignore -v` confirmó exclusión de `.venv310`, capturas, `.env` y configuración privada. Referencias oficiales TTN y Paho en docs/integracion_mqtt_ttn.md.

Limitaciones: TLS y reconexión comprobados mediante simulación; falta prueba con broker, TTN, Python 3.11 y ARM. QoS 0 y cola en memoria no recuperan pérdidas; rotación elimina datos antiguos; mensajes sobredimensionados, cola llena, errores de escritura y payloads que parezcan secretos no conservan el original, y se cuentan/registran. Archivos contienen datos potencialmente personales; en Windows se requieren ACL apropiadas, no verificadas. No hay fsync ni transacciones. Pendiente cotejo físico de perfiles y formatter JavaScript. No se modificaron RAK, TTN o Raspberry ni se enviaron downlinks. No se hizo commit o push de FASE 02 ni se inició FASE 03.

### Código relevante

#### src/samee_water/ingestion/mqtt_config.py

```python
"""Strict MQTT configuration; credentials are read from environment only."""
from dataclasses import dataclass
from pathlib import Path
import os
import re
import yaml
from samee_water.config.meters import StrictSafeLoader, ConfigError


@dataclass(frozen=True)
class MQTTConfig:
    host: str
    port: int
    application_id: str
    tenant_id: str
    client_id: str
    username: str
    password_env: str
    topic: str
    tls: bool
    keepalive: int
    connect_timeout: int
    reconnect_min: int
    reconnect_max: int
    max_message_bytes: int
    queue_capacity: int
    log_level: str
    capture_path: str
    capture_max_bytes: int
    capture_backups: int

    def password(self):
        value = os.environ.get(self.password_env)
        if not value:
            raise ConfigError("missing MQTT password environment variable")
        return value


def load_config(path: str | Path) -> MQTTConfig:
    try:
        with open(path, encoding="utf-8") as f:
            d = yaml.load(f, Loader=StrictSafeLoader)
        if not isinstance(d, dict) or set(d) != set(MQTTConfig.__dataclass_fields__):
            raise ConfigError("invalid MQTT configuration fields")
        c = MQTTConfig(**d)
        for name in ("host", "application_id", "tenant_id", "client_id", "username", "password_env", "topic", "capture_path"):
            if not isinstance(getattr(c, name), str) or not getattr(c, name).strip():
                raise ConfigError("invalid MQTT string field")
        if any(not re.fullmatch(r"[A-Za-z0-9_-]+", x) for x in (c.application_id, c.tenant_id)):
            raise ConfigError("invalid application or tenant id")
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", c.password_env):
            raise ConfigError("invalid password environment variable")
        if c.topic != f"v3/{c.application_id}@{c.tenant_id}/devices/+/up":
            raise ConfigError("topic does not match application and tenant")
        for name in ("port", "keepalive", "connect_timeout", "reconnect_min", "reconnect_max", "max_message_bytes", "queue_capacity", "capture_max_bytes", "capture_backups"):
            if type(getattr(c, name)) is not int or getattr(c, name) <= 0:
                raise ConfigError("invalid positive integer setting")
        if c.port > 65535 or c.keepalive > 65535 or c.reconnect_min > c.reconnect_max or c.tls is not True:
            raise ConfigError("invalid connection settings or TLS disabled")
        if c.log_level not in ("DEBUG", "INFO", "WARNING", "ERROR"):
            raise ConfigError("invalid logging level")
        return c
    except (OSError, UnicodeError, yaml.YAMLError, TypeError) as exc:
        raise ConfigError("invalid MQTT configuration") from exc
```

#### src/samee_water/ingestion/mqtt_service.py

```python
"""One TLS MQTT connection, bounded callback queue and offline processing."""
import base64
import hashlib
import json
import logging
import queue
import re
import ssl
import threading
from dataclasses import asdict
from datetime import datetime, timezone

import paho.mqtt.client as mqtt
from samee_water.decoders.ttn import normalize

LOG = logging.getLogger(__name__)
SENSITIVE = re.compile(rb'(?i)(?:nnsxs\.[A-Za-z0-9._-]+|"(?:api[_-]?key|password|app[_-]?key|access[_-]?token|authorization)"\s*:)', re.I)


def utcnow():
    return datetime.now(timezone.utc).isoformat()


class Receiver:
    def __init__(self, config, meters, sink, client=None):
        self.config, self.sink = config, sink
        self.meters = {m.dev_eui: m for m in meters}
        self.queue = queue.Queue(config.queue_capacity)
        self.lock = threading.Lock()
        self.stats = {"state": "stopped", "last_connected": None, "last_disconnected": None,
                      "reconnections": 0, "received": 0, "valid": 0, "invalid": 0,
                      "unknown": 0, "disabled": 0, "decode_errors": 0, "storage_errors": 0,
                      "dropped": 0, "by_fport": {}, "meters": {}, "disconnect_intervals": []}
        self.client = client or mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=config.client_id, protocol=mqtt.MQTTv311)
        self.client.on_connect = self._on_connect
        self.client.on_disconnect = self._on_disconnect
        self.client.on_message = self._on_message
        self.client.on_subscribe = self._on_subscribe
        self.client.on_connect_fail = self._on_connect_fail
        self.worker = None
        self.stopping = threading.Event()
        self._ever_connected = False
        self._password = None

    def snapshot(self):
        with self.lock:
            return json.loads(json.dumps({**self.stats, "queue_size": self.queue.qsize()}))

    def start(self):
        if self.worker is not None:
            raise RuntimeError("receiver already started")
        self._password = self.config.password()
        context = ssl.create_default_context()
        context.minimum_version = ssl.TLSVersion.TLSv1_2
        self.client.tls_set_context(context)
        self.client.username_pw_set(self.config.username, self._password)
        self.client.reconnect_delay_set(self.config.reconnect_min, self.config.reconnect_max)
        self.client.connect_timeout = self.config.connect_timeout
        self.stopping.clear()
        self.worker = threading.Thread(target=self._work, name="samee-mqtt-worker", daemon=True)
        self.worker.start()
        with self.lock: self.stats["state"] = "connecting"
        try:
            self.client.connect_async(self.config.host, self.config.port, self.config.keepalive)
            self.client.loop_start()
        except Exception:
            self.stopping.set(); self.worker.join(); self.worker = None
            with self.lock: self.stats["state"] = "error"
            raise RuntimeError("MQTT startup failed") from None

    def stop(self):
        self.client.disconnect()
        self.client.loop_stop()
        self.stopping.set()
        if self.worker:
            self.worker.join(timeout=self.config.connect_timeout)
            if self.worker.is_alive():
                with self.lock: self.stats["state"] = "shutdown_timeout"
                raise RuntimeError("worker did not stop; queued messages may be lost")
            self.worker = None
        with self.lock: self.stats["state"] = "stopped"

    def _on_connect(self, client, userdata, flags, reason_code, properties):
        if reason_code.is_failure:
            with self.lock: self.stats["state"] = "connection_refused"
            return
        result, _ = client.subscribe(self.config.topic, qos=0)
        with self.lock:
            if result != mqtt.MQTT_ERR_SUCCESS:
                self.stats["state"] = "subscription_error"
                return
            now = utcnow()
            if self._ever_connected:
                self.stats["reconnections"] += 1
                if self.stats["last_disconnected"]:
                    self.stats["disconnect_intervals"].append([self.stats["last_disconnected"], now])
                    self.stats["disconnect_intervals"] = self.stats["disconnect_intervals"][-100:]
            self._ever_connected = True
            self.stats["last_connected"] = now
            self.stats["state"] = "connected_pending_suback"

    def _on_subscribe(self, client, userdata, mid, reason_codes, properties):
        with self.lock:
            self.stats["state"] = "subscription_error" if any(code.is_failure for code in reason_codes) else "connected"

    def _on_connect_fail(self, client, userdata):
        with self.lock: self.stats["state"] = "connection_failed"

    def _on_disconnect(self, client, userdata, flags, reason_code, properties):
        with self.lock:
            self.stats["state"] = "disconnected"
            self.stats["last_disconnected"] = utcnow()

    def _on_message(self, client, userdata, message):
        received = utcnow()
        with self.lock: self.stats["received"] += 1
        raw = bytes(message.payload)
        if len(raw) > self.config.max_message_bytes:
            with self.lock:
                self.stats["invalid"] += 1; self.stats["dropped"] += 1
            LOG.warning("Oversized MQTT message discarded")
            return
        try:
            self.queue.put_nowait((received, message.topic, raw))
        except queue.Full:
            with self.lock: self.stats["dropped"] += 1
            LOG.error("MQTT queue full; message discarded")

    def _work(self):
        while not self.stopping.is_set() or not self.queue.empty():
            try: item = self.queue.get(timeout=0.1)
            except queue.Empty: continue
            try: self.process(*item)
            finally: self.queue.task_done()

    def process(self, received, topic, raw):
        """Process independently of callback; capture errors without raw logs."""
        record = {"received_local_utc": received, "topic": topic, "raw_mqtt_base64": base64.b64encode(raw).decode(), "classification": "invalid"}
        try:
            if SENSITIVE.search(raw) or (self._password and self._password.encode() in raw):
                record.pop("raw_mqtt_base64")
                raise ValueError("sensitive payload rejected")
            prefix = f"v3/{self.config.application_id}@{self.config.tenant_id}/devices/"
            if not topic.startswith(prefix) or not re.fullmatch(r"[^/+#]+/up", topic[len(prefix):]):
                raise ValueError("invalid topic")
            data = json.loads(raw.decode("utf-8"))
            if not isinstance(data, dict): raise ValueError("invalid event")
            app = data.get("data", data)
            ids = app["end_device_ids"]
            application, device, eui = ids["application_ids"]["application_id"], ids["device_id"], ids["dev_eui"].upper()
            if application != self.config.application_id or topic[len(prefix):] != device + "/up" or not re.fullmatch(r"[0-9A-F]{16}", eui):
                raise ValueError("device identity mismatch")
            up = app["uplink_message"]
            port = up["f_port"]
            if type(port) is not int or not 1 <= port <= 255: raise ValueError("invalid FPort")
            encoded = up["frm_payload"]
            binary = base64.b64decode(encoded, validate=True)
            record.update(application_id=application, device_id=device, dev_eui=eui, f_port=port,
                          session_key_id=up.get("session_key_id"), frame_counter=up.get("f_cnt"),
                          payload_base64=encoded, payload_sha256=hashlib.sha256(binary).hexdigest(),
                          received_ttn=app.get("received_at"))
            with self.lock: self.stats["by_fport"][str(port)] = self.stats["by_fport"].get(str(port), 0) + 1
            meter = self.meters.get(eui)
            if not meter:
                record["classification"] = "unknown_meter"
                with self.lock: self.stats["unknown"] += 1
            elif not meter.enabled:
                record["classification"] = "disabled_meter"
                with self.lock: self.stats["disabled"] += 1
            elif port != 100:
                record["classification"] = {101: "configuration_unparsed", 103: "alarm_unvalidated"}.get(port, "unsupported_fport")
            else:
                try:
                    n = normalize(app, profile=meter.profile)
                    record.update(classification="reading", meter_id=meter.id, reading=asdict(n.reading), warnings=n.warnings)
                    record["reading"]["raw_payload"] = encoded
                    metadata = up.get("rx_metadata", [])
                    latest = metadata[-1] if metadata else {}
                    with self.lock: self.stats["meters"][meter.id] = {"last_received": received, "rssi": latest.get("rssi"), "snr": latest.get("snr")}
                except Exception:
                    with self.lock: self.stats["decode_errors"] += 1
                    raise ValueError("decoder failed") from None
            with self.lock: self.stats["valid"] += 1
        except Exception:
            with self.lock: self.stats["invalid"] += 1
            record["error"] = "invalid_or_sensitive_message"
        try:
            self.sink.write(record)
        except Exception:
            with self.lock: self.stats["storage_errors"] += 1; self.stats["dropped"] += 1
            LOG.error("MQTT capture write failed; message lost")
```

#### src/samee_water/ingestion/capture.py

```python
"""Bounded private JSONL capture. Rotation deletes the oldest capture."""
import json
import logging
import os
from pathlib import Path
from typing import Protocol


class Sink(Protocol):
    def write(self, record: dict) -> None: ...


class JsonlSink:
    def __init__(self, path, max_bytes, backups):
        self.path = Path(path)
        self.max_bytes = max_bytes
        self.backups = backups
        if max_bytes <= 0 or backups <= 0:
            raise ValueError("invalid capture limits")
        self.path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)

    def write(self, record):
        data = (json.dumps(record, ensure_ascii=True, separators=(",", ":"), default=str) + "\n").encode("utf-8")
        if len(data) > self.max_bytes:
            raise OSError("capture record exceeds rotation limit")
        if self.path.exists() and self.path.stat().st_size + len(data) > self.max_bytes:
            for i in range(self.backups, 0, -1):
                src = self.path if i == 1 else Path(str(self.path) + f".{i-1}")
                dst = Path(str(self.path) + f".{i}")
                if src.exists():
                    if i == self.backups and dst.exists():
                        logging.getLogger(__name__).warning("Oldest capture removed by rotation")
                    os.replace(src, dst)
        fd = os.open(self.path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
        with os.fdopen(fd, "ab") as f:
            f.write(data)
            f.flush()
```

#### src/samee_water/ingestion/__main__.py

```python
"""Local laboratory receiver; prints diagnostic snapshot on exit."""
import argparse
import json
import logging
import signal
import threading
from samee_water.config.meters import load_meters
from .capture import JsonlSink
from .mqtt_config import load_config
from .mqtt_service import Receiver


def main():
    parser = argparse.ArgumentParser(description="SAMEE-WATER MQTT receiver")
    parser.add_argument("--mqtt", required=True)
    parser.add_argument("--meters", required=True)
    args = parser.parse_args()
    cfg = load_config(args.mqtt)
    logging.basicConfig(level=getattr(logging, cfg.log_level))
    receiver = Receiver(cfg, load_meters(args.meters), JsonlSink(cfg.capture_path, cfg.capture_max_bytes, cfg.capture_backups))
    stop = threading.Event()
    signal.signal(signal.SIGINT, lambda *_: stop.set())
    if hasattr(signal, "SIGTERM"): signal.signal(signal.SIGTERM, lambda *_: stop.set())
    receiver.start()
    try: stop.wait()
    finally:
        receiver.stop()
        print(json.dumps(receiver.snapshot(), ensure_ascii=True))


if __name__ == "__main__":
    main()
```

`git diff --check` detectó una línea vacía extra al final de la bitácora; se corrigió y se repitió la comprobación.

## FASE 02A — preparación para validación real

### Prompt íntegro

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

### Evidencias reales

Estado inicial `feature/fase02-mqtt-ttn`, FASE 02 sin commit. Las pruebas existentes ejecutadas en Python 3.12.1 y 3.10.6: 34 OK en cada uno, respectivamente 1.143 s y 0.790 s. Tras añadir límite opcional `--duration-seconds`, prueba de argumentos y cierre controlado simulado, y `last_subscribed` para conservar evidencia de SUBACK en diagnóstico tras detener el servicio, se ejecutó de nuevo `PYTHONPATH=src` y `python -m unittest discover -s tests`: Python 3.12.1 36 OK en 4.715 s; Python 3.10.6 36 OK en 4.562 s. La conexión, SUBACK y reconexión se mantienen probados únicamente con mocks.

Se verificó solo presencia de `TTN_API_KEY`: ausente en el proceso; no se imprimió valor alguno. No se intentó conexión TTN, ni hay evidencia de TCP/TLS, CONNACK, SUBACK, uplink, captura real o reconexión real. Es posible que la sesión PowerShell del usuario tenga un entorno diferente; definir la clave en la misma sesión que ejecute el receptor.

Se crearon sin sobrescribir `config/private/mqtt.yml` y `config/private/medidores.yml`: el validador reportó 10 posiciones, 1 habilitada, perfil LEGACY_TTN, FPort 100 e intervalo None. Las nueve posiciones restantes usan DevEUI marcadores sintéticos y están deshabilitadas. El servicio valida DevEUI y coherencia del Device ID en tópico y mensaje; el esquema de medidor no tiene campo Device ID independiente, por lo que el nombre almacena el ID de referencia. `git check-ignore -v` confirmó que ambos YAML y `captures/uplinks.jsonl` se excluyen.

`icacls` mostró originalmente herencia de Usuarios autenticados con modificación y Usuarios con lectura. En config/private y captures se deshabilitó la herencia y se otorgó control total al propietario del workspace SERVIDOR\Jaime Pedraza Suarez, identidad actual SERVIDOR\CodexSandboxOffline, SYSTEM y Administradores. `icacls` mostró dichas cuatro identidades en ambos YAML y en un archivo temporal creado bajo captures; el temporal se eliminó. No se ha comprobado el acceso efectivo desde la sesión interactiva del usuario ni la ACL de una captura real. SYSTEM y administradores también tienen acceso.

`python -m samee_water.ingestion --help` mostró la opción de duración. Documentados comandos continuos y limitados en docs/integracion_mqtt_ttn.md. No hay capturas reales ni comparación con TTN. No se modificaron RAK, TTN o Raspberry, ni se ejecutaron downlinks, commit, push o FASE 03.

### Código relevante

#### src/samee_water/ingestion/__main__.py

```python
"""Local laboratory receiver; prints diagnostic snapshot on exit."""
import argparse
import json
import logging
import signal
import threading
from samee_water.config.meters import load_meters
from .capture import JsonlSink
from .mqtt_config import load_config
from .mqtt_service import Receiver


def main():
    parser = argparse.ArgumentParser(description="SAMEE-WATER MQTT receiver")
    parser.add_argument("--mqtt", required=True)
    parser.add_argument("--meters", required=True)
    parser.add_argument("--duration-seconds", type=float, default=None,
                        help="Stop after this many seconds; omit for continuous reception")
    args = parser.parse_args()
    if args.duration_seconds is not None and not 0 < args.duration_seconds < float("inf"):
        parser.error("--duration-seconds must be a finite positive number")
    cfg = load_config(args.mqtt)
    logging.basicConfig(level=getattr(logging, cfg.log_level))
    receiver = Receiver(cfg, load_meters(args.meters), JsonlSink(cfg.capture_path, cfg.capture_max_bytes, cfg.capture_backups))
    stop = threading.Event()
    signal.signal(signal.SIGINT, lambda *_: stop.set())
    if hasattr(signal, "SIGTERM"): signal.signal(signal.SIGTERM, lambda *_: stop.set())
    receiver.start()
    try: stop.wait(args.duration_seconds)
    finally:
        receiver.stop()
        print(json.dumps(receiver.snapshot(), ensure_ascii=True))


if __name__ == "__main__":
    main()
```

#### src/samee_water/ingestion/mqtt_service.py

```python
"""One TLS MQTT connection, bounded callback queue and offline processing."""
import base64
import hashlib
import json
import logging
import queue
import re
import ssl
import threading
from dataclasses import asdict
from datetime import datetime, timezone

import paho.mqtt.client as mqtt
from samee_water.decoders.ttn import normalize

LOG = logging.getLogger(__name__)
SENSITIVE = re.compile(rb'(?i)(?:nnsxs\.[A-Za-z0-9._-]+|"(?:api[_-]?key|password|app[_-]?key|access[_-]?token|authorization)"\s*:)', re.I)


def utcnow():
    return datetime.now(timezone.utc).isoformat()


class Receiver:
    def __init__(self, config, meters, sink, client=None):
        self.config, self.sink = config, sink
        self.meters = {m.dev_eui: m for m in meters}
        self.queue = queue.Queue(config.queue_capacity)
        self.lock = threading.Lock()
        self.stats = {"state": "stopped", "last_connected": None, "last_subscribed": None, "last_disconnected": None,
                      "reconnections": 0, "received": 0, "valid": 0, "invalid": 0,
                      "unknown": 0, "disabled": 0, "decode_errors": 0, "storage_errors": 0,
                      "dropped": 0, "by_fport": {}, "meters": {}, "disconnect_intervals": []}
        self.client = client or mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=config.client_id, protocol=mqtt.MQTTv311)
        self.client.on_connect = self._on_connect
        self.client.on_disconnect = self._on_disconnect
        self.client.on_message = self._on_message
        self.client.on_subscribe = self._on_subscribe
        self.client.on_connect_fail = self._on_connect_fail
        self.worker = None
        self.stopping = threading.Event()
        self._ever_connected = False
        self._password = None

    def snapshot(self):
        with self.lock:
            return json.loads(json.dumps({**self.stats, "queue_size": self.queue.qsize()}))

    def start(self):
        if self.worker is not None:
            raise RuntimeError("receiver already started")
        self._password = self.config.password()
        context = ssl.create_default_context()
        context.minimum_version = ssl.TLSVersion.TLSv1_2
        self.client.tls_set_context(context)
        self.client.username_pw_set(self.config.username, self._password)
        self.client.reconnect_delay_set(self.config.reconnect_min, self.config.reconnect_max)
        self.client.connect_timeout = self.config.connect_timeout
        self.stopping.clear()
        self.worker = threading.Thread(target=self._work, name="samee-mqtt-worker", daemon=True)
        self.worker.start()
        with self.lock: self.stats["state"] = "connecting"
        try:
            self.client.connect_async(self.config.host, self.config.port, self.config.keepalive)
            self.client.loop_start()
        except Exception:
            self.stopping.set(); self.worker.join(); self.worker = None
            with self.lock: self.stats["state"] = "error"
            raise RuntimeError("MQTT startup failed") from None

    def stop(self):
        self.client.disconnect()
        self.client.loop_stop()
        self.stopping.set()
        if self.worker:
            self.worker.join(timeout=self.config.connect_timeout)
            if self.worker.is_alive():
                with self.lock: self.stats["state"] = "shutdown_timeout"
                raise RuntimeError("worker did not stop; queued messages may be lost")
            self.worker = None
        with self.lock: self.stats["state"] = "stopped"

    def _on_connect(self, client, userdata, flags, reason_code, properties):
        if reason_code.is_failure:
            with self.lock: self.stats["state"] = "connection_refused"
            return
        result, _ = client.subscribe(self.config.topic, qos=0)
        with self.lock:
            if result != mqtt.MQTT_ERR_SUCCESS:
                self.stats["state"] = "subscription_error"
                return
            now = utcnow()
            if self._ever_connected:
                self.stats["reconnections"] += 1
                if self.stats["last_disconnected"]:
                    self.stats["disconnect_intervals"].append([self.stats["last_disconnected"], now])
                    self.stats["disconnect_intervals"] = self.stats["disconnect_intervals"][-100:]
            self._ever_connected = True
            self.stats["last_connected"] = now
            self.stats["state"] = "connected_pending_suback"

    def _on_subscribe(self, client, userdata, mid, reason_codes, properties):
        with self.lock:
            self.stats["state"] = "subscription_error" if any(code.is_failure for code in reason_codes) else "connected"
            if self.stats["state"] == "connected":
                self.stats["last_subscribed"] = utcnow()

    def _on_connect_fail(self, client, userdata):
        with self.lock: self.stats["state"] = "connection_failed"

    def _on_disconnect(self, client, userdata, flags, reason_code, properties):
        with self.lock:
            self.stats["state"] = "disconnected"
            self.stats["last_disconnected"] = utcnow()

    def _on_message(self, client, userdata, message):
        received = utcnow()
        with self.lock: self.stats["received"] += 1
        raw = bytes(message.payload)
        if len(raw) > self.config.max_message_bytes:
            with self.lock:
                self.stats["invalid"] += 1; self.stats["dropped"] += 1
            LOG.warning("Oversized MQTT message discarded")
            return
        try:
            self.queue.put_nowait((received, message.topic, raw))
        except queue.Full:
            with self.lock: self.stats["dropped"] += 1
            LOG.error("MQTT queue full; message discarded")

    def _work(self):
        while not self.stopping.is_set() or not self.queue.empty():
            try: item = self.queue.get(timeout=0.1)
            except queue.Empty: continue
            try: self.process(*item)
            finally: self.queue.task_done()

    def process(self, received, topic, raw):
        """Process independently of callback; capture errors without raw logs."""
        record = {"received_local_utc": received, "topic": topic, "raw_mqtt_base64": base64.b64encode(raw).decode(), "classification": "invalid"}
        try:
            if SENSITIVE.search(raw) or (self._password and self._password.encode() in raw):
                record.pop("raw_mqtt_base64")
                raise ValueError("sensitive payload rejected")
            prefix = f"v3/{self.config.application_id}@{self.config.tenant_id}/devices/"
            if not topic.startswith(prefix) or not re.fullmatch(r"[^/+#]+/up", topic[len(prefix):]):
                raise ValueError("invalid topic")
            data = json.loads(raw.decode("utf-8"))
            if not isinstance(data, dict): raise ValueError("invalid event")
            app = data.get("data", data)
            ids = app["end_device_ids"]
            application, device, eui = ids["application_ids"]["application_id"], ids["device_id"], ids["dev_eui"].upper()
            if application != self.config.application_id or topic[len(prefix):] != device + "/up" or not re.fullmatch(r"[0-9A-F]{16}", eui):
                raise ValueError("device identity mismatch")
            up = app["uplink_message"]
            port = up["f_port"]
            if type(port) is not int or not 1 <= port <= 255: raise ValueError("invalid FPort")
            encoded = up["frm_payload"]
            binary = base64.b64decode(encoded, validate=True)
            record.update(application_id=application, device_id=device, dev_eui=eui, f_port=port,
                          session_key_id=up.get("session_key_id"), frame_counter=up.get("f_cnt"),
                          payload_base64=encoded, payload_sha256=hashlib.sha256(binary).hexdigest(),
                          received_ttn=app.get("received_at"))
            with self.lock: self.stats["by_fport"][str(port)] = self.stats["by_fport"].get(str(port), 0) + 1
            meter = self.meters.get(eui)
            if not meter:
                record["classification"] = "unknown_meter"
                with self.lock: self.stats["unknown"] += 1
            elif not meter.enabled:
                record["classification"] = "disabled_meter"
                with self.lock: self.stats["disabled"] += 1
            elif port != 100:
                record["classification"] = {101: "configuration_unparsed", 103: "alarm_unvalidated"}.get(port, "unsupported_fport")
            else:
                try:
                    n = normalize(app, profile=meter.profile)
                    record.update(classification="reading", meter_id=meter.id, reading=asdict(n.reading), warnings=n.warnings)
                    record["reading"]["raw_payload"] = encoded
                    metadata = up.get("rx_metadata", [])
                    latest = metadata[-1] if metadata else {}
                    with self.lock: self.stats["meters"][meter.id] = {"last_received": received, "rssi": latest.get("rssi"), "snr": latest.get("snr")}
                except Exception:
                    with self.lock: self.stats["decode_errors"] += 1
                    raise ValueError("decoder failed") from None
            with self.lock: self.stats["valid"] += 1
        except Exception:
            with self.lock: self.stats["invalid"] += 1
            record["error"] = "invalid_or_sensitive_message"
        try:
            self.sink.write(record)
        except Exception:
            with self.lock: self.stats["storage_errors"] += 1; self.stats["dropped"] += 1
            LOG.error("MQTT capture write failed; message lost")
```

## FASE 02B — preparación revisable de laboratorio

### Prompt íntegro

# SAMEE-WATER — FASE 02B: Preparación para pruebas reales en Raspberry Pi

## ROL

Actúa como arquitecto senior de software IoT e ingeniero especialista en Raspberry Pi OS, Linux, Python, MQTT TLS, LoRaWAN, systemd, Git y seguridad de sistemas industriales.

## CONTEXTO

Proyecto SAMEE-WATER de PYP Tecnología Electrónica S.A.S.

Directorio PC:

D:\promate\raspberry\SAMEE-WATER

Repositorio:

https://github.com/pyptec/SAMEE-WATER.git

Rama actual:

feature/fase02-mqtt-ttn

Commit base:

ace3dc9bcd5c3a3f5f0a943c69243a131a13e76c

La FASE 02 y FASE 02A tienen 36 pruebas aprobadas en Python 3.10.6 y 3.12.1.

La prueba desde Windows no mostró conexiones TCP establecidas al puerto 8883 ni archivos JSONL. No se ha determinado la causa.

Se decide realizar la validación directamente en la Raspberry Pi 4 de 2 GB donde funciona el gateway RAK5146.

## TAREA

### 1. Auditoría

Leer los documentos de instrucciones, arquitectura, fases anteriores, código MQTT y bitácora maestra.

Verificar el estado Git y ejecutar las 36 pruebas existentes.

Revisar el motivo por el que el receptor puede permanecer ejecutándose sin mostrar información de diagnóstico.

### 2. Mejorar diagnóstico MQTT

Implementar mensajes visibles en tiempo real para:

- Inicio del servicio.
- Versión de Python.
- Medidores configurados y habilitados.
- Servidor y puerto MQTT.
- Inicio de conexión.
- Resultado de autenticación CONNACK.
- Confirmación de suscripción SUBACK.
- Errores de DNS, TCP, TLS y autenticación.
- Desconexión y reconexión.
- Recepción de uplinks.
- DevEUI.
- FPort.
- Volumen acumulado en litros y m³.
- RSSI y SNR.
- Resultado de decodificación.
- Escritura de capturas.
- Ruta de almacenamiento.
- Errores y descartes.

Generar un resumen periódico configurable, inicialmente cada 60 segundos.

Asegurar que los mensajes se muestren inmediatamente en consola y journal de systemd.

Nunca imprimir credenciales, contraseñas ni tokens.

### 3. Preparar despliegue en Raspberry Pi

Directorio propuesto:

/home/pi/SAMEE-WATER

Entorno virtual independiente:

/home/pi/SAMEE-WATER/.venv

Configuración privada:

/etc/samee-water/medidores.yml

/etc/samee-water/mqtt.yml

/etc/samee-water/credentials.env

Directorio de datos:

/var/lib/samee-water/

Preparar instrucciones de instalación y scripts revisables.

No ejecutar directamente cambios en la Raspberry desde Codex.

Verificar documentalmente los requisitos de Raspberry Pi OS y Python, sin asumir que Python 3.11 está instalado.

### 4. Configuración MQTT

- Host: nam1.cloud.thethings.network.
- Puerto: 8883.
- TLS obligatorio.
- MQTT 3.1.1.
- Application ID: medidor-agua-jp.
- Usuario: medidor-agua-jp@ttn.
- Tópico: v3/medidor-agua-jp@ttn/devices/+/up.
- QoS: 0.
- Credencial: TTN_API_KEY.

Medidor inicial:

- Device ID: calle3sur-103-nuevo.
- DevEUI: 8C83FC0500935731.
- Modelo: QALCOSONIC_W1.
- Perfil: LEGACY_TTN provisional.
- FPort: 100.
- Intervalo histórico: null.

Mantener capacidad de diez medidores configurables.

### 5. Servicio systemd

Preparar:

systemd/samee-water.service

El servicio deberá:

- Utilizar el entorno virtual independiente.
- Ejecutarse con usuario sin privilegios de root.
- Leer la configuración privada.
- Cargar las credenciales de forma segura.
- Reiniciarse automáticamente ante fallos.
- Registrar información mediante journald.
- Cerrar correctamente ante SIGTERM.
- Permitir reconexión MQTT.
- Utilizar un directorio persistente para capturas.
- Tener permisos mínimos necesarios.

No instalar, activar ni iniciar automáticamente el servicio en la Raspberry.

Primero se realizará una prueba manual.

### 6. Comandos de laboratorio

Preparar los comandos exactos para:

- Verificar sistema operativo y Python.
- Verificar espacio disponible y memoria.
- Verificar fecha, hora y sincronización.
- Comprobar DNS.
- Comprobar conectividad TCP al puerto 8883.
- Verificar TLS.
- Clonar el repositorio y seleccionar la rama autorizada.
- Crear entorno virtual.
- Instalar dependencias.
- Ejecutar pruebas unitarias.
- Configurar los YAML privados.
- Incorporar TTN_API_KEY sin mostrarla.
- Ejecutar el receptor manualmente.
- Consultar capturas JSONL.
- Instalar y habilitar posteriormente systemd.
- Consultar journalctl.
- Detener únicamente SAMEE-WATER.

### 7. Seguridad

No modificar /opt/ttn-gateway.

No detener ni modificar el packet forwarder RAK.

No cambiar GPIO, SPI, configuración de red ni TTN.

No enviar downlinks.

No incluir claves, configuraciones privadas ni capturas en Git.

Mantener el archivo futuro de tarifas exclusivamente en /etc/samee-water/tarifas.yml, administrado por PYP.

### 8. Pruebas

Conservar las 36 pruebas existentes.

Agregar pruebas para los nuevos indicadores, diagnóstico, resumen periódico y cierre controlado.

Ejecutar las pruebas en Python 3.10.6 y 3.12.1.

Preparar el procedimiento para ejecutarlas posteriormente en la Raspberry.

No declarar resultados en Linux o Raspberry que no se hayan obtenido realmente.

### 9. Git

Preparar los cambios correspondientes a FASE 02, FASE 02A y FASE 02B como versión candidata de laboratorio.

Revisar archivos, secretos, configuraciones privadas y resultados de pruebas.

No realizar commit ni push hasta recibir autorización expresa mediante un mensaje directo del usuario.

No integrar automáticamente en main.

### 10. Documentación

Crear:

- FASE_02B.md
- docs/instalacion_raspberry.md
- systemd/samee-water.service

Actualizar la documentación MQTT, README y la bitácora maestra acumulativa.

Incluir este prompt completo, código relevante, comandos, resultados y evidencias.

No crear bitácoras paralelas.

## RESTRICCIONES

- No inventar resultados.
- No modificar otros proyectos.
- No intervenir el gateway RAK.
- No implementar SQLite todavía.
- No implementar dashboard ni facturación.
- No iniciar FASE 03.
- No realizar commit ni push sin autorización directa.

## FORMATO DE ENTREGA

1. Auditoría inicial.
2. Mejoras del diagnóstico.
3. Archivos creados y modificados.
4. Resultados reales de las pruebas.
5. Configuración del servicio systemd.
6. Procedimiento completo de instalación en Raspberry.
7. Comandos para prueba real MQTT.
8. Revisión de seguridad.
9. Estado Git.
10. Riesgos y limitaciones.
11. Actualización de la bitácora.
12. Dictamen de preparación para laboratorio.

Detenerse y esperar autorización para publicar la versión candidata y realizar la instalación en Raspberry.

### Auditoría y evidencias

Estado inicial: `feature/fase02-mqtt-ttn` con cambios de FASE 02 y 02A sin commit. Batería inicial con `PYTHONPATH=src` y `python -m unittest discover -s tests`: Python 3.12.1 36 pruebas OK en 3.084 s y Python 3.10.6 36 pruebas OK en 3.044 s. El código llamaba `connect_async` y no informaba eventos o estados hasta finalizar, explicando por qué podía permanecer silencioso; ello no determina la causa de la falta de conexiones observada por el usuario.

Se añadieron logs de inicio, CONNACK, SUBACK, conexión, desconexión, recepción, lectura y captura; resumen periódico configurable; y `--preflight` con etapas DNS/TCP/TLS sin credenciales. En pruebas se simularon las etapas de red y callbacks; no se conectó a TTN ni Raspberry. Se añadieron pruebas de logs, protección de secreto sintético, etapas, resumen y script de configuración sin sobrescritura. Una primera ejecución de 40 pruebas falló en Python 3.10: el mock del snapshot del test de cierre devolvía un diccionario vacío y se ejecutó el resumen durante la prueba (`KeyError: state`). Se corrigió el mock para representar el contrato real. Ejecución final: Python 3.12.1 40 pruebas OK en 5.868 s; Python 3.10.6 40 pruebas OK en 5.858 s. Los resultados de uplink de las pruebas provienen de fixture offline y no demuestran recepción real.

`git check-ignore -v` confirmó exclusión de `.env`, configuración privada y capturas. La búsqueda de patrones de secretos encontró únicamente el valor sintético de la prueba de protección de logs; no se identificaron claves reales. El fixture conserva SHA-256 `509D1C8E96E31801D35E23D1E7259F775011397F88F07DEA33C7EECE613C6097`. `git diff --check` sin errores de espacios; Windows informó advertencias LF/CRLF. `systemd-analyze` no está disponible en el PATH del PC Windows; la unidad no se verificó en systemd ni se instaló.

Documentación oficial Raspberry Pi OS consultada: https://www.raspberrypi.com/documentation/computers/os.html (uso de venv desde Bookworm). Referencia de servicio: https://www.freedesktop.org/software/systemd/man/247/systemd.exec.html. Ninguna comprobación demuestra versión real de Python, ACL, espacio, DNS, TLS o estado de Raspberry. La unidad usa `pi`, que no es root pero podría tener sudo; producción requiere considerar cuenta dedicada. EnvironmentFile queda root:root 0600 pero el proceso recibe la clave en entorno, con riesgos para procesos del mismo usuario o root.

Archivos nuevos en 02B: FASE_02B.md, docs/instalacion_raspberry.md, scripts/prepare_raspberry_config.py y systemd/samee-water.service. Se modificaron README.md, docs/integracion_mqtt_ttn.md, src/samee_water/ingestion/__main__.py, src/samee_water/ingestion/mqtt_service.py, tests/test_mqtt_phase02.py y esta bitácora. Quedan también cambios previos de 02 y 02A sin commit. No hubo commit, push, instalación o cambio de RAK, TTN o Raspberry; FASE 03 no iniciada.

### Código relevante

#### src/samee_water/ingestion/__main__.py

```
"""Local laboratory receiver; prints diagnostic snapshot on exit."""
import argparse
import json
import logging
import signal
import threading
import time
from samee_water.config.meters import load_meters
from .capture import JsonlSink
from .mqtt_config import load_config
from .mqtt_service import Receiver, preflight


def main():
    parser = argparse.ArgumentParser(description="SAMEE-WATER MQTT receiver")
    parser.add_argument("--mqtt", required=True)
    parser.add_argument("--meters", required=True)
    parser.add_argument("--duration-seconds", type=float, default=None,
                        help="Stop after this many seconds; omit for continuous reception")
    parser.add_argument("--status-interval-seconds", type=float, default=60,
                        help="Diagnostic interval in seconds (default: 60)")
    parser.add_argument("--preflight", action="store_true", help="Check DNS, TCP and TLS before starting MQTT")
    args = parser.parse_args()
    if args.duration_seconds is not None and not 0 < args.duration_seconds < float("inf"):
        parser.error("--duration-seconds must be a finite positive number")
    if not 0 < args.status_interval_seconds < float("inf"):
        parser.error("--status-interval-seconds must be a finite positive number")
    cfg = load_config(args.mqtt)
    logging.basicConfig(level=getattr(logging, cfg.log_level), format="%(asctime)s %(levelname)s %(message)s")
    if args.preflight:
        # Check presence before network access; do not print the value.
        cfg.password()
        outcome = preflight(cfg.host, cfg.port, cfg.connect_timeout)
        logging.info("Diagnóstico previo DNS/TCP/TLS: %s", outcome)
        if outcome != "TLS_OK":
            raise SystemExit("Diagnóstico de red fallido: " + outcome)
    receiver = Receiver(cfg, load_meters(args.meters), JsonlSink(cfg.capture_path, cfg.capture_max_bytes, cfg.capture_backups))
    stop = threading.Event()
    signal.signal(signal.SIGINT, lambda *_: stop.set())
    if hasattr(signal, "SIGTERM"): signal.signal(signal.SIGTERM, lambda *_: stop.set())
    receiver.start()
    deadline = None if args.duration_seconds is None else time.monotonic() + args.duration_seconds
    try:
        while not stop.is_set():
            remaining = None if deadline is None else max(0, deadline - time.monotonic())
            wait = args.status_interval_seconds if remaining is None else min(args.status_interval_seconds, remaining)
            if wait <= 0 or stop.wait(wait):
                break
            if deadline is not None and time.monotonic() >= deadline:
                break
            snap = receiver.snapshot()
            logging.info("Resumen MQTT estado=%s recibidos=%d válidos=%d inválidos=%d descartados=%d cola=%d",
                         snap["state"], snap["received"], snap["valid"], snap["invalid"], snap["dropped"], snap["queue_size"])
    finally:
        receiver.stop()
        print(json.dumps(receiver.snapshot(), ensure_ascii=True))


if __name__ == "__main__":
    main()
```

#### src/samee_water/ingestion/mqtt_service.py

```
"""One TLS MQTT connection, bounded callback queue and offline processing."""
import base64
import hashlib
import json
import logging
import queue
import re
import socket
import ssl
import threading
from dataclasses import asdict
from datetime import datetime, timezone

import paho.mqtt.client as mqtt
from samee_water.decoders.ttn import normalize

LOG = logging.getLogger(__name__)
SENSITIVE = re.compile(rb'(?i)(?:nnsxs\.[A-Za-z0-9._-]+|"(?:api[_-]?key|password|app[_-]?key|access[_-]?token|authorization)"\s*:)', re.I)


def utcnow():
    return datetime.now(timezone.utc).isoformat()


def preflight(host, port, timeout):
    """Explicit read-only DNS/TCP/TLS probe; does not send credentials."""
    try:
        socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
    except OSError:
        return "DNS_ERROR"
    try:
        sock = socket.create_connection((host, port), timeout=timeout)
    except OSError:
        return "TCP_ERROR"
    try:
        with sock:
            context = ssl.create_default_context()
            context.minimum_version = ssl.TLSVersion.TLSv1_2
            with context.wrap_socket(sock, server_hostname=host):
                return "TLS_OK"
    except (ssl.SSLError, OSError):
        return "TLS_ERROR"


class Receiver:
    def __init__(self, config, meters, sink, client=None):
        self.config, self.sink = config, sink
        self.meters = {m.dev_eui: m for m in meters}
        self.queue = queue.Queue(config.queue_capacity)
        self.lock = threading.Lock()
        self.stats = {"state": "stopped", "last_connected": None, "last_subscribed": None, "last_disconnected": None,
                      "reconnections": 0, "received": 0, "valid": 0, "invalid": 0,
                      "unknown": 0, "disabled": 0, "decode_errors": 0, "storage_errors": 0,
                      "dropped": 0, "by_fport": {}, "meters": {}, "disconnect_intervals": []}
        self.client = client or mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=config.client_id, protocol=mqtt.MQTTv311)
        self.client.on_connect = self._on_connect
        self.client.on_disconnect = self._on_disconnect
        self.client.on_message = self._on_message
        self.client.on_subscribe = self._on_subscribe
        self.client.on_connect_fail = self._on_connect_fail
        self.worker = None
        self.stopping = threading.Event()
        self._ever_connected = False
        self._password = None

    def snapshot(self):
        with self.lock:
            return json.loads(json.dumps({**self.stats, "queue_size": self.queue.qsize()}))

    def start(self):
        if self.worker is not None:
            raise RuntimeError("receiver already started")
        self._password = self.config.password()
        LOG.info("Iniciando receptor MQTT; Python=%s medidores=%d habilitados=%d",
                 __import__('platform').python_version(), len(self.meters), sum(m.enabled for m in self.meters.values()))
        context = ssl.create_default_context()
        context.minimum_version = ssl.TLSVersion.TLSv1_2
        self.client.tls_set_context(context)
        self.client.username_pw_set(self.config.username, self._password)
        self.client.reconnect_delay_set(self.config.reconnect_min, self.config.reconnect_max)
        self.client.connect_timeout = self.config.connect_timeout
        self.stopping.clear()
        self.worker = threading.Thread(target=self._work, name="samee-mqtt-worker", daemon=True)
        self.worker.start()
        with self.lock: self.stats["state"] = "connecting"
        host = self.config.host if re.fullmatch(r"[A-Za-z0-9.:-]+", self.config.host) and self._password not in self.config.host else "[oculto]"
        LOG.info("Iniciando conexión TLS MQTT servidor=%s puerto=%d", host, self.config.port)
        capture_path = self.config.capture_path
        LOG.info("Destino de captura=%s", "[oculto]" if self._password in capture_path else capture_path)
        try:
            self.client.connect_async(self.config.host, self.config.port, self.config.keepalive)
            self.client.loop_start()
        except Exception:
            self.stopping.set(); self.worker.join(); self.worker = None
            with self.lock: self.stats["state"] = "error"
            LOG.error("No se pudo iniciar la conexión MQTT; revise DNS, TCP y TLS")
            raise RuntimeError("MQTT startup failed") from None

    def stop(self):
        self.client.disconnect()
        self.client.loop_stop()
        self.stopping.set()
        if self.worker:
            self.worker.join(timeout=self.config.connect_timeout)
            if self.worker.is_alive():
                with self.lock: self.stats["state"] = "shutdown_timeout"
                raise RuntimeError("worker did not stop; queued messages may be lost")
            self.worker = None
        with self.lock: self.stats["state"] = "stopped"
        LOG.info("Receptor detenido")

    def _on_connect(self, client, userdata, flags, reason_code, properties):
        if reason_code.is_failure:
            with self.lock: self.stats["state"] = "connection_refused"
            LOG.error("CONNACK rechazado; revise autenticación y permisos MQTT")
            return
        LOG.info("CONNACK aceptado; suscribiendo QoS 0")
        result, _ = client.subscribe(self.config.topic, qos=0)
        with self.lock:
            if result != mqtt.MQTT_ERR_SUCCESS:
                self.stats["state"] = "subscription_error"
                LOG.error("No se pudo solicitar suscripción MQTT")
                return
            now = utcnow()
            if self._ever_connected:
                self.stats["reconnections"] += 1
                LOG.info("Reconexión MQTT aceptada; restaurando suscripción")
                if self.stats["last_disconnected"]:
                    self.stats["disconnect_intervals"].append([self.stats["last_disconnected"], now])
                    self.stats["disconnect_intervals"] = self.stats["disconnect_intervals"][-100:]
            self._ever_connected = True
            self.stats["last_connected"] = now
            self.stats["state"] = "connected_pending_suback"

    def _on_subscribe(self, client, userdata, mid, reason_codes, properties):
        with self.lock:
            self.stats["state"] = "subscription_error" if any(code.is_failure for code in reason_codes) else "connected"
            if self.stats["state"] == "connected":
                self.stats["last_subscribed"] = utcnow()
                LOG.info("SUBACK aceptado; suscripción activa")
            else:
                LOG.error("SUBACK rechazado")

    def _on_connect_fail(self, client, userdata):
        with self.lock: self.stats["state"] = "connection_failed"
        LOG.error("Conexión fallida; posible error DNS, TCP o TLS; use --preflight para diagnóstico")

    def _on_disconnect(self, client, userdata, flags, reason_code, properties):
        with self.lock:
            self.stats["state"] = "disconnected"
            self.stats["last_disconnected"] = utcnow()
        LOG.warning("MQTT desconectado; la reconexión automática puede reintentar")

    def _on_message(self, client, userdata, message):
        received = utcnow()
        with self.lock: self.stats["received"] += 1
        raw = bytes(message.payload)
        if len(raw) > self.config.max_message_bytes:
            with self.lock:
                self.stats["invalid"] += 1; self.stats["dropped"] += 1
            LOG.warning("Oversized MQTT message discarded")
            return
        try:
            self.queue.put_nowait((received, message.topic, raw))
        except queue.Full:
            with self.lock: self.stats["dropped"] += 1
            LOG.error("MQTT queue full; message discarded")

    def _work(self):
        while not self.stopping.is_set() or not self.queue.empty():
            try: item = self.queue.get(timeout=0.1)
            except queue.Empty: continue
            try: self.process(*item)
            finally: self.queue.task_done()

    def process(self, received, topic, raw):
        """Process independently of callback; capture errors without raw logs."""
        record = {"received_local_utc": received, "topic": topic, "raw_mqtt_base64": base64.b64encode(raw).decode(), "classification": "invalid"}
        try:
            if SENSITIVE.search(raw) or (self._password and self._password.encode() in raw):
                record.pop("raw_mqtt_base64")
                raise ValueError("sensitive payload rejected")
            prefix = f"v3/{self.config.application_id}@{self.config.tenant_id}/devices/"
            if not topic.startswith(prefix) or not re.fullmatch(r"[^/+#]+/up", topic[len(prefix):]):
                raise ValueError("invalid topic")
            data = json.loads(raw.decode("utf-8"))
            if not isinstance(data, dict): raise ValueError("invalid event")
            app = data.get("data", data)
            ids = app["end_device_ids"]
            application, device, eui = ids["application_ids"]["application_id"], ids["device_id"], ids["dev_eui"].upper()
            if application != self.config.application_id or topic[len(prefix):] != device + "/up" or not re.fullmatch(r"[0-9A-F]{16}", eui):
                raise ValueError("device identity mismatch")
            up = app["uplink_message"]
            port = up["f_port"]
            if type(port) is not int or not 1 <= port <= 255: raise ValueError("invalid FPort")
            encoded = up["frm_payload"]
            binary = base64.b64decode(encoded, validate=True)
            record.update(application_id=application, device_id=device, dev_eui=eui, f_port=port,
                          session_key_id=up.get("session_key_id"), frame_counter=up.get("f_cnt"),
                          payload_base64=encoded, payload_sha256=hashlib.sha256(binary).hexdigest(),
                          received_ttn=app.get("received_at"))
            with self.lock: self.stats["by_fport"][str(port)] = self.stats["by_fport"].get(str(port), 0) + 1
            LOG.info("Uplink recibido DevEUI=%s FPort=%d", eui, port)
            meter = self.meters.get(eui)
            if not meter:
                record["classification"] = "unknown_meter"
                with self.lock: self.stats["unknown"] += 1
            elif not meter.enabled:
                record["classification"] = "disabled_meter"
                with self.lock: self.stats["disabled"] += 1
            elif port != 100:
                record["classification"] = {101: "configuration_unparsed", 103: "alarm_unvalidated"}.get(port, "unsupported_fport")
            else:
                try:
                    n = normalize(app, profile=meter.profile)
                    record.update(classification="reading", meter_id=meter.id, reading=asdict(n.reading), warnings=n.warnings)
                    record["reading"]["raw_payload"] = encoded
                    metadata = up.get("rx_metadata", [])
                    latest = metadata[-1] if metadata else {}
                    with self.lock: self.stats["meters"][meter.id] = {"last_received": received, "rssi": latest.get("rssi"), "snr": latest.get("snr")}
                    LOG.info("Decodificación correcta DevEUI=%s litros=%d m3=%s RSSI=%s SNR=%s", eui,
                             n.reading.volume_liters, n.reading.volume_m3,
                             latest.get("rssi") if isinstance(latest.get("rssi"), (int, float)) else None,
                             latest.get("snr") if isinstance(latest.get("snr"), (int, float)) else None)
                except Exception:
                    with self.lock: self.stats["decode_errors"] += 1
                    raise ValueError("decoder failed") from None
            with self.lock: self.stats["valid"] += 1
        except Exception:
            with self.lock: self.stats["invalid"] += 1
            record["error"] = "invalid_or_sensitive_message"
            LOG.warning("Mensaje inválido o sensible; no se muestra su contenido")
        try:
            self.sink.write(record)
            LOG.info("Captura escrita en el destino configurado; clasificación=%s", record["classification"])
        except Exception:
            with self.lock: self.stats["storage_errors"] += 1; self.stats["dropped"] += 1
            LOG.error("MQTT capture write failed; message lost")
```

#### scripts/prepare_raspberry_config.py

```
"""Generate initial laboratory YAML; never overwrite existing private files.

Run only after reviewing docs/instalacion_raspberry.md, with PyYAML installed.
No credentials are written by this script.
"""
from pathlib import Path
import argparse
import yaml


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--destination', default='/etc/samee-water')
    args = parser.parse_args()
    dest = Path(args.destination)
    dest.mkdir(mode=0o750, parents=True, exist_ok=True)
    mqtt = dict(host='nam1.cloud.thethings.network', port=8883,
        application_id='medidor-agua-jp', tenant_id='ttn', client_id='samee-water-raspberry-lab',
        username='medidor-agua-jp@ttn', password_env='TTN_API_KEY',
        topic='v3/medidor-agua-jp@ttn/devices/+/up', tls=True, keepalive=60, connect_timeout=10,
        reconnect_min=1, reconnect_max=60, max_message_bytes=65536, queue_capacity=100,
        log_level='INFO', capture_path='/var/lib/samee-water/uplinks.jsonl',
        capture_max_bytes=1048576, capture_backups=3)
    meters = [dict(id=str(i), name='calle3sur-103-nuevo' if i == 1 else f'Posicion reservada {i}',
        dev_eui='8C83FC0500935731' if i == 1 else f'{i:016X}', model='QALCOSONIC_W1',
        enabled=i == 1, profile='LEGACY_TTN', historical_interval_seconds=None, f_port=100)
        for i in range(1, 11)]
    # Check both destinations before creating either; never replace existing configuration.
    paths = [dest / 'mqtt.yml', dest / 'medidores.yml']
    if any(path.exists() for path in paths):
        raise SystemExit('A destination already exists; no configuration was changed.')
    for path, data in zip(paths, (mqtt, {'meters': meters})):
        with path.open('x', encoding='utf-8') as f:
            yaml.safe_dump(data, f, sort_keys=False, allow_unicode=True)
    print('Laboratory YAML created. Set owner and permissions as documented.')


if __name__ == '__main__':
    main()
```

#### systemd/samee-water.service

```
[Unit]
Description=SAMEE-WATER MQTT laboratory receiver
Wants=network-online.target
After=network-online.target

[Service]
Type=simple
User=pi
Group=pi
WorkingDirectory=/home/pi/SAMEE-WATER
Environment=PYTHONUNBUFFERED=1
Environment=PYTHONPATH=/home/pi/SAMEE-WATER/src
EnvironmentFile=/etc/samee-water/credentials.env
ExecStart=/home/pi/SAMEE-WATER/.venv/bin/python -m samee_water.ingestion --mqtt /etc/samee-water/mqtt.yml --meters /etc/samee-water/medidores.yml --status-interval-seconds 60
Restart=on-failure
RestartSec=10
TimeoutStopSec=30
UMask=0077
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ReadWritePaths=/var/lib/samee-water
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
```

Se agregó la exclusión `*.env`; `git check-ignore -v credentials.env config/private/mqtt.yml captures/uplinks.jsonl` confirmó que esos destinos no se proponen para Git. `git rev-parse HEAD`: `ace3dc9bcd5c3a3f5f0a943c69243a131a13e76c`.

## FASE 02B — preparación definitiva de candidata

### Prompt íntegro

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

### Evidencias proporcionadas por el administrador, no verificadas por Codex

El administrador informa Debian 12 Bookworm, Python 3.11.2, NTP sincronizado y DNS, TCP 8883 y TLS 1.3 con certificado y hostname correctos. Informa `ttn-gateway.service` y `lorawan-queue.service` activos, UDP 127.0.0.1:1700, 2953 paquetes SENT y desfases rxpk.time 340, 1541, 2741 y 3941 s; la causa no está confirmada y no se infiere que todos sean Axioma o que su intervalo de deltas sea 20 min. También informa otros servicios previamente desactivados; no se modificaron. Estas evidencias no prueban CONNACK, SUBACK ni recepción MQTT por SAMEE-WATER. Detalles íntegros en el prompt anterior.

### Comandos y resultados observados en el PC

Inicio: `git status --short --branch`, rama feature/fase02-mqtt-ttn con cambios pendientes. `PYTHONPATH=src` y unittest en `.venv` Python 3.12.1 y `.venv310` Python 3.10.6: ambas baterías anteriores de 40 pruebas OK. Tras ampliar pruebas de log UTC JSON, errores CONNACK/SUBACK, conservación de timestamps, señal SIGTERM simulada y drenado de cola, ejecución final `.venv/Scripts/python.exe -m unittest discover -s tests`: 44 pruebas OK en 6.462 s; `.venv310/Scripts/python.exe -m unittest discover -s tests`: 44 pruebas OK en 6.188 s. Tests de conexión y señales son simulados; no se ejecutaron pruebas en Linux/ARM ni Python 3.11.

`git check-ignore -v credentials.env config/private/mqtt.yml config/private/medidores.yml captures/uplinks.jsonl` confirmó exclusiones. `Get-FileHash` confirmó SHA-256 del fixture `509D1C8E96E31801D35E23D1E7259F775011397F88F07DEA33C7EECE613C6097`. Búsqueda rg por patrones de claves y credenciales señaló solo `tests/test_mqtt_phase02.py`: valor sintético de prueba, no credencial real. `git diff --check` sin errores de espacios; advertencias Git de LF/CRLF. No se crearon commit ni push.

Se revisaron documentaciones https://pypi.org/project/paho-mqtt/2.1.0/ (Python >=3.7), https://pypi.org/project/PyYAML/6.0.3/ (Python >=3.8 y clasificador 3.11), https://manpages.debian.org/bookworm/systemd/systemd.exec.5.en.html y https://www.raspberrypi.com/documentation/computers/os.html. Compatibilidad esperada no equivale a prueba en Raspberry. `systemd-analyze` no está disponible en el PC Windows. Unidad sin instalar ni ejecutar.

El script nuevo genera Client ID aleatorio y, si ambos YAML existen, termina sin cambios; ante configuración parcial se detiene. Ruta `/var/lib/samee-water/captures/`, cuatro archivos de hasta 8 MiB. Estimación explícita: 10 medidores x 3/hora x 48 h x 4 KiB = 5.625 MiB; hipótesis no medida y sin garantía de retención. Se conservan separados los timestamps disponibles y el evento raw admitido. La cola y MQTT QoS 0 pueden perder datos. Protecciones de filesystem/systemd y ACL deben validarse realmente en el equipo. No se accedió por SSH ni se alteraron red, RAK, TTN, proxy o Raspberry. No se inició FASE 03.

### Código y configuración relevantes

#### src/samee_water/ingestion/logging_utils.py

```
"""JSON lines for console and journald; always render timestamps in UTC."""
from datetime import datetime, timezone
import json
import logging


class UTCJSONFormatter(logging.Formatter):
    def __init__(self, secret=None):
        super().__init__()
        self.secret = secret

    def format(self, record):
        message = record.getMessage()
        if self.secret:
            message = message.replace(self.secret, '[REDACTED]')
        return json.dumps({'timestamp': datetime.fromtimestamp(record.created, timezone.utc).isoformat(),
                           'level': record.levelname, 'logger': record.name, 'message': message},
                          ensure_ascii=True)
```

#### src/samee_water/ingestion/__main__.py

```
"""Local laboratory receiver; prints diagnostic snapshot on exit."""
import argparse
import json
import logging
import signal
import threading
import time
from samee_water.config.meters import load_meters
from .capture import JsonlSink
from .mqtt_config import load_config
from .mqtt_service import Receiver, preflight
from .logging_utils import UTCJSONFormatter


def main():
    parser = argparse.ArgumentParser(description="SAMEE-WATER MQTT receiver")
    parser.add_argument("--mqtt", required=True)
    parser.add_argument("--meters", required=True)
    parser.add_argument("--duration-seconds", type=float, default=None,
                        help="Stop after this many seconds; omit for continuous reception")
    parser.add_argument("--status-interval-seconds", type=float, default=60,
                        help="Diagnostic interval in seconds (default: 60)")
    parser.add_argument("--preflight", action="store_true", help="Check DNS, TCP and TLS before starting MQTT")
    args = parser.parse_args()
    if args.duration_seconds is not None and not 0 < args.duration_seconds < float("inf"):
        parser.error("--duration-seconds must be a finite positive number")
    if not 0 < args.status_interval_seconds < float("inf"):
        parser.error("--status-interval-seconds must be a finite positive number")
    cfg = load_config(args.mqtt)
    secret = cfg.password()
    handler = logging.StreamHandler()
    handler.setFormatter(UTCJSONFormatter(secret))
    logging.basicConfig(level=getattr(logging, cfg.log_level), handlers=[handler])
    logging.info("Configuración MQTT y credencial cargadas; inicio del receptor")
    if args.preflight:
        # Check presence before network access; do not print the value.
        outcome = preflight(cfg.host, cfg.port, cfg.connect_timeout)
        logging.info("Diagnóstico previo DNS/TCP/TLS: %s", outcome)
        if outcome != "TLS_OK":
            raise SystemExit("Diagnóstico de red fallido: " + outcome)
    receiver = Receiver(cfg, load_meters(args.meters), JsonlSink(cfg.capture_path, cfg.capture_max_bytes, cfg.capture_backups))
    stop = threading.Event()
    signal.signal(signal.SIGINT, lambda *_: stop.set())
    if hasattr(signal, "SIGTERM"): signal.signal(signal.SIGTERM, lambda *_: stop.set())
    receiver.start()
    deadline = None if args.duration_seconds is None else time.monotonic() + args.duration_seconds
    try:
        while not stop.is_set():
            remaining = None if deadline is None else max(0, deadline - time.monotonic())
            wait = args.status_interval_seconds if remaining is None else min(args.status_interval_seconds, remaining)
            if wait <= 0 or stop.wait(wait):
                break
            if deadline is not None and time.monotonic() >= deadline:
                break
            snap = receiver.snapshot()
            logging.info("Resumen MQTT estado=%s recibidos=%d válidos=%d inválidos=%d descartados=%d cola=%d",
                         snap["state"], snap["received"], snap["valid"], snap["invalid"], snap["dropped"], snap["queue_size"])
    finally:
        receiver.stop()
        print(json.dumps(receiver.snapshot(), ensure_ascii=True).replace(secret, '[REDACTED]'))


if __name__ == "__main__":
    main()
```

#### src/samee_water/ingestion/mqtt_service.py

```
"""One TLS MQTT connection, bounded callback queue and offline processing."""
import base64
import hashlib
import json
import logging
import queue
import re
import socket
import ssl
import threading
from dataclasses import asdict
from datetime import datetime, timezone

import paho.mqtt.client as mqtt
from samee_water.decoders.ttn import normalize

LOG = logging.getLogger(__name__)
SENSITIVE = re.compile(rb'(?i)(?:nnsxs\.[A-Za-z0-9._-]+|"(?:api[_-]?key|password|app[_-]?key|access[_-]?token|authorization)"\s*:)', re.I)


def utcnow():
    return datetime.now(timezone.utc).isoformat()


def preflight(host, port, timeout):
    """Explicit read-only DNS/TCP/TLS probe; does not send credentials."""
    try:
        socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
    except OSError:
        return "DNS_ERROR"
    try:
        sock = socket.create_connection((host, port), timeout=timeout)
    except OSError:
        return "TCP_ERROR"
    try:
        with sock:
            context = ssl.create_default_context()
            context.minimum_version = ssl.TLSVersion.TLSv1_2
            with context.wrap_socket(sock, server_hostname=host):
                return "TLS_OK"
    except (ssl.SSLError, OSError):
        return "TLS_ERROR"


class Receiver:
    def __init__(self, config, meters, sink, client=None):
        self.config, self.sink = config, sink
        self.meters = {m.dev_eui: m for m in meters}
        self.queue = queue.Queue(config.queue_capacity)
        self.lock = threading.Lock()
        self.stats = {"state": "stopped", "last_connected": None, "last_subscribed": None, "last_disconnected": None,
                      "reconnections": 0, "received": 0, "valid": 0, "invalid": 0,
                      "unknown": 0, "disabled": 0, "decode_errors": 0, "storage_errors": 0,
                      "dropped": 0, "by_fport": {}, "meters": {}, "disconnect_intervals": []}
        self.client = client or mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=config.client_id, protocol=mqtt.MQTTv311)
        self.client.on_connect = self._on_connect
        self.client.on_disconnect = self._on_disconnect
        self.client.on_message = self._on_message
        self.client.on_subscribe = self._on_subscribe
        self.client.on_connect_fail = self._on_connect_fail
        self.worker = None
        self.stopping = threading.Event()
        self._ever_connected = False
        self._password = None

    def snapshot(self):
        with self.lock:
            return json.loads(json.dumps({**self.stats, "queue_size": self.queue.qsize()}))

    def start(self):
        if self.worker is not None:
            raise RuntimeError("receiver already started")
        self._password = self.config.password()
        LOG.info("Iniciando receptor MQTT; Python=%s medidores=%d habilitados=%d",
                 __import__('platform').python_version(), len(self.meters), sum(m.enabled for m in self.meters.values()))
        context = ssl.create_default_context()
        context.minimum_version = ssl.TLSVersion.TLSv1_2
        self.client.tls_set_context(context)
        self.client.username_pw_set(self.config.username, self._password)
        self.client.reconnect_delay_set(self.config.reconnect_min, self.config.reconnect_max)
        self.client.connect_timeout = self.config.connect_timeout
        self.stopping.clear()
        self.worker = threading.Thread(target=self._work, name="samee-mqtt-worker", daemon=True)
        self.worker.start()
        with self.lock: self.stats["state"] = "connecting"
        host = self.config.host if re.fullmatch(r"[A-Za-z0-9.:-]+", self.config.host) and self._password not in self.config.host else "[oculto]"
        LOG.info("Iniciando conexión TLS MQTT servidor=%s puerto=%d", host, self.config.port)
        capture_path = self.config.capture_path
        LOG.info("Destino de captura=%s", "[oculto]" if self._password in capture_path else capture_path)
        try:
            self.client.connect_async(self.config.host, self.config.port, self.config.keepalive)
            self.client.loop_start()
        except Exception:
            self.stopping.set(); self.worker.join(); self.worker = None
            with self.lock: self.stats["state"] = "error"
            LOG.error("No se pudo iniciar la conexión MQTT; revise DNS, TCP y TLS")
            raise RuntimeError("MQTT startup failed") from None

    def stop(self):
        self.client.disconnect()
        self.client.loop_stop()
        self.stopping.set()
        if self.worker:
            self.worker.join(timeout=self.config.connect_timeout)
            if self.worker.is_alive():
                with self.lock: self.stats["state"] = "shutdown_timeout"
                raise RuntimeError("worker did not stop; queued messages may be lost")
            self.worker = None
        with self.lock: self.stats["state"] = "stopped"
        LOG.info("Receptor detenido")

    def _on_connect(self, client, userdata, flags, reason_code, properties):
        if reason_code.is_failure:
            with self.lock: self.stats["state"] = "connection_refused"
            LOG.error("CONNACK rechazado; revise autenticación y permisos MQTT")
            return
        LOG.info("CONNACK aceptado; suscribiendo QoS 0")
        result, _ = client.subscribe(self.config.topic, qos=0)
        with self.lock:
            if result != mqtt.MQTT_ERR_SUCCESS:
                self.stats["state"] = "subscription_error"
                LOG.error("No se pudo solicitar suscripción MQTT")
                return
            now = utcnow()
            if self._ever_connected:
                self.stats["reconnections"] += 1
                LOG.info("Reconexión MQTT aceptada; restaurando suscripción")
                if self.stats["last_disconnected"]:
                    self.stats["disconnect_intervals"].append([self.stats["last_disconnected"], now])
                    self.stats["disconnect_intervals"] = self.stats["disconnect_intervals"][-100:]
            self._ever_connected = True
            self.stats["last_connected"] = now
            self.stats["state"] = "connected_pending_suback"

    def _on_subscribe(self, client, userdata, mid, reason_codes, properties):
        with self.lock:
            self.stats["state"] = "subscription_error" if any(code.is_failure for code in reason_codes) else "connected"
            if self.stats["state"] == "connected":
                self.stats["last_subscribed"] = utcnow()
                LOG.info("SUBACK aceptado; suscripción activa")
            else:
                LOG.error("SUBACK rechazado")

    def _on_connect_fail(self, client, userdata):
        with self.lock: self.stats["state"] = "connection_failed"
        LOG.error("Conexión fallida; posible error DNS, TCP o TLS; use --preflight para diagnóstico")

    def _on_disconnect(self, client, userdata, flags, reason_code, properties):
        with self.lock:
            self.stats["state"] = "disconnected"
            self.stats["last_disconnected"] = utcnow()
        LOG.warning("MQTT desconectado; la reconexión automática puede reintentar")

    def _on_message(self, client, userdata, message):
        received = utcnow()
        with self.lock: self.stats["received"] += 1
        raw = bytes(message.payload)
        if len(raw) > self.config.max_message_bytes:
            with self.lock:
                self.stats["invalid"] += 1; self.stats["dropped"] += 1
            LOG.warning("Oversized MQTT message discarded")
            return
        try:
            self.queue.put_nowait((received, message.topic, raw))
        except queue.Full:
            with self.lock: self.stats["dropped"] += 1
            LOG.error("MQTT queue full; message discarded")

    def _work(self):
        while not self.stopping.is_set() or not self.queue.empty():
            try: item = self.queue.get(timeout=0.1)
            except queue.Empty: continue
            try: self.process(*item)
            finally: self.queue.task_done()

    def process(self, received, topic, raw):
        """Process independently of callback; capture errors without raw logs."""
        record = {"received_local_utc": received, "topic": topic, "raw_mqtt_base64": base64.b64encode(raw).decode(), "classification": "invalid"}
        try:
            if SENSITIVE.search(raw) or (self._password and self._password.encode() in raw):
                record.pop("raw_mqtt_base64")
                raise ValueError("sensitive payload rejected")
            prefix = f"v3/{self.config.application_id}@{self.config.tenant_id}/devices/"
            if not topic.startswith(prefix) or not re.fullmatch(r"[^/+#]+/up", topic[len(prefix):]):
                raise ValueError("invalid topic")
            data = json.loads(raw.decode("utf-8"))
            if not isinstance(data, dict): raise ValueError("invalid event")
            app = data.get("data", data)
            ids = app["end_device_ids"]
            application, device, eui = ids["application_ids"]["application_id"], ids["device_id"], ids["dev_eui"].upper()
            if application != self.config.application_id or topic[len(prefix):] != device + "/up" or not re.fullmatch(r"[0-9A-F]{16}", eui):
                raise ValueError("device identity mismatch")
            up = app["uplink_message"]
            port = up["f_port"]
            if type(port) is not int or not 1 <= port <= 255: raise ValueError("invalid FPort")
            encoded = up["frm_payload"]
            binary = base64.b64decode(encoded, validate=True)
            record.update(application_id=application, device_id=device, dev_eui=eui, f_port=port,
                          session_key_id=up.get("session_key_id"), frame_counter=up.get("f_cnt"),
                          payload_base64=encoded, payload_sha256=hashlib.sha256(binary).hexdigest(),
                          received_ttn=app.get("received_at"))
            with self.lock: self.stats["by_fport"][str(port)] = self.stats["by_fport"].get(str(port), 0) + 1
            LOG.info("Uplink recibido DevEUI=%s FPort=%d", eui, port)
            meter = self.meters.get(eui)
            if not meter:
                record["classification"] = "unknown_meter"
                with self.lock: self.stats["unknown"] += 1
            elif not meter.enabled:
                record["classification"] = "disabled_meter"
                with self.lock: self.stats["disabled"] += 1
            elif port != 100:
                record["classification"] = {101: "configuration_unparsed", 103: "alarm_unvalidated"}.get(port, "unsupported_fport")
            else:
                try:
                    n = normalize(app, profile=meter.profile)
                    record.update(classification="reading", meter_id=meter.id, reading=asdict(n.reading), warnings=n.warnings)
                    record["reading"]["raw_payload"] = encoded
                    metadata = up.get("rx_metadata", [])
                    latest = metadata[-1] if metadata else {}
                    record["gateway_timestamps"] = [g.time for g in n.gateways]
                    record["gateway_minus_ttn_seconds"] = [str(g.offset_from_ttn_seconds) if g.offset_from_ttn_seconds is not None else None for g in n.gateways]
                    record["meter_minus_ttn_seconds"] = str(n.meter_minus_ttn_seconds) if n.meter_minus_ttn_seconds is not None else None
                    record["rssi"] = latest.get("rssi")
                    record["snr"] = latest.get("snr")
                    with self.lock: self.stats["meters"][meter.id] = {"last_received": received, "rssi": latest.get("rssi"), "snr": latest.get("snr")}
                    LOG.info("Decodificación correcta DevEUI=%s litros=%d m3=%s RSSI=%s SNR=%s", eui,
                             n.reading.volume_liters, n.reading.volume_m3,
                             latest.get("rssi") if isinstance(latest.get("rssi"), (int, float)) else None,
                             latest.get("snr") if isinstance(latest.get("snr"), (int, float)) else None)
                except Exception:
                    with self.lock: self.stats["decode_errors"] += 1
                    raise ValueError("decoder failed") from None
            with self.lock: self.stats["valid"] += 1
        except Exception:
            with self.lock: self.stats["invalid"] += 1
            record["error"] = "invalid_or_sensitive_message"
            LOG.warning("Mensaje inválido o sensible; no se muestra su contenido")
        try:
            self.sink.write(record)
            LOG.info("Captura escrita en el destino configurado; clasificación=%s", record["classification"])
        except Exception:
            with self.lock: self.stats["storage_errors"] += 1; self.stats["dropped"] += 1
            LOG.error("MQTT capture write failed; message lost")
```

#### scripts/prepare_raspberry_config.py

```
"""Generate initial laboratory YAML; never overwrite existing private files.

Run only after reviewing docs/instalacion_raspberry.md, with PyYAML installed.
No credentials are written by this script.
"""
from pathlib import Path
import argparse
import uuid
import yaml


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--destination', default='/etc/samee-water')
    args = parser.parse_args()
    dest = Path(args.destination)
    dest.mkdir(mode=0o750, parents=True, exist_ok=True)
    mqtt = dict(host='nam1.cloud.thethings.network', port=8883,
        application_id='medidor-agua-jp', tenant_id='ttn', client_id='samee-lab-' + uuid.uuid4().hex[:12],
        username='medidor-agua-jp@ttn', password_env='TTN_API_KEY',
        topic='v3/medidor-agua-jp@ttn/devices/+/up', tls=True, keepalive=60, connect_timeout=10,
        reconnect_min=1, reconnect_max=60, max_message_bytes=65536, queue_capacity=100,
        log_level='INFO', capture_path='/var/lib/samee-water/captures/uplinks.jsonl',
        capture_max_bytes=8388608, capture_backups=3)
    meters = [dict(id=str(i), name='calle3sur-103-nuevo' if i == 1 else f'Posicion reservada {i}',
        dev_eui='8C83FC0500935731' if i == 1 else f'{i:016X}', model='QALCOSONIC_W1',
        enabled=i == 1, profile='LEGACY_TTN', historical_interval_seconds=None, f_port=100)
        for i in range(1, 11)]
    # Check both destinations before creating either; never replace existing configuration.
    paths = [dest / 'mqtt.yml', dest / 'medidores.yml']
    if all(path.exists() for path in paths):
        print('Both configuration files already exist; no configuration was changed.')
        return
    if any(path.exists() for path in paths):
        raise SystemExit('Partial existing configuration; no configuration was changed.')
    for path, data in zip(paths, (mqtt, {'meters': meters})):
        with path.open('x', encoding='utf-8') as f:
            yaml.safe_dump(data, f, sort_keys=False, allow_unicode=True)
    print('Laboratory YAML created. Set owner and permissions as documented.')


if __name__ == '__main__':
    main()
```

#### systemd/samee-water.service

```
[Unit]
Description=SAMEE-WATER MQTT laboratory receiver
Wants=network-online.target
After=network-online.target

[Service]
Type=simple
User=pi
Group=pi
WorkingDirectory=/home/pi/SAMEE-WATER
Environment=PYTHONUNBUFFERED=1
Environment=PYTHONPATH=/home/pi/SAMEE-WATER/src
EnvironmentFile=/etc/samee-water/credentials.env
ExecStart=/home/pi/SAMEE-WATER/.venv/bin/python -m samee_water.ingestion --mqtt /etc/samee-water/mqtt.yml --meters /etc/samee-water/medidores.yml --status-interval-seconds 60
Restart=on-failure
RestartSec=10
TimeoutStopSec=30
UMask=0077
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ReadWritePaths=/var/lib/samee-water
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
```

Se completó en `docs/instalacion_raspberry.md` el procedimiento de reconexión propuesto: después de autorización, crear su propio cliente MQTT, esperar SUBACK, cerrar únicamente ese socket y observar reconexión y nuevo SUBACK; no se ejecutó. Se documentaron reversión sin eliminación de datos, verificación de servicios protegidos y ventana manual de 60 minutos. Los comandos no constituyen evidencia de que dichos pasos se hayan ejecutado en Raspberry.

## FASE 02B — auditoría de cierre y publicación

### Prompt íntegro y autorización del administrador

# SAMEE-WATER — FASE 02B: Cierre Git y despliegue de laboratorio en Raspberry Pi

## ROL

Actúa como arquitecto senior de software IoT e ingeniero especialista en Python, Linux Debian, Raspberry Pi, LoRaWAN, MQTT TLS, Git, systemd, ciberseguridad y sistemas industriales de telemedición.

Mantén la metodología de desarrollo, auditoría, documentación y validación establecida desde la FASE 00 del proyecto SAMEE-WATER de PYP Tecnología Electrónica S.A.S.

## 1. CONTEXTO

Directorio oficial de desarrollo:

`D:\promate\raspberry\SAMEE-WATER`

Repositorio remoto:

`https://github.com/pyptec/SAMEE-WATER.git`

Rama local:

`feature/fase02-mqtt-ttn`

Último commit publicado:

`ace3dc9bcd5c3a3f5f0a943c69243a131a13e76c`

Estado confirmado:

- FASE 00: aprobada.
- FASE 01: aprobada con observaciones.
- FASE 01A: aprobada con observaciones.
- FASE 02: aprobada offline.
- FASE 02A: pendiente de validación real.
- FASE 02B: candidata aprobada con observaciones.
- 44 pruebas aprobadas en Python 3.10.6.
- 44 pruebas aprobadas en Python 3.12.1.
- Cambios de las fases 02, 02A y 02B pendientes de commit y push.
- FASE 03 no autorizada.

El administrador intentó clonar la rama desde la Raspberry y obtuvo:

`fatal: Remote branch feature/fase02-mqtt-ttn not found in upstream origin`

La ejecución de git ls-remote desde el PC confirmó que únicamente están publicadas las ramas main y feature/fase01-axioma-decoder.

La prueba MQTT anterior desde Windows reportó:

- last_connected: null.
- last_subscribed: null.
- received: 0.
- reconnections: 0.

La causa de la falta de conexión todavía no está confirmada.

## 2. LECTURA OBLIGATORIA

Antes de ejecutar cualquier modificación o publicación, leer íntegramente:

- AGENTS.md
- prompt.md
- codexrules.md
- FASE_00.md
- FASE_01.md
- FASE_01A.md
- FASE_02.md
- FASE_02A.md
- FASE_02B.md
- README.md
- docs/arquitectura.md
- docs/integracion_mqtt_ttn.md
- docs/instalacion_raspberry.md
- docs/bitacora/bitacora_maestra.md
- pyproject.toml
- .gitignore

Revisar adicionalmente:

- scripts/prepare_raspberry_config.py
- systemd/samee-water.service
- src/samee_water/ingestion/
- tests/
- config/

Respetar las reglas permanentes del proyecto.

## 3. TAREA

### 3.1. Auditoría inicial

Verificar mediante comandos reales:

- Directorio de trabajo.
- Rama actual.
- Repositorio remoto.
- Último commit.
- Archivos modificados.
- Archivos sin seguimiento.
- Ramas existentes en GitHub.
- Diferencias pendientes de publicación.

Confirmar que todos los cambios corresponden exclusivamente a las fases 02, 02A y 02B.

No implementar funcionalidades adicionales.

### 3.2. Validación previa a publicación

Ejecutar nuevamente las 44 pruebas existentes en Python 3.10.6 y Python 3.12.1.

Verificar:

- Integridad del fixture original Axioma mediante SHA-256.
- Compatibilidad de dependencias.
- Configuración segura de MQTT TLS.
- Conservación de perfiles del protocolo.
- Configuración independiente de diez medidores.
- Diagnóstico MQTT.
- Captura JSONL.
- Reconexión.
- Cierre controlado.
- Configuración systemd.
- Procedimiento de instalación y reversión.

Ejecutar git diff --check antes y después de preparar los archivos.

Si alguna prueba falla, documentar el fallo, corregir únicamente lo necesario dentro del alcance autorizado y repetir las pruebas.

No inventar resultados.

### 3.3. Auditoría de seguridad

Verificar que no se publiquen:

- API Keys de TTN.
- Contraseñas.
- Tokens.
- Credenciales de GitHub.
- Archivos .env reales.
- credentials.env.
- Configuraciones privadas.
- Tarifas económicas reales.
- Capturas JSONL.
- Bases de datos.
- Archivos WAL.
- Entornos virtuales.
- Logs privados.

Comprobar el contenido preparado para commit mediante git diff --cached.

No utilizar git add indiscriminadamente sin revisar previamente los archivos.

Mantener fuera de Git los archivos reales de configuración económica y técnica.

### 3.4. Autorización expresa de Git

Como administrador del proyecto, autorizo expresamente realizar ahora el commit y push de cierre de las fases 02, 02A y 02B, exclusivamente desde el PC y en la rama:

`feature/fase02-mqtt-ttn`

Esta autorización permite ejecutar los comandos reales de commit y push, no solamente preparar instrucciones.

Actualizar previamente la bitácora maestra con las evidencias de auditoría y pruebas.

Utilizar un mensaje descriptivo de commit:

`Implement MQTT receiver and Raspberry Pi laboratory deployment`

Publicar mediante:

```bash
git push -u origin feature/fase02-mqtt-ttn
```

Después de publicar, comprobar mediante:

```bash
git rev-parse HEAD
git ls-remote --heads origin refs/heads/feature/fase02-mqtt-ttn
git status
```

Confirmar que el hash local y remoto coinciden.

Registrar el resultado de la publicación en la bitácora maestra. Si se requiere un commit documental adicional para registrar la evidencia posterior al push, queda autorizado exclusivamente dentro de esta misma rama y alcance.

No integrar en main.

No utilizar force push.

Si GitHub rechaza la publicación, registrar el motivo real y detenerse.

## 4. ENTORNO RASPBERRY CONFIRMADO

Evidencias suministradas por el administrador:

- Hostname: rak-gateway.
- Raspberry Pi 4 de 2 GB.
- Concentrador RAK5146 SPI.
- LoRaWAN AU915.
- Debian 12 Bookworm.
- Python 3.11.2.
- Git 2.39.5.
- python3-venv instalado.
- RAM disponible: 1.6 GiB.
- RAM utilizada: 185 MiB.
- Almacenamiento disponible: 49 GB.
- Temperatura CPU: 47.7 °C.
- Zona horaria UTC.
- NTP activo.
- DNS hacia TTN comprobado.
- TCP puerto 8883 comprobado.
- TLS 1.3 comprobado mediante OpenSSL.
- Certificado y hostname verificados.

No se requiere instalar otra versión de Python ni actualizar el sistema operativo.

### Servicios protegidos

- ttn-gateway.service.
- lorawan-queue.service.
- NetworkManager.service.
- ModemManager.service.
- ssh.service.
- systemd-timesyncd.service.

Los servicios ttn-gateway y lorawan-queue están activos y habilitados.

El packet forwarder utiliza 127.0.0.1:1700.

El proxy LoRaWAN recibe los paquetes en ese puerto y utiliza su propia base de datos SQLite.

No intervenir ninguno de estos componentes.

### Servicios desactivados por el administrador

- dashboard.service.
- mosquitto.service.
- postgresql.service.
- postgresql@15-main.service.
- redis-server.service.

PostgreSQL quedó configurado en modo manual.

No reactivar ni desinstalar estos servicios.

## 5. PROCEDIMIENTO DE DESPLIEGUE

Una vez publicada correctamente la rama, entregar los comandos exactos para que el administrador ejecute la instalación desde SSH.

Utilizar:

- Repositorio: /home/pi/SAMEE-WATER/
- Entorno virtual: /home/pi/SAMEE-WATER/.venv/
- Configuración privada: /etc/samee-water/
- Datos persistentes: /var/lib/samee-water/
- Capturas: /var/lib/samee-water/captures/

El procedimiento debe incluir:

1. Verificar la existencia de la rama remota antes de clonar.
2. Clonar exclusivamente la rama autorizada.
3. Verificar el hash descargado contra el hash publicado.
4. Crear el entorno virtual independiente.
5. Instalar las dependencias.
6. Ejecutar las 44 pruebas en Python 3.11.2.
7. Preparar la configuración privada.
8. Verificar permisos efectivos.
9. Configurar la credencial MQTT.
10. Ejecutar el diagnóstico preflight.
11. Ejecutar la prueba manual MQTT.
12. Verificar las capturas.
13. Comprobar la reconexión.
14. Preparar la instalación y activación de systemd.
15. Verificar los servicios protegidos antes y después.

Utilizar comandos encadenados mediante && cuando corresponda para impedir que una operación fallida provoque la ejecución de pasos posteriores.

El intento anterior de clonación falló y provocó la creación accidental de un entorno virtual en /home/pi/.venv.

No utilizar ese entorno para SAMEE-WATER.

No eliminarlo automáticamente sin autorización.

Entregar los argumentos reales de scripts/prepare_raspberry_config.py después de inspeccionar su implementación.

No inventar parámetros del script.

No asumir acceso SSH desde Codex.

## 6. CONFIGURACIÓN MQTT REAL

- Host: nam1.cloud.thethings.network.
- Puerto: 8883.
- MQTT 3.1.1.
- TLS obligatorio.
- Application ID: medidor-agua-jp.
- Usuario: medidor-agua-jp@ttn.
- Tópico: v3/medidor-agua-jp@ttn/devices/+/up.
- QoS: 0.
- Credencial: TTN_API_KEY.
- Client ID independiente.

Medidor inicialmente habilitado:

- ID interno: 1.
- Device ID: calle3sur-103-nuevo.
- DevEUI: 8C83FC0500935731.
- Modelo: Axioma Qalcosonic W1.
- Perfil: LEGACY_TTN provisional.
- FPort principal: 100.
- Intervalo histórico: null.

Mantener las nueve posiciones restantes deshabilitadas.

No modificar el JavaScript de TTN.

No enviar downlinks.

No almacenar la API Key en Git ni en la bitácora.

## 7. VALIDACIÓN REAL

Preparar una prueba manual de 60 minutos.

Objetivo: recibir al menos dos uplinks reales del Axioma configurado.

Verificar mediante evidencias:

- DNS.
- TCP.
- TLS.
- CONNACK.
- SUBACK.
- DevEUI.
- FPort.
- Frame counter.
- Volumen acumulado.
- Volumen histórico.
- Deltas.
- RSSI.
- SNR.
- Captura JSONL.
- Permisos efectivos.
- Consumo de CPU y memoria.

El patrón observado de recepción en el proxy es cercano a 20 minutos, pero todavía no demuestra que todos los paquetes correspondan al Axioma.

No confundir frecuencia de transmisión con intervalo de los deltas históricos.

Mantener documentada la anomalía temporal de rxpk.time.

No corregir automáticamente los timestamps.

No utilizar fixtures como evidencia de recepción real.

Después de aprobar la prueba manual y la reconexión, solicitar autorización para instalar y habilitar samee-water.service.

Preparar una captura continua de 24 a 48 horas.

No declarar realizada esta prueba hasta disponer de evidencias reales.

## 8. TARIFAS PRIVADAS

Conservar los requisitos permanentes del proyecto:

- El precio del metro cúbico se configurará exclusivamente mediante YAML privado.
- Ubicación prevista: /etc/samee-water/tarifas.yml.
- Solamente PYP tendrá autorización de modificación.
- Los clientes no podrán modificar tarifas.
- Cada medidor tendrá una asignación económica independiente.
- Las tarifas tendrán vigencias.
- Las liquidaciones futuras conservarán una copia inmutable de las tarifas aplicadas.
- Los archivos económicos reales permanecerán fuera de Git.
- No interpretar ausencia de datos como consumo cero.

No implementar todavía el motor de facturación.

## 9. BITÁCORA MAESTRA

Actualizar exclusivamente:

`docs/bitacora/bitacora_maestra.md`

La bitácora deberá contener:

- El presente prompt íntegro.
- Autorización de commit y push.
- Diagnóstico Git inicial.
- Evidencia del error de clonación.
- Comandos realmente ejecutados.
- Resultados de pruebas.
- Revisión de seguridad.
- Hash del fixture.
- Archivos publicados.
- Hash del commit.
- Resultado del push.
- Verificación del hash remoto.
- Procedimiento de instalación.
- Riesgos y pendientes.

No crear bitácoras paralelas.

Diferenciar claramente las evidencias obtenidas por Codex de las suministradas por el administrador.

Nunca inventar resultados: toda afirmación sobre una prueba debe estar respaldada por su ejecución real.

## 10. RESTRICCIONES

- Todo desarrollo, commit y push se realiza desde el PC.
- La Raspberry únicamente descarga código mediante git clone o git pull.
- No realizar commits ni push desde Raspberry.
- No utilizar force push.
- No integrar en main.
- No modificar /opt/ttn-gateway.
- No modificar lorawan_queue.
- No detener servicios protegidos.
- No modificar GPIO ni SPI.
- No modificar la configuración de red.
- No modificar TTN.
- No publicar secretos.
- No eliminar datos existentes.
- No implementar SQLite definitiva.
- No implementar API REST.
- No implementar dashboard.
- No implementar facturación.
- No iniciar FASE 03.

## 11. CRITERIOS DE ACEPTACIÓN

| Criterio | Evidencia requerida |
|---|---|
| Auditoría Git | Comandos ejecutados y resultados |
| Pruebas PC | 44 pruebas anteriores satisfactorias en cada versión |
| Seguridad | Archivos preparados revisados y secretos excluidos |
| Fixture original | SHA-256 verificado |
| Commit | Hash real generado |
| Push | Rama publicada correctamente |
| Integridad remota | Hash local y remoto coincidentes |
| Instalación Raspberry | Comandos completos y revisados |
| Configuración privada | Argumentos reales y permisos documentados |
| Bitácora | Prompt íntegro y evidencias registradas |
| Infraestructura RAK | Sin modificaciones |
| FASE 03 | No iniciada |

## 12. FORMATO DE ENTREGA

Presentar:

1. Resumen ejecutivo.
2. Diagnóstico Git inicial.
3. Resultados reales de las pruebas.
4. Auditoría de seguridad.
5. Hash del fixture.
6. Archivos incluidos en el commit.
7. Commit realizado.
8. Resultado del push.
9. Hash local y remoto.
10. Estado final de Git.
11. Comandos completos de instalación en Raspberry.
12. Comandos de configuración privada.
13. Comandos de ejecución MQTT.
14. Procedimiento de validación y reversión.
15. Riesgos y limitaciones.
16. Cumplimiento individual de criterios de aceptación.
17. Confirmación de actualización de bitácora.

Emitir dos dictámenes independientes:

- CIERRE Y PUBLICACIÓN FASE 02B: APROBADA, APROBADA CON OBSERVACIONES o BLOQUEADA.
- DESPLIEGUE REAL RASPBERRY: APROBADO, PENDIENTE o BLOQUEADO.

No declarar aprobado el despliegue real si todavía no se ha instalado ni probado el software en la Raspberry.

Detenerse después de entregar los resultados de publicación y los comandos de instalación.

Esperar autorización antes de iniciar la FASE 03.

### Auditoría previa, ejecutada desde el PC

`Get-Location`: D:\promate\raspberry\SAMEE-WATER. `git branch --show-current`: feature/fase02-mqtt-ttn; `git remote -v`: https://github.com/pyptec/SAMEE-WATER.git. `git rev-parse HEAD`: ace3dc9bcd5c3a3f5f0a943c69243a131a13e76c. `git ls-remote --heads origin` mostró solamente main (cd2877a6322f13c7099b03f9dd7e94af9e6edb31) y feature/fase01-axioma-decoder (ace3dc9bcd5c3a3f5f0a943c69243a131a13e76c), sin rama fase02. El administrador informó que su clonación falló con `fatal: Remote branch feature/fase02-mqtt-ttn not found in upstream origin`; Codex no ejecutó esa clonación.

`$env:PYTHONPATH=src; .\.venv\Scripts\python.exe -m unittest discover -s tests`: Python 3.12.1, 44 pruebas OK en 10.663 s; `.\.venv310\Scripts\python.exe -m unittest discover -s tests`: Python 3.10.6, 44 pruebas OK en 12.100 s. Son pruebas offline, no una prueba real TTN o Raspberry. El fixture conserva SHA-256 509D1C8E96E31801D35E23D1E7259F775011397F88F07DEA33C7EECE613C6097. `git check-ignore -v` confirmó exclusión de credentials.env, YAML privados, capturas y entornos virtuales. La revisión de patrones de secretos solo encontró valores sintéticos en pruebas; no se identificaron claves reales. `git diff --check` no señaló errores de espacios; Git advirtió transformación LF/CRLF.

Se revisó la guía y se encadenaron la consulta de la rama, clonación, comparación de hashes, venv, instalación de dependencias y pruebas para detener pasos posteriores ante fallo. El script acepta exclusivamente `--destination`; conserva YAML existentes y genera Client ID independiente. La unidad systemd y los pasos Linux son revisables, no se probaron en Raspberry. Las evidencias de Debian, red y servicios son informadas por el administrador, no verificadas por Codex. La rama debe publicarse antes de ejecutar la instalación. Se preserva `/home/pi/.venv` ajeno. No se implementaron nuevas funciones ni se inició FASE 03.

Antes del commit, `git diff --cached --check` terminó sin errores. Se revisaron los 19 archivos enumerados por `git diff --cached --name-only` y sus contenidos preparados mediante `git show :ruta`: búsqueda programática de patrones de claves TTN, tokens GitHub y claves privadas, 0 coincidencias. La lista y estadísticas constan en `git diff --cached --stat`. No se prepararon configuraciones privadas, capturas ni entornos virtuales.

### Publicación verificada de la candidata

`git commit -m "Implement MQTT receiver and Raspberry Pi laboratory deployment"` creó el commit `8a6b8035a2cc7bc2192342248a58f4c335b4133b` con los 19 archivos listados por el índice auditado. `git push -u origin feature/fase02-mqtt-ttn` finalizó con código 0 y creó la rama remota. `git rev-parse HEAD` y `git ls-remote --heads origin refs/heads/feature/fase02-mqtt-ttn` devolvieron el mismo hash `8a6b8035a2cc7bc2192342248a58f4c335b4133b`; `git status --short --branch` indicó rama sincronizada. Este registro se incorporará mediante el commit documental adicional expresamente autorizado, cuyo hash se consultará en Git. No se integró main.

Los comandos revisables de instalación, configuración, validación y reversión están en `docs/instalacion_raspberry.md`; la prueba real en Raspberry y la autorización posterior de systemd permanecen pendientes. No se accedió al gateway ni se inició FASE 03.

## FASE 02C — preparación de operación continua de laboratorio

### Prompt íntegro

# SAMEE-WATER — FASE 02C: Despliegue continuo de laboratorio y validación real MQTT

## ROL

Actúa como arquitecto senior de software IoT, especialista en Raspberry Pi, Linux Debian, Python, LoRaWAN, MQTT TLS, systemd, Git y sistemas industriales de telemedición.

## TAREA

Consolidar las evidencias reales de instalación y comunicación MQTT de SAMEE-WATER en Raspberry Pi y preparar su funcionamiento continuo como servicio de laboratorio.

Respetar íntegramente AGENTS.md, prompt.md, codexrules.md y la metodología establecida desde la FASE 00.

## 1. EVIDENCIAS REALES

Repositorio:

https://github.com/pyptec/SAMEE-WATER.git

Rama:

feature/fase02-mqtt-ttn

Versión instalada:

093d41dba5fd39b82f034b4e1192c2fd1f24f028

Entorno:

- Hostname: rak-gateway.
- Raspberry Pi 4 de 2 GB.
- Debian 12 Bookworm.
- Python 3.11.2.
- Paho MQTT 2.1.0.
- PyYAML 6.0.5.
- 44 pruebas ejecutadas correctamente en Raspberry.
- Tiempo de ejecución: 2.864 segundos.
- RAM disponible: 1.6 GiB.
- RAM utilizada: 192 MiB.
- Temperatura CPU: 50.1 °C.
- SWAP utilizada: 0 bytes.

El repositorio fue clonado correctamente y el hash instalado coincide con el publicado.

Los servicios ttn-gateway.service y lorawan-queue.service continúan activos y habilitados.

El puerto UDP 127.0.0.1:1700 permanece operativo.

## 2. VALIDACIÓN MQTT REAL

La primera prueba reportó:

- DNS/TCP/TLS: TLS_OK.
- CONNACK rechazado.
- Reintentos automáticos operativos.

El administrador generó una nueva API Key desde la integración MQTT de TTN para la aplicación medidor-agua-jp.

La segunda prueba obtuvo:

- Fecha: 16 de diciembre de 2026.
- Hora UTC: 20:34:32.
- TLS_OK.
- CONNACK aceptado.
- SUBACK aceptado.
- QoS 0.
- Diez medidores configurados.
- Un medidor habilitado.

No registrar ni solicitar la API Key real.

La autenticación y suscripción MQTT reales quedan aprobadas.

La recepción y decodificación de uplinks reales mediante SAMEE-WATER todavía permanecen pendientes.

## 3. INTERVALO DE TRANSMISIÓN

El administrador informa que el Axioma posiblemente transmite cada seis horas.

Esta frecuencia se considera provisional hasta verificarla mediante paquetes consecutivos o documentación de configuración del dispositivo.

No asumir que corresponde al intervalo mínimo permitido por el fabricante.

No confundir intervalo de transmisión LoRaWAN con intervalo de registro histórico de los deltas.

Modificar el criterio de laboratorio:

- Captura inicial: 24 horas.
- Prueba de estabilidad: mínimo 48 horas.
- Objetivo mínimo: dos uplinks reales correctamente decodificados.
- Objetivo esperado en 48 horas: aproximadamente ocho uplinks si se confirma la periodicidad de seis horas.

No declarar pérdidas de paquetes únicamente por ausencia de mensajes dentro de una ventana de 60 minutos.

## 4. DESPLIEGUE SYSTEMD DE LABORATORIO

Auditar la unidad existente:

systemd/samee-water.service

Verificar:

- Ejecución continua sin límite de duración.
- Usuario sin privilegios de root.
- Entorno virtual independiente.
- EnvironmentFile privado.
- Reinicio automático ante fallos.
- Recuperación de conexión MQTT.
- Renovación de suscripción tras reconexión.
- Registro en journald.
- Cierre controlado mediante SIGTERM.
- Permisos efectivos.
- Protección de archivos.
- Directorio persistente de capturas.
- Independencia respecto al RAK5146.

Mantener el directorio:

/home/pi/SAMEE-WATER/

Configuración privada:

/etc/samee-water/

Credenciales:

/etc/samee-water/credentials.env

Capturas:

/var/lib/samee-water/captures/

Entregar los comandos exactos para guardar la API Key sin eco, sin incluirla en el historial de comandos y con permisos restrictivos.

No sobrescribir credenciales existentes sin autorización.

Evitar ejecutar simultáneamente el receptor manual y el servicio systemd.

El administrador autoriza preparar el despliegue permanente de laboratorio, manteniendo pendiente la aprobación definitiva de recepción y reconexión.

## 5. CAPACIDAD Y MONITOREO

Preparar comandos de supervisión para:

- Estado del servicio.
- Conexión MQTT.
- CONNACK y SUBACK.
- Uplinks recibidos.
- Decodificaciones.
- Capturas JSONL.
- Errores de almacenamiento.
- Reconexiones.
- Consumo de memoria.
- CPU.
- Temperatura.
- Espacio disponible.

Configurar un resumen de estado cada 300 segundos, si la implementación y configuración existentes lo permiten.

Revisar la política de rotación existente sin eliminar las capturas actuales.

No garantizar ausencia de pérdida de datos con MQTT QoS 0.

## 6. PROTECCIÓN DE LA INFRAESTRUCTURA

No modificar, detener ni reiniciar:

- ttn-gateway.service.
- lorawan-queue.service.
- NetworkManager.service.
- ModemManager.service.
- ssh.service.
- systemd-timesyncd.service.

No modificar /opt/ttn-gateway.

No modificar /home/pi/lorawan_queue.

No modificar TTN, el JavaScript del decodificador ni la configuración física del Axioma.

Mantener documentada la anomalía temporal de rxpk.time sin intervenirla.

No reiniciar la Raspberry.

## 7. BITÁCORA MAESTRA

Actualizar:

docs/bitacora/bitacora_maestra.md

Incluir:

- Prompt completo.
- Evidencias reales entregadas por el administrador.
- Instalación de la versión candidata.
- Resultados de las 44 pruebas en Linux ARM.
- Versiones reales de dependencias.
- Rechazo inicial de CONNACK.
- Solución mediante nueva API Key.
- CONNACK y SUBACK exitosos.
- Intervalo de transmisión provisional.
- Ajuste de criterios de laboratorio.
- Procedimiento systemd.
- Riesgos y limitaciones.
- Pruebas pendientes.

No crear bitácoras paralelas.

## 8. RESTRICCIONES

- Todo cambio de código se realiza en el PC.
- La Raspberry solamente descarga y ejecuta código autorizado.
- No realizar commit ni push sin autorización directa posterior.
- No integrar en main.
- No modificar el gateway RAK5146.
- No publicar secretos.
- No inventar resultados.
- No implementar SQLite definitiva.
- No implementar API REST.
- No implementar dashboard.
- No implementar facturación.
- No iniciar FASE 03.

Si la unidad systemd existente cumple los requisitos, no introducir cambios innecesarios en el código.

## 9. FORMATO DE ENTREGA

Presentar:

1. Resumen ejecutivo.
2. Auditoría de evidencias reales.
3. Validación de instalación Raspberry.
4. Validación MQTT.
5. Auditoría de systemd.
6. Cambios estrictamente necesarios.
7. Comandos completos de despliegue.
8. Configuración segura de credenciales.
9. Comandos de supervisión.
10. Procedimiento de reversión.
11. Resultados de pruebas realmente ejecutadas.
12. Actualización de bitácora.
13. Estado Git.
14. Riesgos y pendientes.
15. Dictamen independiente del despliegue de laboratorio y de la recepción real.

No declarar aprobada la recepción real sin disponer de uplinks capturados mediante SAMEE-WATER.

Detenerse antes de commit y push hasta recibir autorización directa.

### Evidencias aportadas por el administrador, no ejecutadas por Codex

Se informa que la Raspberry ejecuta Debian 12, Python 3.11.2, Paho 2.1.0 y PyYAML 6.0.5 con versión SAMEE-WATER 093d41dba5fd39b82f034b4e1192c2fd1f24f028, y 44 pruebas exitosas en 2.864 s. Se informan RAM, temperatura, swap y estado operativo de gateway/cola y UDP 1700 en el prompt. Codex no accedió a la Raspberry ni verificó independientemente los datos.

Primera prueba informada: TLS_OK y CONNACK rechazado; el administrador generó una nueva clave, cuyo contenido no fue solicitado ni registrado. Segunda prueba informada: 16-12-2026 20:34:32 UTC, TLS_OK, CONNACK y SUBACK aceptados, QoS 0, diez medidores configurados y uno habilitado. Autenticación y suscripción se consideran aceptadas según reporte del administrador. Recepción, decodificación y captura de uplinks mediante SAMEE-WATER, reconexión real, instalación y operación systemd continúan pendientes.

El administrador informa posible transmisión cada seis horas: hipótesis no confirmada ni equivalente al intervalo de deltas. La captura inicial propuesta es de 24 h, estabilidad mínima de 48 h, al menos dos uplinks reales; ocho en 48 h es expectativa condicional, no prueba de pérdida. Anomalía rxpk.time previamente informada sigue sin causa confirmada y sin intervenir.

### Auditoría y trabajo realizados desde el PC

`git status --short --branch` inicialmente limpio en feature/fase02-mqtt-ttn, HEAD `093d41dba5fd39b82f034b4e1192c2fd1f24f028`. Lectura de instrucciones, unidad y documentación. Se ejecutó `PYTHONPATH=src` con `.venv/Scripts/python.exe -m unittest discover -s tests`: 44 pruebas OK en 3.947 s, Python 3.12.1; y `.venv310/Scripts/python.exe -m unittest discover -s tests`: 44 pruebas OK en 3.497 s, Python 3.10.6. Son pruebas offline.

La unidad usa `User=pi`, venv independiente, EnvironmentFile, reinicio ante fallos, journald, SIGTERM, UMask y ProtectSystem; no incluye duración máxima ni depende del gateway. Su capacidad de ejecución real y los permisos efectivos no se han verificado por Codex. La línea versionada usa intervalo 60 s; se preparó en docs/instalacion_raspberry.md un drop-in local que cambia únicamente ExecStart a 300 s, sin sobrescribir unidad, override o credenciales existentes. Se requieren las comprobaciones del administrador. EnvironmentFile se lee por root y la clave pasa al entorno del proceso pi; el aislamiento frente a otros procesos de la misma identidad y root no está garantizado.

Se actualizó docs/instalacion_raspberry.md con comandos de control del receptor manual, creación segura sin eco de credentials.env solo si falta, instalación sin sobrescritura, drop-in, seguimiento y reversión limitada al servicio SAMEE-WATER; docs/integracion_mqtt_ttn.md registra la evidencia reportada y el nuevo criterio. No se cambió código ni unidad systemd ni configuraciones privadas. `bash -n` de Git Bash verificó 12 bloques bash de la guía, 0 errores de sintaxis; no ejecutó esos comandos ni valida semántica o permisos Linux. `git diff --check` no informó errores de espacios, solo advertencias LF/CRLF. No hubo conexión real, commit, push ni cambios en RAK, TTN o Raspberry. FASE 03 no iniciada.

### Unidad revisada, sin cambios

```ini
[Unit]
Description=SAMEE-WATER MQTT laboratory receiver
Wants=network-online.target
After=network-online.target

[Service]
Type=simple
User=pi
Group=pi
WorkingDirectory=/home/pi/SAMEE-WATER
Environment=PYTHONUNBUFFERED=1
Environment=PYTHONPATH=/home/pi/SAMEE-WATER/src
EnvironmentFile=/etc/samee-water/credentials.env
ExecStart=/home/pi/SAMEE-WATER/.venv/bin/python -m samee_water.ingestion --mqtt /etc/samee-water/mqtt.yml --meters /etc/samee-water/medidores.yml --status-interval-seconds 60
Restart=on-failure
RestartSec=10
TimeoutStopSec=30
UMask=0077
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ReadWritePaths=/var/lib/samee-water
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
```

## FASE 02C — cierre documental y requisitos del dashboard

### Prompt completo

# SAMEE-WATER — FASE 02C: Cierre documental y actualización de requisitos del dashboard

## ROL

Actúa como arquitecto senior de software IoT, especialista en Python, Linux, Raspberry Pi, MQTT TLS, SQLite, FastAPI, diseño de dashboards industriales y Git.

## TAREA

Cerrar documentalmente la preparación de la FASE 02C e incorporar los nuevos requisitos de visualización aprobados por el administrador.

Leer y respetar íntegramente AGENTS.md, prompt.md, codexrules.md y la bitácora maestra.

### 1. Estado de FASE 02C

Conservar las evidencias obtenidas hasta el momento:

- Instalación Raspberry aprobada.
- 44 pruebas aprobadas en Python 3.11.2.
- 44 pruebas aprobadas en Python 3.10.6.
- 44 pruebas aprobadas en Python 3.12.1.
- CONNACK real aceptado.
- SUBACK real aceptado.
- Unidad systemd preparada.
- Doce bloques Bash verificados sintácticamente.
- Preparación del resumen periódico de 300 segundos mediante drop-in.
- Recepción real de uplinks pendiente.
- Reconexión real pendiente.
- Activación systemd pendiente de evidencias del administrador.

No declarar ejecutadas operaciones que únicamente fueron documentadas.

### 2. Nuevo requisito obligatorio del dashboard

El administrador modifica el requisito anterior de mostrar siempre diez ventanas.

El dashboard deberá mostrar exclusivamente los medidores habilitados en la configuración privada.

Comportamiento esperado:

- Un medidor habilitado: una ventana.
- Dos medidores habilitados: dos ventanas contiguas.
- Tres medidores habilitados: tres ventanas.
- Diez medidores habilitados: diez ventanas.
- Cero medidores habilitados: mensaje informativo sin tarjetas vacías.

No mostrar medidores deshabilitados, posiciones sintéticas ni espacios reservados.

La cantidad de ventanas debe determinarse dinámicamente a partir de los medidores habilitados.

No utilizar listas de tarjetas codificadas manualmente.

Diferenciar habilitación administrativa y estado de comunicación.

Un medidor habilitado que deje de transmitir debe permanecer visible, indicando comunicación atrasada o ausencia de datos.

### 3. Diseño corporativo

Incorporar el logo original de PYP Tecnología Electrónica S.A.S.

Buscar el recurso corporativo autorizado disponible en el proyecto o solicitarlo al administrador si no existe.

No inventar ni rediseñar el logo.

Almacenar los recursos gráficos localmente.

Mostrar el nombre comercial SAMEE-WATER.

Implementar posteriormente una distribución responsive mediante CSS Grid.

Las ventanas deben aprovechar el espacio disponible y organizarse automáticamente según la cantidad de medidores y el tamaño de pantalla.

### 4. Información de cada ventana

Prever:

- Nombre configurable del apartamento o inmueble.
- Identificador del medidor.
- Lectura acumulada.
- Consumo diario, mensual y anual.
- Costo del período.
- Minigráfica histórica.
- Última recepción.
- Estado de comunicación.
- Batería.
- Alarmas verificadas.
- Acceso al dashboard individual.

El costo deberá calcularse posteriormente utilizando las tarifas YAML privadas.

No presentar ausencia de datos como consumo cero.

### 5. Arquitectura

Conservar servicios independientes:

- ttn-gateway.service
- lorawan-queue.service
- samee-water.service
- samee-water-web.service, futuro.

Mantener la configuración técnica y económica privada.

El dashboard deberá obtener los medidores habilitados mediante la futura API.

No exponer directamente los YAML privados al navegador.

### 6. Criterios de aceptación futuros

Preparar criterios de prueba para configuraciones con:

- Cero medidores habilitados.
- Un medidor habilitado.
- Dos medidores habilitados.
- Cinco medidores habilitados.
- Diez medidores habilitados.
- Medidores habilitados sin recepción.
- Medidores deshabilitados.
- Cambios de configuración.
- Diferentes resoluciones de pantalla.

No implementar todavía el dashboard ni iniciar la FASE 03.

### 7. Documentación

Actualizar los documentos de arquitectura y planificación correspondientes.

Agregar el presente prompt completo a:

docs/bitacora/bitacora_maestra.md

No crear bitácoras paralelas.

Conservar las evidencias de la FASE 02C y registrar este cambio de requisitos.

### 8. RESTRICCIONES

- No modificar el receptor MQTT si no es necesario.
- No modificar RAK5146.
- No modificar lorawan_queue.
- No modificar TTN.
- No publicar credenciales ni tarifas reales.
- Todo desarrollo, commit y push se realiza desde el PC.
- La Raspberry solamente descarga versiones autorizadas.
- No inventar resultados.
- No iniciar FASE 03.

### 9. AUTORIZACIÓN GIT

Autorizo expresamente realizar el commit y push de las actualizaciones documentales de la FASE 02C y los nuevos requisitos del dashboard.

Publicar exclusivamente en:

feature/fase02-mqtt-ttn

Verificar que no existan secretos entre los archivos publicados.

Comprobar que el hash local y remoto coincidan.

No integrar en main ni utilizar force push.

### 10. FORMATO DE ENTREGA

1. Resumen ejecutivo.
2. Documentos actualizados.
3. Requisitos definitivos del dashboard.
4. Criterios de aceptación.
5. Resultados de verificaciones realizadas.
6. Commit y push.
7. Hash local y remoto.
8. Confirmación de actualización de bitácora.
9. Riesgos y pendientes.
10. Dictamen de FASE 02C.

Mantener pendiente la aprobación definitiva hasta recibir las evidencias reales de systemd, uplinks y reconexión.

### Revisión documental

Se actualizan prompt.md y docs/arquitectura.md y se crea docs/requisitos_dashboard.md: tarjetas dinámicas para medidores habilitados, privacidad, servicios independientes y criterios de aceptación futuros. La búsqueda de archivos gráficos y nombres de logo dentro del proyecto, excluyendo entornos, Git y capturas, no identificó un recurso gráfico corporativo; se solicita al administrador el original autorizado. No se implementó dashboard ni API ni se inició FASE 03. Se conservan los cambios documentales de laboratorio y las evidencias previamente registradas: conexión y suscripción comunicadas por el administrador; uplinks, reconexión y operación systemd pendientes de evidencia.

### Verificaciones del cierre documental

`git diff --check` terminó correctamente; Git informó únicamente avisos de conversión LF/CRLF. `git check-ignore -v .env config/tarifas.yml captures/test.jsonl` confirmó las tres exclusiones. Una búsqueda en los seis documentos candidatos de patrones de claves TTN nnsxs, tokens GitHub y cabeceras de claves privadas obtuvo cero coincidencias; esto no garantiza detección de todos los secretos posibles. No se repitieron pruebas de software porque los cambios de este cierre son documentales; los resultados previos están detallados arriba y los de Raspberry fueron comunicados por el administrador. La búsqueda de recursos gráficos en el árbol del proyecto no encontró logo original.

### Publicación documental

`git diff --cached --check` finalizó correctamente; los seis archivos preparados fueron prompt.md, docs/arquitectura.md, docs/requisitos_dashboard.md, docs/bitacora/bitacora_maestra.md, docs/instalacion_raspberry.md y docs/integracion_mqtt_ttn.md. `git commit -m "Document phase 02C and dynamic dashboard requirements"` creó `c1686cf6559e60664a2acbfd6e674d2c50468118`; `git push origin feature/fase02-mqtt-ttn` finalizó con código 0. `git rev-parse HEAD` y `git ls-remote --heads origin refs/heads/feature/fase02-mqtt-ttn` devolvieron ese mismo hash. Esta anotación constituye un commit documental adicional; su hash final se informa al administrador tras verificarlo. No se integró main ni se utilizó force push.

## Actualización documental: dashboard y liquidación individual

### Prompt íntegro

# SAMEE-WATER — Actualización de requisitos del dashboard y liquidación individual

## ROL

Actúa como arquitecto senior de software IoT, especialista en diseño UX/UI, telemedición de agua, FastAPI, SQLite, JavaScript, generación de documentos PDF y sistemas de liquidación de consumos.

## TAREA

Actualizar los requisitos funcionales, visuales y arquitectónicos de SAMEE-WATER conforme a las nuevas instrucciones del administrador.

Respetar íntegramente AGENTS.md, prompt.md, codexrules.md y la metodología establecida desde la FASE 00.

## 1. IDENTIDAD CORPORATIVA

El administrador suministró la ubicación del logo original de PYP:

D:\promate\raspberry\SAMEE-WATER\dashboard\img\logo_pyp.png

Ruta relativa al repositorio:

dashboard/img/logo_pyp.png

Verificar mediante comandos reales:

- Existencia del archivo.
- Formato.
- Dimensiones.
- Integridad mediante SHA-256.
- Estado dentro de Git.

Conservar el archivo original.

No rediseñar, alterar las proporciones ni sustituir el logo.

Utilizarlo posteriormente en:

- Dashboard general.
- Dashboard individual.
- Liquidaciones PDF.
- Reportes.
- Pantalla de inicio de sesión.

Los recursos gráficos deben funcionar localmente sin depender de Internet.

## 2. DASHBOARD GENERAL

Mantener los requisitos previamente aprobados:

- Mostrar exclusivamente medidores habilitados.
- Una ventana por cada medidor.
- Distribución dinámica mediante CSS Grid.
- Adaptación a escritorio, tablet y celular.
- Sin ventanas vacías ni medidores deshabilitados.
- Cada ventana permite abrir el dashboard individual.
- Los medidores habilitados sin comunicación permanecen visibles con su estado.
- Mostrar consumo consolidado con indicadores de calidad y cobertura.

No limitar permanentemente la arquitectura a diez medidores.

## 3. DASHBOARD INDIVIDUAL

La página individual deberá estar inspirada en la organización visual de un recibo de la Empresa de Acueducto y Alcantarillado de Bogotá, conservando la identidad corporativa de PYP.

Referencia funcional:

https://www.acueducto.com.co/wps/portal/EAB2/institucionales/mi-cuenta/facturacion/conozca-la-factura

No copiar marcas, logotipos, códigos de pago, identificadores fiscales ni elementos que puedan hacer pasar la liquidación interna por una factura oficial de EAAB.

El documento será identificado como:

SAMEE-WATER — Liquidación individual de consumo de agua.

## 4. ENCABEZADO DEL MEDIDOR

Incluir:

- Logo original PYP.
- Nombre SAMEE-WATER.
- Identificación del inmueble.
- Apartamento o unidad.
- Nombre del usuario, configurable.
- Identificador interno del medidor.
- Número de serie o identificación técnica.
- Referencia interna de liquidación.
- Fecha de expedición.
- Fecha y hora inicial del período.
- Fecha y hora final del período.
- Número de días liquidados.

## 5. INDICADORES PRINCIPALES

Destacar visualmente:

- Consumo del período en m³.
- Valor total liquidado en COP.
- Lectura anterior acumulada.
- Lectura actual acumulada.
- Consumo en litros.
- Consumo promedio diario.
- Variación porcentual frente al período anterior.
- Calidad y cobertura de las mediciones.

Las cantidades deben proceder exclusivamente de datos reales disponibles.

No interpretar ausencia de datos como consumo cero.

## 6. HISTÓRICO DE CONSUMOS

Incluir una gráfica de barras similar funcionalmente a la comparación histórica presentada en los recibos de servicios públicos.

Requisitos:

- Mostrar los últimos seis períodos mensuales o los últimos tres períodos bimestrales, según configuración.
- Resaltar el período actual.
- Mostrar consumo en m³.
- Comparar períodos equivalentes.
- Informar aumentos o disminuciones de consumo.
- Diferenciar datos directos, reconstruidos y estimados.
- Mostrar ausencia de datos cuando corresponda.
- Permitir consulta histórica personalizada.

Incluir filtros Desde–Hasta con fecha, hora y minutos.

Permitir agrupación horaria, diaria, mensual y anual únicamente cuando la resolución y cobertura de los datos sean suficientes.

## 7. DETALLE DE LIQUIDACIÓN

Prever una tabla con las columnas:

- Concepto.
- Cantidad.
- Unidad.
- Tarifa unitaria.
- Valor total.

Conceptos configurables:

- Consumo de acueducto.
- Cargo fijo de acueducto.
- Consumo de alcantarillado.
- Cargo fijo de alcantarillado.
- Otros cargos autorizados.
- Descuentos o ajustes configurados.

No incluir cargos que no estén habilitados en la configuración.

Mostrar al final:

- Subtotal.
- Ajustes.
- Total liquidado en COP.

No asumir que las tarifas de PYP corresponden a las tarifas oficiales de EAAB.

## 8. CONFIGURACIÓN ECONÓMICA PRIVADA

Mantener las tarifas reales exclusivamente en:

/etc/samee-water/tarifas.yml

Solamente PYP tendrá autorización para modificar las tarifas.

Permitir posteriormente:

- Tarifa de acueducto por m³.
- Tarifa de alcantarillado por m³.
- Cargos fijos independientes.
- Otros cargos.
- Vigencias.
- Asignación individual por medidor.
- Política de redondeo.

Cada liquidación definitiva deberá conservar una copia inmutable de las tarifas aplicadas.

No exponer el archivo YAML directamente al navegador.

Diferenciar costo preliminar y liquidación definitiva.

Bloquear la liquidación definitiva cuando no existan datos suficientes para determinar el consumo del período.

## 9. NAVEGACIÓN INDIVIDUAL

Organizar el dashboard de cada medidor en tres pestañas:

### Consumo

- Lectura acumulada.
- Consumo diario, mensual y anual.
- Histórico.
- Comparación de períodos.
- Filtros personalizados.

### Liquidación

- Presentación visual tipo recibo de agua.
- Información del usuario.
- Período liquidado.
- Lecturas.
- Histórico de consumo.
- Detalle económico.
- Total liquidado.
- Generación PDF.
- Impresión.
- Consulta de liquidaciones anteriores.

### Diagnóstico

- Última recepción.
- Estado de comunicación.
- RSSI.
- SNR.
- Estado de batería cuando esté disponible.
- Alarmas verificadas.
- Calidad de timestamps.
- Cobertura de datos.
- Intervalo de transmisión.

Restringir posteriormente la información técnica y administrativa según el perfil del usuario.

## 10. EXPORTACIONES

Prever:

- Liquidación individual PDF.
- Generación masiva de liquidaciones.
- Archivos PDF independientes por medidor.
- Exportación histórica Excel.
- Exportación CSV.
- Impresión de la liquidación.
- Consulta de documentos anteriores.

Los PDF deberán conservar la misma identidad visual de la web y ser adecuados para impresión en papel tamaño carta.

Incluir una leyenda que identifique el documento como liquidación interna de consumo y no como factura oficial de EAAB.

## 11. ARQUITECTURA

Mantener:

- SQLite para persistencia.
- FastAPI para consultas.
- HTML, CSS y JavaScript para visualización.
- Recursos gráficos y librerías locales.
- ReportLab o tecnología equivalente para PDF.

Servicios independientes:

- ttn-gateway.service
- lorawan-queue.service
- samee-water.service
- samee-water-web.service

La actualización de la interfaz web no deberá interrumpir la recepción MQTT.

## 12. CRITERIOS DE ACEPTACIÓN FUTUROS

Documentar las pruebas previstas para:

- Visualización del logo original.
- Dashboard con 0, 1, 2, 5 y 10 medidores habilitados.
- Navegación independiente por medidor.
- Cálculo de diferencias entre lecturas.
- Períodos mensuales, bimestrales y personalizados.
- Ausencia de mediciones.
- Calidad insuficiente.
- Cambios de tarifa durante un período.
- Generación de liquidaciones.
- Inmutabilidad de liquidaciones cerradas.
- Correspondencia entre valores web y PDF.
- Exportaciones.
- Restricciones de acceso.
- Visualización responsive.
- Impresión tamaño carta.

## 13. DOCUMENTACIÓN

Actualizar:

- prompt.md
- docs/arquitectura.md
- docs/requisitos_dashboard.md
- docs/bitacora/bitacora_maestra.md

Registrar el presente prompt íntegro en la bitácora maestra.

No crear bitácoras paralelas.

Incorporar la ubicación real del logo y los requisitos del dashboard individual.

## 14. RESTRICCIONES

- No inventar resultados.
- No inventar tarifas.
- No inventar datos de consumo.
- No modificar el receptor MQTT.
- No modificar el gateway RAK5146.
- No modificar lorawan_queue.
- No modificar TTN.
- No publicar secretos ni configuraciones privadas.
- Todo desarrollo se realiza desde el PC.
- La Raspberry solamente descarga versiones autorizadas.
- No realizar commit ni push hasta recibir autorización directa.
- No iniciar todavía la implementación de las fases 03 a 11.

## 15. FORMATO DE ENTREGA

Presentar:

1. Resumen ejecutivo.
2. Verificación del logo original.
3. Ruta y hash SHA-256 del recurso.
4. Requisitos visuales actualizados.
5. Estructura del dashboard general.
6. Estructura del dashboard individual.
7. Modelo de liquidación.
8. Navegación.
9. Criterios de aceptación futuros.
10. Documentos modificados.
11. Actualización de bitácora.
12. Estado Git.
13. Riesgos y pendientes.

Detenerse después de actualizar los requisitos documentales.

No implementar anticipadamente la interfaz web ni el motor de liquidación.

### Evidencia inicial

El administrador suministró `dashboard/img/logo_pyp.png`. `Get-FileHash -Algorithm SHA256 dashboard/img/logo_pyp.png` devolvió `15038971C06A40E3A6A5714C3E07BEADE298C48D777E14C81A154DFE75A839C1`; System.Drawing informó 1448 × 1086 píxeles y tamaño 1.355.270 bytes. `git status --short -- dashboard/img/logo_pyp.png` mostró `??`, archivo sin seguimiento; se conserva intacto. La URL de referencia EAAB no fue accesible desde la herramienta de consulta. Se actualizan prompt.md, docs/arquitectura.md y docs/requisitos_dashboard.md con requisitos futuros sin implementar fases 03–11. No se realizaron commit ni push.

### Verificación final

La primera tentativa de abrir el logo con Bitmap falló por pasar un objeto PathInfo al constructor; se corrigió utilizando `(Resolve-Path ...).Path` y `$ErrorActionPreference=Stop`. System.Drawing confirmó `PNG: True`, 1448 × 1086 y lectura del último píxel OK. SHA-256 posterior: `15038971C06A40E3A6A5714C3E07BEADE298C48D777E14C81A154DFE75A839C1`, idéntico al inicial. `git ls-files --error-unmatch dashboard/img/logo_pyp.png` confirmó que aún no está versionado. `git diff --check` sin errores de espacios, con aviso LF/CRLF. No se ejecutaron pruebas de implementación por ser cambios documentales; las pruebas descritas son futuras. FASE 02C sigue pendiente de evidencias reales de systemd, uplinks y reconexión.

## Publicación definitiva de requisitos visuales y logo corporativo

### Prompt íntegro

# SAMEE-WATER — Publicación definitiva de requisitos visuales y logo corporativo

## ROL

Actúa como arquitecto senior de software IoT y responsable del control de versiones, documentación técnica y aseguramiento de calidad de SAMEE-WATER.

## TAREA

Publicar los cambios documentales correspondientes al dashboard, liquidación individual y logo corporativo original de PYP.

Leer y respetar AGENTS.md, prompt.md, codexrules.md y la bitácora maestra.

## 1. ARCHIVOS AUTORIZADOS

Publicar exclusivamente:

- prompt.md
- docs/arquitectura.md
- docs/requisitos_dashboard.md
- docs/bitacora/bitacora_maestra.md
- dashboard/img/logo_pyp.png

## 2. VERIFICACIÓN DEL LOGO

Ruta:

dashboard/img/logo_pyp.png

Formato: PNG.

Dimensiones: 1448 × 1086 píxeles.

SHA-256 esperado:

15038971C06A40E3A6A5714C3E07BEADE298C48D777E14C81A154DFE75A839C1

Verificar nuevamente el hash antes de publicar.

Conservar el archivo original sin modificaciones.

## 3. REQUISITOS APROBADOS

Conservar los requisitos documentados:

- Identidad corporativa PYP.
- Ventanas dinámicas únicamente para medidores habilitados.
- Dashboard individual por medidor.
- Vista de liquidación inspirada en el recibo EAAB.
- Histórico de consumos.
- Tarifas privadas.
- Liquidaciones individuales y masivas.
- PDF, Excel y CSV.
- Diseño responsive.
- Separación entre consumo, liquidación y diagnóstico.

## 4. CONTROL GIT

Autorizo expresamente realizar commit y push de los archivos indicados.

Rama autorizada:

feature/fase02-mqtt-ttn

Antes de publicar:

- Ejecutar git status.
- Revisar git diff.
- Ejecutar git diff --check.
- Verificar la integridad del logo.
- Verificar ausencia de credenciales y configuraciones privadas en los archivos candidatos.
- Agregar exclusivamente los archivos autorizados.

Mensaje de commit sugerido:

docs: define PYP dashboard and EAAB-inspired water consumption statement

Verificar coincidencia de los hashes local y remoto después de publicar.

Registrar la evidencia de publicación en la bitácora maestra y publicar su actualización documental.

## 5. RESTRICCIONES

- No utilizar git add indiscriminadamente.
- No realizar force push.
- No integrar en main.
- No modificar código funcional.
- No modificar la Raspberry.
- No modificar TTN ni RAK5146.
- No implementar todavía SQLite, API o dashboard.
- No iniciar FASE 03.
- No inventar resultados.
- Mantener pendiente la aprobación definitiva de FASE 02C.

## 6. FORMATO DE ENTREGA

1. Archivos publicados.
2. Hash SHA-256 del logo.
3. Verificaciones realizadas.
4. Hash de los commits.
5. Hash local y remoto finales.
6. Estado final de Git.
7. Actualización de bitácora.
8. Riesgos y pendientes.

Finalizar después de publicar los cambios autorizados.

### Verificaciones antes de publicar

`git status --short --branch` mostró la rama autorizada y exclusivamente cuatro documentos modificados y el logo sin seguimiento. `git diff` y `git diff --check` se revisaron; este último terminó sin errores, con aviso LF/CRLF. `Get-FileHash -Algorithm SHA256 dashboard/img/logo_pyp.png` confirmó 15038971C06A40E3A6A5714C3E07BEADE298C48D777E14C81A154DFE75A839C1. System.Drawing confirmó PNG, 1448 × 1086 y lectura del último píxel. Búsqueda en los cuatro documentos de patrones de tokens TTN y GitHub, claves privadas y asignaciones de credenciales: cero coincidencias; esta búsqueda no garantiza detectar todos los secretos posibles. `git check-ignore -v .env config/tarifas.yml captures/test.jsonl` confirmó exclusiones. No se ejecutaron pruebas de software por tratarse de documentación e imagen sin cambios funcionales. FASE 02C permanece pendiente de evidencia de systemd, uplinks y reconexión.

### Evidencia de publicación

`git diff --cached --check` terminó correctamente y `git diff --cached --name-only` confirmó exclusivamente los cinco archivos autorizados. `git commit -m "docs: define PYP dashboard and EAAB-inspired water consumption statement"` creó `cd15e6c099f1cbe62b1d192b4ccab18c27c8490d`; `git push origin feature/fase02-mqtt-ttn` finalizó con código 0. `git rev-parse HEAD` y `git ls-remote --heads origin refs/heads/feature/fase02-mqtt-ttn` devolvieron el mismo hash. La presente evidencia se publica en un commit documental adicional, cuyo hash final se verificará por separado. Sin force push ni integración en main.

## FASE 02C — evidencia real de despliegue systemd

### Prompt completo comunicado por el administrador

# SAMEE-WATER — FASE 02C: Evidencia real de despliegue systemd

## ROL

Actúa como arquitecto senior de software IoT, especialista en Linux, Raspberry Pi, MQTT, systemd y aseguramiento de calidad.

## TAREA

Registrar en la bitácora maestra las evidencias reales del despliegue permanente de SAMEE-WATER comunicadas por el administrador.

Leer AGENTS.md, prompt.md y codexrules.md.

## EVIDENCIAS REALES

Repositorio actualizado en Raspberry:

8d6bda9117e928a56c6bb9e51d09e6c1962b5f5c

Rama:

feature/fase02-mqtt-ttn

Actualización fast-forward exitosa.

Árbol de trabajo limpio.

Logo corporativo descargado:

dashboard/img/logo_pyp.png

Tamaño reportado: 1.355.270 bytes.

La comprobación SHA-256 en Raspberry permanece pendiente.

## SERVICIO SYSTEMD

- samee-water.service: active (running).
- Arranque automático: enabled.
- Fecha de inicio: 2026-12-16 20:51:53 UTC.
- PID: 6695.
- Python: 3.11.2.
- Drop-in laboratorio.conf instalado.
- Intervalo de diagnóstico: 300 segundos.
- Tiempo de operación observado: 21 minutos.
- CPU acumulada: 1.844 segundos.
- Tres tareas activas.
- Diez medidores configurados.
- Un medidor habilitado.

## MQTT

- CONNACK aceptado: 20:51:54.827642 UTC.
- SUBACK aceptado: 20:51:54.947387 UTC.
- Estado MQTT: connected.
- Cuatro resúmenes periódicos exitosos.
- Recibidos: 0.
- Válidos: 0.
- Inválidos: 0.
- Descartados: 0.
- Cola: 0.

No existen todavía capturas JSONL.

No interpretar la ausencia de uplinks durante 21 minutos como pérdida de paquetes.

Intervalo de transmisión estimado del Axioma: seis horas, pendiente de confirmación.

## SEGURIDAD

Archivo de credenciales:

/etc/samee-water/credentials.env

Permisos comprobados:

600 root:root

No acceder, mostrar ni registrar la credencial.

## INFRAESTRUCTURA

- ttn-gateway.service: active.
- lorawan-queue.service: active.
- Un único proceso receptor SAMEE-WATER detectado.

## RECURSOS

- RAM total: 1.8 GiB.
- RAM utilizada: 215 MiB.
- RAM disponible: 1.6 GiB.
- SWAP utilizada: 0 bytes.
- Almacenamiento disponible: 49 GB.
- Ocupación de disco: 10 %.
- Temperatura CPU: 55 °C.

Registrar estas cifras como mediciones puntuales, no como pruebas de carga prolongada.

## DICTAMEN

Despliegue permanente systemd: APROBADO para laboratorio.

Autenticación y suscripción MQTT mediante systemd: APROBADAS.

Recepción y decodificación de uplinks reales: PENDIENTES.

Reconexión automática real: PENDIENTE.

Estabilidad durante 24–48 horas: PENDIENTE.

Aprobación definitiva de FASE 02C: PENDIENTE.

## RESTRICCIONES

- No modificar código funcional.
- No modificar servicios de la Raspberry.
- No modificar RAK5146 ni lorawan_queue.
- No modificar TTN.
- No inventar resultados.
- No iniciar FASE 03.
- No crear bitácoras paralelas.
- No realizar commit ni push sin autorización posterior.

## DOCUMENTACIÓN

Actualizar exclusivamente:

docs/bitacora/bitacora_maestra.md

Incluir el prompt completo y las evidencias comunicadas por el administrador.

## FORMATO DE ENTREGA

1. Evidencias registradas.
2. Validación systemd.
3. Validación MQTT.
4. Recursos disponibles.
5. Riesgos y pendientes.
6. Dictamen.
7. Estado Git.

Detenerse antes de commit y push.

### Procedencia y alcance de la evidencia

Las observaciones anteriores y el dictamen de laboratorio fueron comunicados por el administrador. No se accedió a la Raspberry ni se verificaron independientemente sus salidas durante esta actualización. Las cifras de recursos corresponden a una medición puntual; 21 minutos sin uplinks no prueban pérdida, y el intervalo de seis horas sigue sin confirmar. La suma SHA-256 del logo en Raspberry, la recepción y decodificación real, la reconexión y estabilidad de 24–48 horas siguen pendientes. La conexión MQTT QoS 0 no garantiza recuperar paquetes durante desconexiones. No se consultó ni registró el valor de la credencial. No se realizaron pruebas de software, cambios de servicios, commit ni push.

En el PC, `git status --short --branch` mostró inicialmente la rama feature/fase02-mqtt-ttn sin cambios; `git log -1 --format='%H %s'` mostró 8d6bda9117e928a56c6bb9e51d09e6c1962b5f5c. Se actualizará exclusivamente esta bitácora.

## Publicación de evidencias del despliegue systemd

### Prompt completo

# SAMEE-WATER — Publicación de evidencias del despliegue systemd

## ROL

Actúa como responsable de control de versiones y aseguramiento de calidad del proyecto SAMEE-WATER.

## TAREA

Autorizo expresamente realizar commit y push de la actualización documental correspondiente a las evidencias reales del despliegue systemd.

Publicar exclusivamente:

docs/bitacora/bitacora_maestra.md

Rama autorizada:

feature/fase02-mqtt-ttn

## PROCEDIMIENTO

1. Leer AGENTS.md, prompt.md y codexrules.md.
2. Verificar el estado de Git.
3. Revisar los cambios de la bitácora.
4. Ejecutar git diff --check.
5. Comprobar ausencia de credenciales y secretos.
6. Realizar commit y push.
7. Verificar coincidencia de hashes local y remoto.
8. Registrar el presente prompt y la evidencia de publicación en la bitácora maestra.
9. Publicar la actualización documental correspondiente.

## RESTRICCIONES

- No modificar código funcional.
- No modificar la Raspberry.
- No modificar RAK5146, lorawan_queue ni TTN.
- No iniciar FASE 03.
- No integrar en main.
- No utilizar force push.
- No inventar resultados.
- Mantener pendiente la aprobación definitiva de FASE 02C.

## FORMATO DE ENTREGA

- Archivos publicados.
- Verificaciones realizadas.
- Hash de los commits.
- Hash final local y remoto.
- Estado del árbol de trabajo.
- Pendientes de validación.

Finalizar después de publicar las evidencias autorizadas.

### Evidencia de publicación

`git status --short --branch` mostró solo la bitácora modificada en feature/fase02-mqtt-ttn. Se revisó `git diff -- docs/bitacora/bitacora_maestra.md`; `git diff --check` y `git diff --cached --check` no informaron errores, con aviso LF/CRLF. La búsqueda en la bitácora de patrones de tokens TTN y GitHub, cabeceras de claves privadas y asignaciones de credenciales devolvió cero coincidencias; no garantiza detectar todos los secretos posibles. `git diff --cached --name-only` confirmó únicamente docs/bitacora/bitacora_maestra.md. No se ejecutaron pruebas de software por ser actualización documental.

`git commit -m "docs: record systemd laboratory deployment evidence"` creó e1c41f2f4028313635d47b76dea985aa50545447; `git push origin feature/fase02-mqtt-ttn` finalizó con código 0. `git rev-parse HEAD` y `git ls-remote --heads origin refs/heads/feature/fase02-mqtt-ttn` devolvieron ese mismo hash. Esta anotación se publica en un segundo commit documental. El dictamen de systemd y MQTT procede del administrador; uplinks, reconexión, estabilidad y aprobación definitiva de FASE 02C permanecen pendientes.

## FASE 02D — prototipo web de laboratorio

### Prompt completo

# SAMEE-WATER — FASE 02D: Prototipo web corporativo y visualización individual de medidores

## 1. ROL

Actúa como arquitecto senior de software IoT, especialista en:

- Python.
- FastAPI.
- HTML5, CSS3 y JavaScript.
- Chart.js.
- Diseño UX/UI de dashboards industriales.
- Raspberry Pi 4 y Linux Debian.
- Systemd.
- Telemedición de agua.
- Sistemas de liquidación de consumos.
- Seguridad informática.
- Optimización de aplicaciones Edge Computing.

El producto debe tener una presentación profesional, comercial, moderna y coherente con la identidad corporativa de PYP Tecnología Electrónica S.A.S.

## 2. TAREA

Implementar la FASE 02D de SAMEE-WATER, correspondiente a una primera interfaz web funcional de laboratorio que permita visualizar:

- Dashboard general.
- Medidores habilitados.
- Dashboard individual de cada medidor.
- Histórico de consumo.
- Vista preliminar de liquidación tipo recibo EAAB.
- Diagnóstico de comunicaciones.
- Estado de disponibilidad de mediciones.

El administrador autoriza expresamente esta subfase de desarrollo visual en paralelo con la validación de la FASE 02C.

No se autoriza todavía la implementación definitiva de la FASE 03 ni el cierre de la FASE 02C.

## 3. LECTURA OBLIGATORIA

Antes de realizar cualquier modificación, leer íntegramente:

- AGENTS.md
- prompt.md
- codexrules.md
- docs/arquitectura.md
- docs/requisitos_dashboard.md
- docs/instalacion_raspberry.md
- docs/integracion_mqtt_ttn.md
- docs/bitacora/bitacora_maestra.md

Revisar la estructura completa del repositorio y reutilizar los componentes existentes cuando sea posible.

No eliminar funcionalidades implementadas previamente.

## 4. ESTADO ACTUAL DEL PROYECTO

Repositorio:

https://github.com/pyptec/SAMEE-WATER.git

Rama actual:

feature/fase02-mqtt-ttn

Último hash publicado informado:

1ecbe936dcda7ae44744ca9bed8a82b56b9ad70a

Entorno objetivo:

- Raspberry Pi 4 de 2 GB.
- Debian 12.
- Python 3.11.2.
- Gateway RAK5146.
- Receptor MQTT TLS operativo.
- Diez medidores configurados.
- Un medidor habilitado.
- Servicio samee-water.service activo y habilitado.

Recursos disponibles reportados:

- RAM disponible: 1,6 GiB.
- Almacenamiento disponible: 49 GB.
- Temperatura CPU: 55 °C.
- SWAP utilizada: 0 bytes.

Estas cifras son mediciones puntuales y no resultados de pruebas de carga.

La recepción y decodificación de uplinks reales, reconexión y estabilidad de 48 horas continúan pendientes.

## 5. IDENTIDAD CORPORATIVA

Utilizar obligatoriamente el logo original:

dashboard/img/logo_pyp.png

Ubicación en el PC:

D:\promate\raspberry\SAMEE-WATER\dashboard\img\logo_pyp.png

Características verificadas:

- Formato PNG.
- Dimensiones: 1448 × 1086 píxeles.
- SHA-256:

15038971C06A40E3A6A5714C3E07BEADE298C48D777E14C81A154DFE75A839C1

No modificar el archivo original.

Mostrar:

- Logo PYP en la parte superior izquierda.
- Nombre SAMEE-WATER.
- Subtítulo: Sistema inteligente de gestión y medición de agua.
- Identidad corporativa consistente en todas las páginas.
- Pie de página con PYP Tecnología Electrónica S.A.S.
- Referencia corporativa: www.pyptecnologia.com.

Utilizar recursos gráficos locales.

No depender de servicios CDN ni de Internet para cargar estilos, fuentes, iconos o librerías JavaScript.

## 6. DASHBOARD PRINCIPAL

Implementar una página inicial que muestre únicamente los medidores habilitados en la configuración.

La cantidad de tarjetas debe ser completamente dinámica.

Comportamiento:

- Cero medidores: mensaje informativo.
- Un medidor: una tarjeta.
- Dos medidores: dos tarjetas contiguas.
- Tres medidores: tres tarjetas.
- Diez medidores: diez tarjetas.

No mostrar tarjetas de medidores deshabilitados.

No crear posiciones vacías.

No codificar manualmente diez tarjetas.

No limitar permanentemente la cantidad de medidores.

Utilizar CSS Grid responsive.

Cuando exista un único medidor, aprovechar adecuadamente el ancho disponible sin generar una tarjeta excesivamente grande.

Cuando existan varios medidores, distribuirlos de forma ordenada y proporcional.

### 6.1 Indicadores generales

Mostrar:

- Medidores habilitados.
- Medidores con comunicación vigente.
- Medidores con comunicación atrasada.
- Medidores sin datos.
- Consumo consolidado del período.
- Última actualización.
- Estado de disponibilidad de datos.

No presentar un consumo consolidado definitivo cuando existan datos insuficientes.

### 6.2 Tarjeta individual

Cada tarjeta debe incluir:

- Nombre configurable del apartamento o inmueble.
- Identificador del medidor.
- Icono de medidor de agua.
- Lectura acumulada en m³.
- Consumo del día.
- Consumo del mes.
- Consumo del año.
- Costo del período, cuando esté disponible.
- Minigráfica de consumo.
- Última recepción.
- Estado de comunicación.
- Estado de batería, si existe información válida.
- Estado de alarmas.
- Botón Ver detalle.

Cada tarjeta deberá permitir acceder a una página independiente del medidor.

No utilizar datos inventados para completar los indicadores.

Cuando no existan mediciones, mostrar:

- Sin datos.
- Esperando primera medición.
- No disponible.

No mostrar cero como sustituto de un dato inexistente.

## 7. DASHBOARD INDIVIDUAL

Implementar una página individual para cada medidor habilitado.

Ruta propuesta:

/medidores/{meter_id}

Incluir un botón para regresar al dashboard principal.

Organizar la página mediante tres pestañas:

- Consumo.
- Liquidación.
- Diagnóstico.

### 7.1 Pestaña Consumo

Incluir indicadores de:

- Lectura acumulada.
- Consumo del período.
- Consumo diario.
- Consumo mensual.
- Consumo anual.
- Promedio diario.
- Comparación con el período anterior.
- Calidad y disponibilidad de datos.

Incluir filtros Desde–Hasta con:

- Fecha.
- Hora.
- Minutos.

Proporcionar accesos rápidos:

- Hoy.
- Ayer.
- Últimos siete días.
- Este mes.
- Mes anterior.
- Este año.
- Período personalizado.

Preparar componentes gráficos para:

- Lectura acumulada.
- Consumo histórico.
- Consumo diario.
- Consumo mensual.
- Consumo anual.
- Comparación entre períodos.

Las gráficas deben mostrar estados vacíos adecuados cuando no existan datos.

No reconstruir históricos ni distribuir artificialmente el consumo entre horas.

### 7.2 Pestaña Liquidación

Diseñar una vista preliminar inspirada en la organización funcional del recibo de agua de la Empresa de Acueducto y Alcantarillado de Bogotá, conservando la identidad de PYP.

No utilizar el logo de EAAB.

No presentar el documento como factura oficial.

Encabezado:

- Logo PYP.
- SAMEE-WATER.
- Liquidación individual de consumo de agua.
- Nombre del inmueble.
- Apartamento.
- Identificación del medidor.
- Referencia interna.
- Período de liquidación.
- Fecha de expedición.

Indicadores destacados:

- Consumo del período en m³.
- Total liquidado en COP.
- Lectura anterior.
- Lectura actual.
- Número de días.
- Consumo promedio diario.

Gráfica histórica:

- Últimos seis períodos mensuales.
- Alternativamente, últimos tres períodos bimestrales.
- Resaltar el período actual.
- Comparación del consumo con períodos anteriores.

Tabla económica:

- Concepto.
- Cantidad.
- Unidad.
- Tarifa unitaria.
- Valor total.

Conceptos previstos:

- Consumo de acueducto.
- Cargo fijo de acueducto.
- Consumo de alcantarillado.
- Cargo fijo de alcantarillado.
- Otros cargos autorizados.
- Ajustes.
- Total.

En esta fase no implementar el motor económico definitivo.

Mostrar los campos económicos como no disponibles hasta contar con tarifas autorizadas y datos suficientes.

Incluir una leyenda visible:

Documento preliminar de visualización. No constituye una factura oficial de EAAB ni una liquidación definitiva de consumo.

Preparar visualmente las acciones futuras:

- Generar PDF.
- Exportar Excel.
- Exportar CSV.
- Imprimir.

No simular descargas ni acciones exitosas. Identificar las funcionalidades pendientes y mantener deshabilitados los botones no implementados.

### 7.3 Pestaña Diagnóstico

Mostrar cuando exista información verificable:

- Modelo del medidor.
- Identificador interno.
- Estado de habilitación.
- Última recepción.
- Estado de comunicación.
- Intervalo de transmisión configurado.
- RSSI.
- SNR.
- Estado de batería.
- Alarmas.
- Calidad de timestamps.
- Cobertura de mediciones.
- Fuente de datos.

El intervalo de transmisión de seis horas informado por el administrador continúa siendo provisional.

No declarar que un medidor presenta una falla únicamente porque todavía no ha enviado información.

## 8. INTEGRACIÓN PROVISIONAL CON DATOS REALES

La FASE 02D no implementará todavía SQLite definitiva.

Crear una capa de acceso a datos desacoplada y de solo lectura, que pueda ser sustituida posteriormente por la capa de persistencia de la FASE 03.

Fuentes autorizadas:

- Configuración de medidores existente.
- Capturas JSONL generadas por SAMEE-WATER.

Rutas:

/etc/samee-water/medidores.yml

/var/lib/samee-water/captures/

Antes de implementar el lector, revisar el esquema real generado por el receptor MQTT.

No inventar campos ni estructuras.

Si existen capturas JSONL válidas, permitir visualizar exclusivamente información respaldada por esos registros.

Si no existen capturas, mantener la interfaz funcional mostrando estados sin datos.

### 8.1 Seguridad del lector provisional

- Abrir archivos exclusivamente en modo lectura.
- No modificar capturas.
- No eliminar capturas.
- No afectar la rotación de archivos.
- Tolerar una última línea incompleta mientras el receptor escribe.
- Gestionar archivos inexistentes.
- Gestionar registros inválidos.
- Evitar duplicación de registros.
- Limitar lecturas y uso de memoria.
- No cargar indiscriminadamente todos los archivos en cada solicitud.
- No bloquear el receptor MQTT.
- No realizar cálculos históricos no validados.

La visualización provisional no constituye validación definitiva de la FASE 02C.

## 9. ARQUITECTURA WEB

Utilizar FastAPI como servidor web, con endpoints provisionales claramente identificados y versionados.

Propuesta de estructura, adaptable a la organización existente:

- dashboard/
  - index.html
  - img/
  - css/
  - js/
  - vendor/

- src/samee_water/web/
  - app.py
  - routes.py
  - data_provider.py

Reutilizar la estructura existente si resulta más adecuada.

Implementar separación entre:

- Presentación.
- Rutas.
- Validación de solicitudes.
- Acceso provisional a datos.
- Configuración.

Rutas propuestas:

GET /

GET /medidores/{meter_id}

GET /api/v0/medidores

GET /api/v0/medidores/{meter_id}

GET /api/v0/medidores/{meter_id}/lecturas

GET /api/v0/estado

GET /health

Estas rutas corresponden exclusivamente al prototipo y no sustituyen la API definitiva de la FASE 05.

Documentar las decisiones arquitectónicas.

## 10. SERVICIO SYSTEMD INDEPENDIENTE

Preparar:

systemd/samee-water-web.service

Características:

- Servicio independiente del receptor MQTT.
- Usuario sin privilegios de root.
- Entorno virtual independiente o gestionado de forma compatible con el existente.
- Directorio de trabajo explícito.
- Reinicio automático ante fallos.
- Registro en journald.
- Acceso de solo lectura a configuraciones y capturas.
- Sin acceso a credentials.env.
- Sin necesidad de utilizar la API Key TTN.
- Sin permisos para modificar la configuración MQTT.
- Sin dependencias que reinicien o detengan los servicios del gateway.

Puerto propuesto:

8000

Verificar disponibilidad del puerto antes del despliegue.

El acceso deberá realizarse mediante:

http://IP-DE-LA-RASPBERRY:8000

Mantener acceso restringido al entorno de laboratorio.

No publicar el servicio directamente en Internet.

Mientras no exista autenticación y autorización definitiva, limitar la exposición del servicio. Documentar el acceso mediante túnel SSH como opción segura y los requisitos para habilitarlo posteriormente en la LAN.

Preparar comandos de instalación, activación, comprobación y reversión.

No instalar ni activar directamente el servicio en la Raspberry durante esta tarea.

## 11. OPTIMIZACIÓN PARA RASPBERRY PI

El equipo dispone de 2 GB de RAM y también ejecuta el gateway LoRaWAN.

Evitar:

- Frameworks frontend pesados.
- Procesos web innecesarios.
- Múltiples workers sin justificación.
- Recargas completas frecuentes.
- Consultas que recorran archivos completos repetidamente.
- Dependencias innecesarias.
- Consumo excesivo de memoria.

Utilizar HTML, CSS y JavaScript nativo.

Utilizar Chart.js local si resulta apropiado para las gráficas.

Actualizar los indicadores automáticamente mediante consultas ligeras.

Proponer inicialmente una actualización cada 60 segundos, configurable.

No confundir la actualización de la interfaz con la frecuencia real de transmisión de los medidores.

## 12. SEGURIDAD

Implementar desde el prototipo:

- Validación de identificadores de medidores.
- Validación de fechas y períodos.
- Prevención de acceso arbitrario a archivos.
- Escape seguro de textos.
- Protección frente a inyección HTML.
- Límites de consultas.
- Manejo adecuado de errores HTTP.
- Exclusión de medidores deshabilitados en la API.
- Protección de archivos privados.
- Separación entre recursos estáticos y configuración privada.

No exponer:

- API Key TTN.
- credentials.env.
- mqtt.yml.
- medidores.yml completo.
- tarifas.yml.
- Rutas privadas del sistema.
- Trazas internas de excepciones.

No implementar operaciones de escritura sobre medidores ni tarifas en esta fase.

## 13. CRITERIOS DE ACEPTACIÓN

### 13.1 Funcionales

Verificar mediante pruebas reales en el PC:

- Carga correcta de la página principal.
- Logo original visible.
- Navegación entre páginas.
- Visualización de cero medidores.
- Visualización de un medidor.
- Visualización de dos medidores.
- Visualización de cinco medidores.
- Visualización de diez medidores.
- Exclusión de medidores deshabilitados.
- Medidor habilitado sin datos.
- Medidor habilitado con comunicación atrasada.
- Captura JSONL inexistente.
- Captura JSONL válida mediante fixture.
- Captura JSONL incompleta.
- Captura JSONL inválida.
- Acceso a medidor inexistente.
- Acceso a medidor deshabilitado.
- Filtros de fechas.
- Vista preliminar de liquidación.
- Pestaña de diagnóstico.

Las pruebas con fixtures deberán identificarse expresamente como pruebas sintéticas.

### 13.2 Visuales

Verificar resoluciones:

- 320 px.
- 360 px.
- 390 px.
- 768 px.
- 1024 px.
- 1366 px.
- 1920 px.

Comprobar:

- Ausencia de desplazamiento horizontal involuntario.
- Legibilidad.
- Proporciones correctas del logo.
- Distribución dinámica de tarjetas.
- Navegación táctil.
- Presentación de tablas.
- Estados vacíos.
- Contraste visual.
- Diseño profesional.

Ejecutar pruebas con navegador real si las herramientas disponibles lo permiten.

Guardar evidencias de capturas de pantalla.

No afirmar que se realizaron pruebas visuales si no fueron ejecutadas.

### 13.3 Regresión

Ejecutar las 44 pruebas existentes del proyecto y las nuevas pruebas desarrolladas.

Reportar:

- Cantidad real de pruebas.
- Aprobadas.
- Fallidas.
- Omitidas.
- Tiempo de ejecución.
- Versiones de Python utilizadas.

No reducir ni eliminar pruebas existentes para obtener resultados favorables.

## 14. EVIDENCIAS VISUALES

Generar capturas reales del prototipo ejecutado en el PC, cuando exista disponibilidad de navegador automatizado.

Entregar evidencias de:

1. Dashboard general con un medidor.
2. Dashboard general con dos medidores.
3. Dashboard general con diez medidores.
4. Dashboard individual de consumo.
5. Liquidación preliminar tipo recibo EAAB.
6. Diagnóstico.
7. Visualización desde celular.
8. Dashboard sin mediciones.

Guardar las evidencias en un directorio de documentación apropiado.

Identificar claramente las configuraciones sintéticas.

No incluir credenciales, información privada ni tarifas reales en las capturas.

## 15. DESPLIEGUE PROPUESTO

Preparar el procedimiento completo para que el administrador pueda desplegar posteriormente la versión autorizada en la Raspberry.

Incluir:

- Actualización Git.
- Instalación segura de dependencias nuevas.
- Comprobación de puerto.
- Verificación de permisos.
- Instalación de systemd.
- Activación del servicio web.
- Consulta de logs.
- Verificación del endpoint /health.
- Obtención de la IP de la Raspberry.
- Acceso desde el navegador.
- Procedimiento de reversión.

Garantizar que el procedimiento no requiera detener samee-water.service ni los servicios del gateway.

## 16. PROTECCIÓN DE LA INFRAESTRUCTURA

No modificar, detener ni reiniciar:

- ttn-gateway.service.
- lorawan-queue.service.
- samee-water.service.
- NetworkManager.service.
- ModemManager.service.
- ssh.service.
- systemd-timesyncd.service.

No modificar:

- /opt/ttn-gateway.
- /home/pi/lorawan_queue.
- Configuración física RAK5146.
- Configuración TTN.
- Decodificador JavaScript TTN.
- Configuración del Axioma.
- Credenciales MQTT existentes.

No reiniciar la Raspberry.

La captura real de la FASE 02C debe continuar independientemente de la implementación web.

## 17. BITÁCORA MAESTRA

Actualizar exclusivamente la bitácora acumulativa:

docs/bitacora/bitacora_maestra.md

Incluir:

- Prompt completo.
- Rol.
- Tarea.
- Restricciones.
- Arquitectura implementada.
- Decisiones técnicas.
- Archivos nuevos y modificados.
- Código relevante implementado.
- Comandos realmente ejecutados.
- Resultados reales de las pruebas.
- Evidencias visuales.
- Limitaciones.
- Dependencias futuras.
- Procedimiento de despliegue.
- Procedimiento de reversión.

Actualizar los documentos técnicos relacionados cuando corresponda.

No crear bitácoras paralelas.

## 18. RESTRICCIONES GIT

Todo desarrollo debe realizarse en el PC:

D:\promate\raspberry\SAMEE-WATER

Mantener la rama actual durante esta subfase, salvo que exista una restricción expresa en AGENTS.md.

La Raspberry únicamente descargará versiones publicadas y autorizadas.

No realizar commit ni push todavía.

No integrar en main.

No utilizar force push.

No publicar:

- Credenciales.
- Tarifas reales.
- Configuraciones privadas.
- Capturas reales de medidores.
- Información personal.

Detenerse antes de publicar hasta recibir autorización directa del administrador.

## 19. RESTRICCIONES DE ALCANCE

No implementar todavía:

- SQLite definitiva.
- Migraciones de base de datos.
- Reconstrucción definitiva de históricos.
- Motor económico.
- Facturación definitiva.
- Generación definitiva de PDF.
- API REST definitiva.
- Administración de usuarios.
- Integración AWS.

No iniciar FASE 03.

No declarar aprobada definitivamente FASE 02C.

No inventar resultados.

Todo resultado reportado debe proceder de una ejecución, prueba o evidencia identificable.

## 20. FORMATO DE ENTREGA

Presentar:

1. Resumen ejecutivo.
2. Auditoría del estado inicial.
3. Arquitectura web implementada.
4. Archivos nuevos y modificados.
5. Dependencias incorporadas.
6. Integración del logo PYP.
7. Dashboard dinámico.
8. Dashboard individual.
9. Vista preliminar tipo recibo EAAB.
10. Integración provisional con capturas JSONL.
11. Seguridad.
12. Optimización para Raspberry Pi.
13. Resultados reales de pruebas.
14. Evidencias visuales.
15. Procedimiento de instalación.
16. Procedimiento de activación systemd.
17. Comandos para ingresar a la web.
18. Procedimiento de reversión.
19. Actualización de bitácora.
20. Estado Git.
21. Riesgos y pendientes.
22. Dictamen técnico de FASE 02D.

Finalizar con una versión candidata funcional en el PC, preparada para despliegue en Raspberry.

No realizar commit ni push hasta recibir autorización posterior.

### Evidencias y decisiones

Se implementó un prototipo FastAPI v0, lector JSONL limitado y de solo lectura, recursos locales y unidad systemd web separada. La captura usa classification=reading, dev_eui, meter_id, received_local_utc y reading.volume_liters según el receptor existente; solo se expone una proyección. La configuración existente limita a diez medidores. No se calcula consumo ni tarifa, no se valida recepción real de FASE 02C ni se inicia FASE 03. Las capturas reales son privadas y no se usan en pruebas. El umbral de 24 h es provisional, no detecta una falla. Los permisos 0600 de capturas pueden impedir al usuario web separado leerlas; es un pendiente para despliegue.

En Windows, Python 3.10.6 global con FastAPI 0.115.14, Uvicorn 0.34.3 y httpx 0.28.1: `PYTHONPATH=src; python -m unittest discover -s tests` ejecutó 49 pruebas en 7.058 s, OK, cero fallidas y omitidas; cinco nuevas pruebas web usan datos sintéticos. FastAPI no estaba instalado en los entornos virtuales 3.10 y 3.12; un intento de instalación se interrumpió sin completar. Los resultados no demuestran compatibilidad en Python 3.12 o Raspberry. Ver docs/fase02d_web.md para comandos propuestos de instalación y reversión, no ejecutados en Raspberry.

### Verificaciones adicionales y evidencias visuales

Con `.venv/Scripts/python.exe` Python 3.12.1 se ejecutaron por separado las 44 pruebas anteriores: decoder 15 en 0.009 s; perfiles 8 en 0.275 s; MQTT 20 en 4.091 s; importación 1 en 0.013 s; todas OK. La batería web no se ejecutó en 3.12 porque FastAPI no estaba instalado en ese entorno; no se afirma compatibilidad comprobada del prototipo en 3.12.

Se ejecutaron Chrome headless y Uvicorn en localhost con configuraciones sintéticas. A 320, 360, 390, 768, 1024, 1366 y 1920 px el cálculo `document.documentElement.scrollWidth > innerWidth` devolvió false en la página general de diez medidores. Se generaron capturas sintéticas en docs/evidencias_02d/: uno sin datos, dos (respuesta API simulada), diez, móvil, consumo, liquidación y diagnóstico. Otra prueba de navegador confirmó que el acceso rápido Hoy completa las fechas, que el aviso preliminar es visible y que la pestaña Diagnóstico abre. No constituyen pruebas con mediciones reales ni de carga. No se probaron visualmente todos los criterios de accesibilidad, contraste o interacción táctil.

Se mantiene pendiente verificar instalación independiente, permisos efectivos de las capturas 0600, servicio systemd y rendimiento en Raspberry. No se ha cerrado FASE 02C.

Se incorporó `SAMEE_WEB_REFRESH_SECONDS` (10–3600, 60 por defecto) para controlar la actualización web y el caché. Tras ese cambio, `python -m unittest discover -s tests -p test_web_phase02d.py` en Python 3.10.6 ejecutó 5 pruebas en 0.855 s, OK. Las capturas del navegador se generaron antes de este último ajuste de intervalo; el cambio posterior no se sometió nuevamente a verificación visual. El prototipo no grafica históricos, no valida físicamente alarmas, no determina cobertura ni expone liquidaciones definitivas.

## FASE 02D.1 — validación de candidata web

### Prompt completo

# SAMEE-WATER — FASE 02D.1: Validación y preparación del despliegue web en Raspberry

## 1. ROL

Actúa como arquitecto senior de software IoT, especialista en:

- Python y FastAPI.
- Linux Debian 12.
- Raspberry Pi 4.
- Systemd.
- Seguridad y permisos POSIX.
- ACL de Linux.
- HTML, CSS y JavaScript.
- Pruebas automatizadas.
- Optimización de sistemas Edge Computing.
- Git y aseguramiento de calidad.

## 2. TAREA

Resolver las observaciones técnicas de la FASE 02D y preparar una versión candidata del dashboard SAMEE-WATER para su despliegue en Raspberry.

El objetivo inmediato es permitir al administrador ingresar a la web desde su computador, consultar los medidores habilitados, visualizar el dashboard individual y revisar la liquidación preliminar tipo EAAB.

No iniciar FASE 03.

No afectar la operación permanente del receptor MQTT.

## 3. LECTURA OBLIGATORIA

Leer:

- AGENTS.md
- prompt.md
- codexrules.md
- docs/arquitectura.md
- docs/requisitos_dashboard.md
- docs/fase02d_web.md
- docs/instalacion_raspberry.md
- docs/integracion_mqtt_ttn.md
- docs/bitacora/bitacora_maestra.md

Auditar los archivos nuevos y modificados correspondientes a FASE 02D.

## 4. EVIDENCIAS DE LA FASE 02D

Conservar los resultados realmente obtenidos:

- 49 pruebas aprobadas en Python 3.10.6.
- 44 pruebas anteriores aprobadas en Python 3.12.1.
- Cinco pruebas web pendientes en Python 3.12.1.
- Cinco pruebas web repetidas correctamente después del ajuste del intervalo de actualización.
- Pruebas Chrome con diez medidores sintéticos.
- Resoluciones verificadas: 320, 360, 390, 768, 1024, 1366 y 1920 px.
- Sin desbordamiento horizontal detectado en esas pruebas.
- Logo original PYP sin modificaciones.
- Lector provisional JSONL de solo lectura.
- Sin cálculos económicos definitivos.
- Sin implementación SQLite.

No presentar estas pruebas como validaciones ejecutadas en Raspberry.

## 5. AUDITORÍA DE PERMISOS

Revisar los permisos requeridos por:

/etc/samee-water/medidores.yml

/var/lib/samee-water/captures/

/var/lib/samee-water/captures/uplinks.jsonl

Archivos JSONL rotados.

Considerar que samee-water.service utiliza:

User=pi

Group=pi

UMask=0077

Las capturas pueden tener permisos 0600 y los directorios 0700.

El servicio web deberá tener una identidad sin privilegios de root, preferiblemente independiente del usuario pi.

Evaluar alternativas:

- Grupo dedicado con permisos restringidos.
- ACL específicas de lectura.
- ACL predeterminadas para nuevas capturas.
- Proyección pública mínima de datos mediante un mecanismo desacoplado.
- Otra alternativa técnicamente justificada.

No asumir que una ACL predeterminada garantiza acceso a archivos nuevos cuando la aplicación crea archivos explícitamente con modo 0600.

Revisar el código real de creación y rotación de capturas.

La solución debe conservar el acceso de lectura después de crear o rotar archivos.

Verificar que el usuario web:

- Puede leer la información autorizada.
- No puede modificar las capturas.
- No puede eliminar las capturas.
- No puede modificar medidores.yml.
- No puede leer credentials.env.
- No puede leer tarifas.yml.
- No puede leer mqtt.yml.
- No puede acceder arbitrariamente a archivos privados.

No utilizar chmod 777.

No hacer públicos los archivos JSONL.

No ampliar indiscriminadamente los permisos del usuario pi.

No modificar ni reiniciar el receptor MQTT actualmente desplegado.

Si la solución requiere modificar el receptor o su unidad systemd, informar el bloqueo y presentar una alternativa desacoplada antes de ejecutar cambios.

## 6. AUDITORÍA DEL SERVICIO WEB

Revisar:

systemd/samee-water-web.service

Verificar:

- Usuario y grupo.
- Directorio de trabajo.
- Entorno virtual.
- ExecStart.
- Reinicio automático.
- Logging en journald.
- Cierre controlado.
- Protección de archivos.
- NoNewPrivileges.
- PrivateTmp.
- ProtectSystem.
- Restricciones de escritura.
- Acceso independiente de las credenciales MQTT.

Utilizar un único worker inicialmente.

El servicio web debe funcionar independientemente de:

- samee-water.service.
- ttn-gateway.service.
- lorawan-queue.service.

No crear dependencias que puedan detener o reiniciar dichos servicios.

Preparar un entorno virtual web independiente si ello permite evitar modificaciones en el entorno Python del receptor activo.

## 7. ACCESO DESDE EL NAVEGADOR

Puerto propuesto:

8000

Preparar dos modalidades:

### Modalidad A: acceso seguro de laboratorio

Escuchar inicialmente en:

127.0.0.1:8000

Acceder mediante túnel SSH desde Windows:

ssh -N -L 8000:127.0.0.1:8000 pi@IP-RASPBERRY

Abrir:

http://127.0.0.1:8000

### Modalidad B: acceso local LAN

Documentar cómo habilitar posteriormente el acceso mediante:

http://IP-RASPBERRY:8000

Limitar el acceso a una red de laboratorio autorizada.

No habilitar acceso público a Internet.

No modificar automáticamente reglas de firewall ni configuración de red.

No asumir que el puerto está disponible.

Preparar comandos de comprobación de la disponibilidad del puerto.

## 8. DASHBOARD

Conservar todas las funcionalidades implementadas en FASE 02D.

Verificar especialmente:

- Logo PYP original.
- Dashboard general.
- Ventanas dinámicas.
- Solo medidores habilitados.
- Navegación individual.
- Pestaña Consumo.
- Pestaña Liquidación.
- Pestaña Diagnóstico.
- Filtros de fechas.
- Actualización periódica.
- Mensajes sin datos.
- Liquidación preliminar tipo EAAB.

No mostrar consumos ficticios en el despliegue real.

No mostrar tarifas inventadas.

No interpretar falta de datos como consumo cero.

Verificar que una sola tarjeta tenga una presentación profesional y proporciones adecuadas.

Mantener la configuración sintética separada de la configuración real.

## 9. LECTOR JSONL

Auditar el lector provisional existente.

Verificar mediante pruebas:

- Archivo inexistente.
- Archivo vacío.
- Última línea incompleta.
- JSON inválido.
- Lectura durante rotación.
- Registros duplicados.
- Medidor deshabilitado.
- Identificador inexistente.
- Límites de lectura.
- Archivos grandes.
- Timestamps inválidos.
- Ausencia de campos opcionales.
- Reinicios del contador.

No reconstruir históricos sin evidencia suficiente.

No calcular consumos definitivos mediante diferencias no validadas.

Diferenciar lectura acumulada, consumo del período y ausencia de información.

Evitar que una captura inválida provoque la caída del servicio web.

## 10. PRUEBAS DE SOFTWARE

Completar las pruebas web en Python 3.12.1.

Instalar las dependencias necesarias únicamente en el entorno de desarrollo correspondiente.

Ejecutar todas las pruebas existentes y nuevas en:

- Python 3.10.6.
- Python 3.12.1.

Si existe un entorno Linux accesible en el PC, utilizarlo para comprobar permisos, ACL y sintaxis de la unidad systemd cuando sus capacidades lo permitan.

No afirmar que una prueba en Windows valida permisos Linux.

No afirmar que una prueba Linux simulada equivale a una prueba ejecutada en Raspberry.

Preparar los comandos exactos para ejecutar las pruebas en Python 3.11.2 de Raspberry después de publicar.

## 11. PRUEBAS VISUALES

Completar las verificaciones pendientes:

- Contraste.
- Legibilidad.
- Navegación por teclado.
- Etiquetas accesibles.
- Tamaño de controles táctiles.
- Estados vacíos.
- Navegación entre pestañas.
- Diseño de liquidación individual.
- Proporciones del logo.
- Ausencia de desbordamientos.

Repetir las capturas visuales después del último ajuste funcional.

Guardar únicamente evidencias sintéticas.

No publicar capturas reales de clientes o medidores.

## 12. PREPARACIÓN DEL DESPLIEGUE

Entregar comandos completos, ordenados y listos para copiar y pegar en Raspberry para:

1. Verificar el estado actual de los tres servicios existentes.
2. Actualizar Git mediante pull fast-forward.
3. Verificar el hash publicado.
4. Verificar el SHA-256 del logo PYP.
5. Crear el entorno virtual web independiente.
6. Instalar dependencias web.
7. Crear el usuario web cuando corresponda.
8. Configurar acceso restringido de lectura.
9. Comprobar permisos efectivos.
10. Ejecutar pruebas.
11. Verificar disponibilidad del puerto 8000.
12. Verificar la unidad systemd.
13. Instalar la unidad web.
14. Activar el servicio web.
15. Verificar el endpoint /health.
16. Consultar los logs.
17. Abrir la web desde Windows.
18. Verificar que el receptor MQTT permanece operativo.
19. Medir consumo de RAM y CPU.
20. Revertir exclusivamente el despliegue web si existe algún fallo.

Los comandos deben indicar las condiciones que obligan al administrador a detener el procedimiento.

No ejecutar directamente estos comandos en la Raspberry.

## 13. PROTECCIÓN DE INFRAESTRUCTURA

No modificar, detener ni reiniciar:

- samee-water.service.
- ttn-gateway.service.
- lorawan-queue.service.
- NetworkManager.service.
- ModemManager.service.
- ssh.service.
- systemd-timesyncd.service.

No modificar:

- RAK5146.
- /opt/ttn-gateway.
- /home/pi/lorawan_queue.
- TTN.
- Configuración física del medidor.
- Credenciales MQTT.

No reiniciar la Raspberry.

## 14. BITÁCORA MAESTRA

Actualizar:

docs/bitacora/bitacora_maestra.md

Incluir:

- Prompt completo.
- Auditoría de FASE 02D.
- Solución de permisos propuesta.
- Justificación técnica.
- Código relevante.
- Comandos ejecutados.
- Resultados reales.
- Evidencias visuales.
- Procedimiento de despliegue.
- Procedimiento de reversión.
- Riesgos pendientes.

Actualizar docs/fase02d_web.md cuando corresponda.

No crear bitácoras paralelas.

## 15. RESTRICCIONES GIT

Todo desarrollo se realiza exclusivamente en el PC:

D:\promate\raspberry\SAMEE-WATER

Rama:

feature/fase02-mqtt-ttn

No realizar commit ni push hasta recibir autorización directa posterior.

No integrar en main.

No utilizar force push.

No publicar secretos ni configuraciones privadas.

La Raspberry solamente descargará versiones autorizadas.

## 16. RESTRICCIONES DE ALCANCE

No implementar:

- SQLite definitiva.
- Reconstrucción definitiva de históricos.
- API REST definitiva.
- Motor económico.
- Facturación definitiva.
- Gestión definitiva de usuarios.
- Integración AWS.

No iniciar FASE 03.

No declarar aprobada definitivamente FASE 02C.

No inventar resultados.

## 17. FORMATO DE ENTREGA

Presentar:

1. Resumen ejecutivo.
2. Observaciones de FASE 02D resueltas.
3. Solución de permisos.
4. Verificación de aislamiento de credenciales.
5. Auditoría systemd.
6. Archivos modificados.
7. Resultados reales de las pruebas.
8. Evidencias visuales.
9. Procedimiento completo de despliegue.
10. Acceso web desde Windows.
11. Consumo esperado y limitaciones.
12. Procedimiento de reversión.
13. Actualización de bitácora.
14. Estado Git.
15. Riesgos pendientes.
16. Dictamen de aptitud para despliegue de laboratorio.

Detenerse antes de commit y push.

El objetivo de esta subfase es dejar preparada una versión que permita abrir la web de SAMEE-WATER desde la Raspberry sin interrumpir el receptor MQTT.

### Auditoría de permisos y arquitectura

El receptor crea capturas con os.open(..., 0600), usa UMask 0077 y rota con os.replace; ACL predeterminadas no garantizan lectura para otra identidad. Se preparó proyección desacoplada de campos mínimos desde un proceso oneshot pi con grupo samee-web, temporizador de 60 s y reemplazo atómico de archivo 0640 en directorio 0750 pi:samee-web. Web independiente samee-web lee solamente la proyección con caducidad 180 s y tiene InaccessiblePaths para /etc/samee-water y capturas. El proyector no contiene ni exporta raw MQTT, DevEUI, credenciales ni tarifas y usa InaccessiblePaths para credentials.env, mqtt.yml y tarifas.yml. Esto requiere validar acceso real en Raspberry y el efecto de los directorios padres; no se han cambiado servicios del receptor. El resultado de prueba Windows no valida permisos POSIX. El acceso por WSL a la lista de distribuciones devolvió acceso denegado; no se afirma prueba Linux.

### Resultados de FASE 02D.1

Se instalaron FastAPI 0.115.14, Uvicorn 0.34.3 y httpx 0.28.1 en `.venv310` y `.venv` mediante pip. `PYTHONPATH=src; .venv310/Scripts/python.exe -m unittest discover -s tests` ejecutó 51 pruebas en 9.606 s, OK, código 0; `.venv/Scripts/python.exe -m unittest discover -s tests` ejecutó 51 en 9.852 s, OK, código 0, respectivamente Python 3.10.6 y 3.12.1. Las pruebas nuevas usan registros sintéticos. Una tentativa intermedia deshabilitó logging globalmente para abreviar salida: 5 pruebas assertLogs fallaron en cada versión; se corrigió el comando y se repitió sin deshabilitar logs. Una tentativa previa con Select-Object mostró 51 OK en ambas versiones, pero PowerShell devolvió código 1 al tratar stderr nativo; la repetición directa anterior terminó con código 0.

Chrome headless con configuración sintética de un medidor: sin desbordamiento horizontal en 320, 360, 390, 768, 1024, 1366 y 1920 px; logo object-fit contain; foco inicial de teclado en enlace, dos etiquetas de fecha y pestañas de 44 px. Capturas posteriores al cambio de intervalo: docs/evidencias_02d1/. Se probaron pestañas; no se efectuó auditoría completa de contraste ni navegación accesible. WSL devolvió acceso denegado al enumerar distribuciones: no se hicieron pruebas Linux ni systemd-analyze.

La proyección es un diseño separado, no validado en Raspberry ni con permisos POSIX reales. Falta probar aislamiento real del usuario web, rotación concurrente y unidad systemd en Linux; el procedimiento propuesto y reversión están en docs/fase02d_web.md. Sin cambios ni reinicios del receptor, sin commit ni push; FASE 02C no se declara aprobada.

## FASE 02D.2 — publicación de candidata de laboratorio

### Prompt completo

# SAMEE-WATER — FASE 02D.2: Publicación de versión candidata y despliegue web de laboratorio

## ROL

Actúa como arquitecto senior de software IoT, especialista en Raspberry Pi, Debian 12, Python, FastAPI, systemd, seguridad POSIX, Git y aseguramiento de calidad.

## TAREA

Publicar la versión candidata correspondiente a las fases 02D y 02D.1 y entregar los comandos definitivos para que el administrador pueda instalar, verificar y visualizar SAMEE-WATER desde el navegador.

La publicación de esta candidata no constituye aprobación definitiva de su funcionamiento en Raspberry.

## 1. LECTURA OBLIGATORIA

Leer y respetar:

- AGENTS.md
- prompt.md
- codexrules.md
- docs/arquitectura.md
- docs/requisitos_dashboard.md
- docs/fase02d_web.md
- docs/instalacion_raspberry.md
- docs/bitacora/bitacora_maestra.md

Revisar todos los cambios pendientes de las fases 02D y 02D.1.

## 2. EVIDENCIAS EXISTENTES

Conservar los resultados obtenidos:

- Python 3.10.6: 51 pruebas aprobadas en 9,606 segundos.
- Python 3.12.1: 51 pruebas aprobadas en 9,852 segundos.
- Pruebas web realizadas con datos sintéticos.
- Chrome headless verificado en siete resoluciones.
- Logo original PYP conservado.
- Dashboard dinámico implementado.
- Dashboard individual implementado.
- Liquidación preliminar tipo EAAB implementada.
- Proyección mínima de datos implementada.
- Actualización cada 60 segundos.
- Caducidad de la proyección después de 180 segundos.

No presentar estas evidencias como pruebas ejecutadas en Raspberry.

Registrar que WSL no estuvo disponible para validar permisos POSIX y systemd.

## 3. AUDITORÍA FINAL ANTES DE PUBLICAR

Revisar especialmente:

- Separación entre receptor MQTT, proyector y servicio web.
- Identidades de ejecución.
- Permisos de lectura y escritura.
- Aislamiento de credenciales.
- Directorios de trabajo.
- Entorno virtual web.
- Dependencias.
- Unidades systemd nuevas.
- Límites de memoria y lectura.
- Manejo de capturas inexistentes o incompletas.
- Manejo de rotación concurrente.
- Caducidad de la proyección.
- Validación de identificadores de medidores.

Verificar que la proyección se publique de forma atómica, evitando que el servicio web lea archivos parcialmente escritos.

Verificar que el proceso web no pueda modificar la proyección ni su directorio.

Revisar que el proyector no incluya secretos, credenciales, configuraciones privadas completas ni campos innecesarios.

No introducir modificaciones adicionales de alcance salvo que sean necesarias para corregir un defecto crítico identificado.

## 4. AUTORIZACIÓN DE PUBLICACIÓN

Autorizo expresamente realizar commit y push de los archivos correspondientes a las fases 02D y 02D.1.

Repositorio:

https://github.com/pyptec/SAMEE-WATER.git

Rama autorizada:

feature/fase02-mqtt-ttn

Último hash publicado informado:

1ecbe936dcda7ae44744ca9bed8a82b56b9ad70a

Antes de publicar:

- Ejecutar git status.
- Revisar git diff.
- Revisar archivos sin seguimiento.
- Ejecutar git diff --check.
- Revisar los archivos candidatos.
- Verificar ausencia de secretos.
- Verificar exclusión de configuraciones privadas.
- Verificar exclusión de capturas reales.
- Verificar exclusión de entornos virtuales.
- Verificar exclusión de archivos temporales.
- Verificar las evidencias visuales sintéticas.
- Verificar el hash del logo original.
- Agregar exclusivamente archivos relacionados con las fases autorizadas.

No utilizar git add indiscriminadamente.

Ejecutar nuevamente las pruebas si se modifica código funcional durante la auditoría.

Realizar commit y push sin fuerza.

Verificar coincidencia del hash local y remoto.

No integrar en main.

## 5. PREPARACIÓN DE DESPLIEGUE EN RASPBERRY

Entregar los comandos reales y completos, organizados en bloques pequeños, listos para copiar y pegar.

No utilizar rutas, nombres de unidades ni nombres de módulos inventados. Obtenerlos del código implementado.

### Bloque A. Comprobación inicial

Verificar:

- Estado de samee-water.service.
- Estado de ttn-gateway.service.
- Estado de lorawan-queue.service.
- Estado de Git.
- Espacio disponible.
- RAM disponible.
- Temperatura.
- Disponibilidad del puerto 8000.

### Bloque B. Actualización Git

- Descargar la rama autorizada mediante pull fast-forward.
- Verificar el nuevo hash publicado.
- Verificar el estado limpio del repositorio.
- Verificar el SHA-256 del logo.

### Bloque C. Dependencias

- Crear o preparar el entorno virtual exclusivo para la web.
- Instalar las dependencias web necesarias.
- No modificar el entorno virtual del receptor MQTT activo.
- Comprobar FastAPI y Uvicorn en Python 3.11.2.
- Ejecutar la batería completa de pruebas.

### Bloque D. Usuarios y permisos

- Crear la identidad samee-web si corresponde.
- Configurar los directorios de proyección.
- Comprobar permisos y propietarios.
- Verificar acceso del proyector a las fuentes autorizadas.
- Verificar acceso del usuario web a la proyección.
- Verificar que el usuario web no pueda modificar la proyección.
- Verificar que el usuario web no pueda leer credentials.env.
- Verificar que el usuario web no pueda leer mqtt.yml.
- Verificar que el usuario web no pueda leer tarifas.yml cuando exista.
- Verificar que el usuario web no pueda leer las capturas privadas originales.

No mostrar el contenido de archivos sensibles durante las comprobaciones.

No otorgar al usuario web pertenencia a grupos privilegiados.

### Bloque E. Validación systemd

Identificar las unidades realmente implementadas para el proyector y el servidor web.

Ejecutar systemd-analyze verify.

Comprobar usuarios, grupos, rutas, permisos, restricciones y dependencias.

No instalar unidades que presenten errores.

### Bloque F. Activación

Preparar los comandos de instalación y activación exclusivamente de los servicios nuevos.

Comprobar:

- Generación inicial de la proyección.
- Estado del proyector.
- Estado del servicio web.
- Endpoint /health.
- API provisional.
- Carga del logo.
- Dashboard con el medidor realmente habilitado.

No utilizar datos sintéticos en la configuración real.

### Bloque G. Acceso desde Windows

Entregar dos modalidades:

1. Acceso seguro mediante túnel SSH.
2. Acceso directo mediante IP local, únicamente cuando las condiciones de aislamiento de la LAN lo permitan.

Utilizar como opción inicial preferente el túnel SSH.

Comando de referencia:

ssh -N -L 8000:127.0.0.1:8000 pi@IP-RASPBERRY

Dirección del navegador:

http://127.0.0.1:8000

Documentar cómo obtener la IP real de la Raspberry.

No exponer públicamente el servicio web.

### Bloque H. Verificación de recursos

Medir:

- Consumo de RAM del proyector.
- Consumo de RAM del servidor web.
- CPU.
- Temperatura.
- Latencia del endpoint /health.
- Estado de los servicios existentes.

Comparar las mediciones obtenidas con la situación previa cuando sea posible.

### Bloque I. Reversión

Entregar comandos para detener y deshabilitar exclusivamente los servicios web y de proyección nuevos.

No eliminar las capturas MQTT.

No modificar ni detener el receptor existente.

## 6. CRITERIOS DE ACEPTACIÓN EN RASPBERRY

El despliegue será aprobado para laboratorio únicamente cuando se compruebe:

- Dependencias instaladas.
- Pruebas ejecutadas correctamente.
- Unidades systemd válidas.
- Proyección generada correctamente.
- Permisos efectivos verificados.
- Credenciales aisladas.
- Servicio web activo.
- Endpoint /health operativo.
- Logo original visible.
- Dashboard con el medidor habilitado.
- Navegación individual correcta.
- Liquidación preliminar visible.
- Estados sin datos correctos.
- Receptor MQTT sin interrupciones.
- Servicios del gateway activos.
- Uso de recursos aceptable.

La visualización de consumos reales seguirá pendiente hasta recibir capturas válidas.

## 7. PROTECCIÓN DE INFRAESTRUCTURA

No modificar, detener ni reiniciar:

- samee-water.service.
- ttn-gateway.service.
- lorawan-queue.service.
- NetworkManager.service.
- ModemManager.service.
- ssh.service.
- systemd-timesyncd.service.

No modificar RAK5146, TTN, la configuración física del Axioma ni las credenciales existentes.

No reiniciar la Raspberry.

No ejecutar directamente el despliegue en Raspberry desde Codex. El administrador ejecutará los comandos entregados.

## 8. BITÁCORA MAESTRA

Actualizar:

docs/bitacora/bitacora_maestra.md

Incluir:

- Prompt completo.
- Auditoría final.
- Archivos publicados.
- Pruebas realmente ejecutadas.
- Evidencias.
- Hash de publicación.
- Procedimiento de despliegue.
- Procedimiento de reversión.
- Riesgos pendientes.

Publicar también la actualización documental de la evidencia de publicación.

No crear bitácoras paralelas.

## 9. RESTRICCIONES

- No iniciar FASE 03.
- No implementar SQLite definitiva.
- No implementar facturación definitiva.
- No implementar tarifas reales.
- No inventar consumos.
- No inventar resultados.
- No declarar aprobado el despliegue web sin evidencias de Raspberry.
- No declarar aprobada definitivamente FASE 02C.

## 10. FORMATO DE ENTREGA

1. Resumen ejecutivo.
2. Auditoría final.
3. Archivos publicados.
4. Pruebas realizadas.
5. Hash final local y remoto.
6. Estado Git.
7. Comandos de despliegue en Raspberry, bloques A hasta I.
8. Dirección de acceso web.
9. Procedimiento de reversión.
10. Actualización de bitácora.
11. Riesgos y pendientes.
12. Dictamen técnico.

El objetivo inmediato es permitir que el administrador abra SAMEE-WATER desde el navegador y visualice el dashboard corporativo sin afectar el receptor MQTT existente.

### Auditoría previa

Rama feature/fase02-mqtt-ttn; `git status --short --branch`, `git diff --check`, `git diff --stat` y `git ls-files --others --exclude-standard` revisados. Exclusiones confirmadas con `git check-ignore -v` para ambos entornos virtuales, configuración privada, capturas y .env. `Get-FileHash -Algorithm SHA256 dashboard/img/logo_pyp.png` confirmó 15038971C06A40E3A6A5714C3E07BEADE298C48D777E14C81A154DFE75A839C1. Búsqueda de patrones de credenciales conocidas en 20 archivos de texto revisados: cero coincidencias; no garantiza detectar todos los secretos. Las capturas visuales se generaron con medidores sintéticos.

El proyector usa tempfile en el mismo directorio, chmod 0640 y os.replace para sustituir atómicamente; filtra campos y medidores habilitados. La web usa samee-web, ruta de proyección y restricciones InaccessiblePaths; el proyector usa pi:samee-web y timer. Los permisos efectivos, concurrencia con rotación y unidades no se validaron en Linux ni Raspberry; WSL devolvió acceso denegado. El procedimiento y reversión están en docs/fase02d_web.md y deben detenerse ante discrepancias. La aprobación del despliegue y FASE 02C siguen pendientes. Se conservan los resultados de 51 pruebas por versión documentados anteriormente; no se alteró código funcional en esta auditoría.

### Publicación de la candidata

`git diff --cached --check` finalizó correctamente y se prepararon explícitamente 27 archivos de 02D/02D.1: dashboard, proyección, unidades, pruebas, documentación, pyproject y evidencias sintéticas. `git commit -m "feat: add laboratory dashboard candidate and projection"` creó `481fcff75748dc35aca5d178ee350e894a282ded`; `git push origin feature/fase02-mqtt-ttn` terminó con código 0. `git rev-parse HEAD` y `git ls-remote --heads origin refs/heads/feature/fase02-mqtt-ttn` devolvieron ese mismo hash. Esta anotación se publicará en un commit documental adicional. Procedimiento y reversión propuestos: docs/fase02d_web.md; no ejecutados en Raspberry.


## FASE 02E ? trabajo parcial, 2026-12-17

### Prompt ?ntegro

# PROMPT CODEX — FASE 02E
## SAMEE-WATER — Personalización de medidores, diagnóstico avanzado y consolidación web

### 1. ROL

Actúa como arquitecto de software senior, desarrollador Python Full Stack, especialista en sistemas IoT, LoRaWAN, FastAPI, Linux, systemd, ciberseguridad y diseño de interfaces para sistemas industriales de medición y gestión de agua.

El proyecto pertenece a PYP Tecnología Electrónica S.A.S.

### 2. INSTRUCCIONES INICIALES OBLIGATORIAS

Antes de realizar cualquier modificación:

- Leer completamente `AGENTS.md`.
- Leer `prompt.md`.
- Leer `codexrules.md`.
- Leer `docs/bitacora/bitacora_maestra.md`.
- Revisar la documentación de las fases 01, 01A, 02, 02A, 02B, 02C, 02D y 02D.1.
- Revisar `docs/fase02d_web.md`.
- Revisar la arquitectura actual, las pruebas automatizadas y los servicios systemd.
- Ejecutar `git status`, verificar rama activa y último commit.
- Identificar posibles cambios locales antes de intervenir.
- Incorporar íntegramente este prompt a la bitácora maestra.

Directorio de desarrollo:

`D:\promate\raspberry\SAMEE-WATER`

Repositorio:

`https://github.com/pyptec/SAMEE-WATER.git`

Todo desarrollo deberá realizarse exclusivamente en el PC.

No realizar cambios directamente en el código fuente de la Raspberry Pi.

No ejecutar commit ni push hasta recibir autorización explícita.

---

### 3. CONTEXTO REAL VALIDADO EN LABORATORIO

El sistema se encuentra instalado en una Raspberry Pi 4 de 2 GB con Debian 12 y Python 3.11.2.

Componentes operativos:

- Gateway RAK5146.
- Cola LoRaWAN existente.
- The Things Network.
- Receptor MQTT mediante TLS.
- Capturas JSONL.
- Proyector automático de información.
- FastAPI y Uvicorn.
- Dashboard general.
- Dashboard individual por medidor.
- Pestañas Consumo, Liquidación y Diagnóstico.

Servicios existentes:

- `ttn-gateway.service`
- `lorawan-queue.service`
- `samee-water.service`
- `samee-water-projection.service`
- `samee-water-projection.timer`
- `samee-water-web.service`

Se aprobaron 51 pruebas automatizadas en la Raspberry Pi.

El dashboard se encuentra operativo mediante acceso directo desde la LAN:

`http://10.195.6.105:8000/`

Interfaces de red:

- eth0: 10.195.6.105/20.
- wlan0: 192.168.5.169/24.

No se requiere túnel SSH ni proxy HTTP para visualizar el dashboard.

La solución utiliza actualmente una proyección mínima de información mediante:

`/var/lib/samee-water-web/meters.json`

La proyección se actualiza cada 60 segundos y tiene una vigencia máxima de 180 segundos.

El usuario `samee-web` tiene acceso de solo lectura a la proyección y no debe tener acceso a las credenciales MQTT, configuraciones privadas ni capturas originales.

---

### 4. EVIDENCIAS REALES DEL MEDIDOR AXIOMA

Medidor habilitado:

- ID interno: 1.
- Nombre actual: calle3sur-103-nuevo.
- Modelo: QALCOSONIC_W1.
- Perfil: LEGACY_TTN.
- Medidores configurados: 10.
- Medidores habilitados: 1.

Se recibieron dos paquetes reales:

| Variable | Paquete 1 | Paquete 2 |
|---|---|---|
| Recepción UTC | 2026-12-16 23:06:04.801130 | 2026-12-17 07:06:06.244478 |
| Frame counter | 2 | 3 |
| FPort | 100 | 100 |
| Payload | 47 bytes | 47 bytes |
| Lectura acumulada | 341 litros | 341 litros |
| Lectura histórica | 341 litros | 341 litros |
| Deltas históricos | 15 | 15 |
| RSSI | -10 dBm | -9 dBm |
| SNR | 12.8 dB | 13.2 dB |
| Estado hexadecimal | 0x10 | 0x10 |

Los 15 deltas históricos de ambos paquetes son iguales a cero.

La diferencia observada entre recepciones es de aproximadamente 8 horas y 1,44 segundos.

No asumir que el intervalo configurado del medidor es definitivamente de ocho horas hasta disponer de evidencia suficiente o confirmación de su configuración.

El último porcentaje de batería informado por TTN es 96.837944 %, asociado al frame counter 2.

El segundo paquete conserva la información anterior de batería. No interpretarlo como una nueva medición de batería.

La alarma interpretada por el perfil LEGACY_TTN es DRY_PIPE, con las advertencias:

- PROFILE_NOT_PHYSICALLY_VALIDATED.
- STATUS_MAPPING_CONFLICTS_WITH_AXIOMA_V2.

La interpretación física de la alarma sigue pendiente.

Diferencias temporales observadas:

| Variable | Paquete 1 | Paquete 2 |
|---|---:|---:|
| Medidor respecto a TTN | -571.737407195 s | -572.177827807 s |
| Gateway respecto a TTN | +61.809592805 s | +1073.421172193 s |

Conservar las referencias temporales originales.

No modificar el reloj del gateway, el firmware, la configuración TTN ni el decodificador únicamente para ocultar estas diferencias.

---

### 5. OBJETIVO GENERAL

Implementar la FASE 02E como una evolución controlada del prototipo web, orientada a:

1. Personalización comercial independiente de cada medidor.
2. Mejoramiento de la interfaz gráfica.
3. Incorporación de diagnóstico avanzado.
4. Presentación correcta de fechas en horario colombiano.
5. Consolidación de las correcciones de despliegue systemd.
6. Protección de la configuración administrativa.
7. Preparación de la interfaz para las siguientes fases.

Esta fase no autoriza implementar todavía SQLite, liquidación económica definitiva ni reconstrucción histórica completa.

---

### 6. TAREA A — PERSONALIZACIÓN INDEPENDIENTE DE MEDIDORES

Agregar una opción de Configuración o Editar medidor dentro de la vista individual.

Permitir administrar los siguientes campos comerciales:

- Nombre personalizado.
- Ubicación.
- Descripción.
- Referencia comercial opcional.

Ejemplos:

- Apartamento 101.
- Apartamento 201.
- Local comercial 1.
- Medidor totalizador.
- Consumo zonas comunes.

Mantener completamente independientes los identificadores técnicos:

- ID interno.
- Device ID TTN.
- DevEUI.
- Modelo.
- Perfil de decodificación.
- Identidad de almacenamiento.

Estos identificadores técnicos no podrán modificarse desde la interfaz de personalización comercial.

Cambiar el nombre comercial de un medidor no deberá afectar:

- Recepción MQTT.
- Asociación de paquetes.
- Identificación LoRaWAN.
- Capturas JSONL.
- Históricos presentes o futuros.
- Configuración de otros medidores.

El nombre personalizado deberá visualizarse en:

- Dashboard general.
- Dashboard individual.
- Pestaña Consumo.
- Pestaña Liquidación.
- Pestaña Diagnóstico.
- Encabezados de gráficas.
- Futuras exportaciones Excel, CSV y PDF.

Cuando no exista un nombre personalizado, utilizar el nombre previamente configurado, sin perder compatibilidad con las instalaciones actuales.

Implementar botones Guardar y Cancelar, validaciones y confirmación de cambios.

Los cambios deberán persistir después de reiniciar el servicio web o la Raspberry.

---

### 7. TAREA B — PERSISTENCIA Y SEGURIDAD ADMINISTRATIVA

Diseñar un almacenamiento independiente para los metadatos comerciales.

Como ubicación candidata utilizar:

`/var/lib/samee-water-admin/`

Evaluar la alternativa técnica más segura antes de implementar.

La información comercial no debe mezclarse con:

- Credenciales MQTT.
- Configuración TTN.
- Identidades técnicas.
- Tarifas privadas.
- Capturas originales.
- Futuras bases de datos de mediciones.

No conceder permisos de escritura sobre estos archivos al usuario público `samee-web`.

Mantener la arquitectura existente de proyección de solo lectura.

Implementar autenticación administrativa para modificar los metadatos comerciales.

Requisitos mínimos:

- Acceso de consulta separado del acceso de administración.
- Contraseñas almacenadas mediante un algoritmo de hash adecuado.
- No utilizar credenciales predeterminadas.
- No incluir contraseñas en Git.
- Protección CSRF cuando corresponda.
- Validación de longitud y contenido de los campos.
- Protección contra XSS e inyección.
- Escrituras atómicas.
- Protección contra modificaciones concurrentes.
- Registro de cambios administrativos sin almacenar secretos.
- Prevención de acceso a medidores inexistentes o deshabilitados.
- Privilegios mínimos para cualquier servicio administrativo adicional.

Debido a que el dashboard actualmente utiliza HTTP, no considerar seguro transmitir contraseñas administrativas por la LAN sin protección adicional.

Diseñar y documentar una solución administrativa con transporte protegido, preferiblemente HTTPS directo, sin exigir proxy HTTP ni túnel SSH.

Si no es posible garantizar la seguridad de la administración en esta fase, mantener la edición web deshabilitada por defecto y entregar una alternativa local segura y documentada para configurar los nombres.

No sacrificar el aislamiento existente con el único propósito de permitir la edición desde la web.

---

### 8. TAREA C — MEJORAMIENTO DEL DASHBOARD GENERAL

Conservar la identidad visual existente de SAMEE-WATER y PYP.

Utilizar el logo original ubicado en:

`dashboard/img/logo_pyp.png`

SHA256 validado:

`15038971c06a40e3a6a5714c3e07beade298c48d777e14c81a154dfe75a839c1`

No modificar, deformar, sustituir ni regenerar el logo.

Mejoras solicitadas:

- Aumentar el tamaño visible del logo aproximadamente entre 30 % y 50 %, conservando su proporción.
- Mejorar la legibilidad de los textos.
- Aprovechar mejor el ancho de pantalla.
- Reducir espacios vacíos innecesarios.
- Mantener una apariencia industrial, profesional y comercial.
- Conservar la combinación de colores actual.
- Cambiar el título principal por «Sistema de gestión y medición de agua».
- Mantener la identificación SAMEE-WATER.
- Mantener la identificación corporativa PYP.

#### Distribución dinámica

Adaptar la distribución al número real de medidores habilitados:

- Un medidor: tarjeta ampliada y centrada o adecuadamente distribuida.
- Dos medidores: dos tarjetas en escritorio.
- Tres medidores: tres tarjetas cuando el ancho lo permita.
- Cuatro a diez medidores: cuadrícula responsiva.
- Dispositivos móviles: una tarjeta por fila cuando corresponda.

No mostrar espacios reservados para medidores deshabilitados.

Los medidores habilitados sin datos deben permanecer visibles.

#### Información de cada tarjeta

Mostrar cuando exista evidencia válida:

- Nombre personalizado.
- Ubicación.
- Lectura acumulada en m³.
- Equivalencia en litros.
- Última recepción.
- Estado de comunicación.
- Nivel de batería informado.
- Estado de alarmas.
- RSSI.
- SNR.
- Consumo diario, mensual y anual cuando esté implementado y validado.
- Acceso al detalle individual.

No representar datos desconocidos mediante cero.

---

### 9. TAREA D — FECHAS Y HORAS

Toda fecha visible para el usuario deberá presentarse utilizando la zona horaria:

`America/Bogota`

Formato recomendado:

`DD/MM/AAAA HH:mm:ss`

Ejemplo:

Fecha original UTC:

`2026-12-17T07:06:06.244478+00:00`

Fecha visible:

`17/12/2026 02:06:06`

Mantener UTC en:

- Capturas originales.
- Almacenamiento interno.
- API técnica.
- Auditoría.
- Procesamiento.
- Futuras consultas históricas.

No depender de la zona horaria configurada en el navegador.

Aplicar formato consistente al dashboard general, dashboard individual, diagnósticos y filtros.

Mantener la semántica de períodos desde inclusive y hasta exclusivo: [inicio, fin).

---

### 10. TAREA E — DIAGNÓSTICO AVANZADO

Ampliar la pestaña Diagnóstico mediante información realmente disponible en las capturas MQTT.

#### Comunicación

Mostrar:

- Última recepción.
- Tiempo transcurrido desde la última recepción.
- Intervalo observado entre transmisiones.
- Intervalo configurado, si existe.
- Próxima recepción estimada.
- Cantidad de intervalos observados utilizados.
- Estado de comunicación.

Diferenciar expresamente:

- Intervalo configurado.
- Intervalo observado.
- Intervalo estimado.

Con los dos paquetes actuales existe solamente un intervalo observado.

No presentar esa única observación como una periodicidad definitivamente validada.

Implementar criterios configurables para los estados:

- Recepción registrada.
- Comunicación normal.
- Recepción atrasada.
- Sin comunicación.
- Esperando primera medición.
- Intervalo no confirmado.

Cuando no exista un intervalo confirmado, utilizar un criterio conservador documentado, evitando declarar falsamente una pérdida de comunicación.

#### Señal LoRaWAN

Mostrar:

- RSSI en dBm.
- SNR en dB.
- Frame counter.
- FPort.
- Longitud del payload.
- Fecha de recepción de los indicadores.
- Spreading Factor y frecuencia, si están disponibles y son necesarios.

No exponer información privada de la sesión LoRaWAN.

#### Batería

Extraer de forma controlada el campo:

`uplink_message.last_battery_percentage`

Validar:

- Valor numérico.
- Rango entre 0 y 100.
- Fecha original del reporte.
- Frame counter asociado.
- Ausencia del campo.
- Antigüedad del dato.
- Datos inválidos.

Para el caso real, mostrar 96,84 %, acompañado de la fecha original del reporte.

No actualizar artificialmente la fecha de batería cuando TTN repita el último dato conocido.

No estimar meses o años de autonomía restante sin un modelo validado.

#### Alarmas

Mostrar las alarmas en español:

| Código | Descripción |
|---|---|
| DRY_PIPE | Tubería seca |
| LEAK | Posible fuga |
| BURST | Posible rotura de tubería |
| BACKFLOW | Flujo inverso |
| FREEZE | Riesgo de congelamiento |
| LOW_BATTERY | Batería baja |
| PERMANENT_ERROR | Error permanente |

Mantener siempre el código técnico original.

Para perfiles no validados, presentar la alarma como interpretación provisional.

No afirmar que existe físicamente una fuga, tubería seca u otra condición únicamente por una interpretación de perfil no confirmada.

No modificar los mapeos del decodificador durante esta fase.

#### Calidad temporal

Mostrar separadamente:

- Hora de medición del Axioma.
- Hora de recepción TTN.
- Hora de recepción local.
- Hora informada por el gateway.
- Diferencias temporales.
- Advertencias de calidad temporal.

Mostrar las diferencias en segundos y en formato comprensible de minutos y segundos.

Mantener las advertencias originales.

No corregir ni reemplazar automáticamente los timestamps originales.

---

### 11. TAREA F — PROYECCIÓN SEGURA DE INFORMACIÓN

Ampliar la proyección mínima existente para incorporar únicamente los campos necesarios para la visualización y diagnóstico.

Conservar:

- Escritura atómica.
- Límite de tamaño.
- Vigencia de 180 segundos.
- Actualización cada 60 segundos.
- Permisos de solo lectura para el usuario web.
- Aislamiento de capturas originales.
- Lectura acotada de archivos JSONL.

Si es necesario interpretar el mensaje MQTT original almacenado en base64 para extraer batería u otros datos, realizarlo exclusivamente en el proyector autorizado, mediante lectura acotada y validación estricta.

No incluir en la proyección pública:

- Payload MQTT completo.
- Tokens.
- Credenciales.
- Session key ID.
- Uplink token.
- Información privada de la red.
- Archivos YAML completos.

Verificar que el procesamiento funcione con hasta diez medidores independientes.

No duplicar innecesariamente las capturas originales.

---

### 12. TAREA G — CONSOLIDACIÓN SYSTEMD

Durante la instalación real se identificó un problema de permisos del proyector.

La ejecución manual funcionaba, pero systemd devolvía:

`PermissionError: [Errno 13] Permission denied: '/etc/samee-water/medidores.yml'`

La solución aplicada y comprobada fue un drop-in:

`/etc/systemd/system/samee-water-projection.service.d/override.conf`

Contenido:

```ini
[Service]
SupplementaryGroups=pi
```

Después de aplicar esta configuración, el proyector ejecutó correctamente:

`status=0/SUCCESS`

Documentar la evidencia e incorporar la corrección al servicio versionado, verificando su compatibilidad y preservando el principio de privilegios mínimos.

También fue necesario instalar el paquete ACL y ejecutar:

```bash
sudo setfacl -m u:samee-web:--x /home/pi
```

Esto permitió acceder al ejecutable Uvicorn sin conceder permiso general de listado del directorio personal.

Documentar las implicaciones de seguridad de esta ACL y las comprobaciones necesarias.

No reemplazar esta solución mediante permisos globales 755 o 777 sobre `/home/pi`.

#### Acceso LAN directo

Se aplicó el siguiente drop-in:

`/etc/systemd/system/samee-water-web.service.d/lan.conf`

```ini
[Service]
ExecStart=
ExecStart=/home/pi/SAMEE-WATER/.venv-web/bin/uvicorn samee_water.web.app:app --host 10.195.6.105 --port 8000 --workers 1
```

Resultado validado:

- Servicio web activo.
- Puerto 8000 escuchando en 10.195.6.105.
- Endpoint `/health` operativo.
- API de medidores operativa.
- Acceso directo desde Chrome.
- Sin túnel SSH ni proxy HTTP.

No establecer 10.195.6.105 como IP universal para futuras instalaciones.

Mantener localhost como configuración segura predeterminada del servicio versionado y documentar cómo habilitar una IP LAN específica mediante drop-in.

Evaluar el comportamiento cuando la dirección IP todavía no está disponible durante el arranque.

No utilizar `0.0.0.0` indiscriminadamente.

No modificar las interfaces de red.

No abrir puertos hacia Internet.

---

### 13. TAREA H — PESTAÑA LIQUIDACIÓN

Conservar la estructura actual de liquidación individual.

Incorporar:

- Nombre personalizado.
- Ubicación.
- Referencia comercial.
- Lectura acumulada disponible.
- Identificación visual de PYP.
- Mejor distribución de los indicadores.

Mantener el concepto de liquidación interna de consumo de agua, inspirado en la presentación de un recibo de servicios públicos.

No utilizar el logo EAAB.

No presentar el documento como factura oficial EAAB.

No implementar todavía:

- Facturación definitiva.
- Cálculo de tarifas reales.
- Generación definitiva de PDF.
- Exportación histórica definitiva.
- Liquidaciones basadas en lecturas insuficientes.

Los botones correspondientes deberán permanecer deshabilitados mientras las funcionalidades no estén implementadas.

No inventar consumos ni valores económicos.

---

### 14. RESTRICCIONES OBLIGATORIAS

- No implementar la FASE 03.
- No implementar SQLite todavía.
- No modificar el decodificador validado sin autorización.
- No modificar el firmware RAK5146.
- No modificar el packet forwarder.
- No modificar `lorawan-queue.service`.
- No modificar la cola LoRaWAN.
- No modificar el transporte UDP 1700.
- No modificar la configuración TTN.
- No generar downlinks.
- No modificar credenciales MQTT.
- No interrumpir el receptor MQTT actualmente operativo.
- No modificar capturas JSONL existentes.
- No incorporar credenciales ni información privada al repositorio.
- No modificar las tarifas privadas.
- No utilizar CDN externos para los recursos gráficos.
- No instalar servicios pesados innecesarios.
- No generar datos ficticios en el entorno real.
- No eliminar pruebas existentes.
- No afirmar que una prueba fue ejecutada si no existe evidencia.
- No ejecutar commit ni push sin autorización.
- No desplegar automáticamente en la Raspberry.
- No declarar aprobada la FASE 02C mientras falten las pruebas reales de estabilidad y reconexión.

El desarrollo de la FASE 02E está autorizado en paralelo, sin levantar las restricciones de aprobación de las fases anteriores.

---

### 15. CRITERIOS DE ACEPTACIÓN

La fase deberá cumplir como mínimo:

**Personalización**

1. Cada medidor puede tener un nombre comercial independiente.
2. Cambiar el nombre del medidor 1 no afecta los otros nueve.
3. Los cambios persisten después de reiniciar.
4. Los identificadores técnicos permanecen protegidos.
5. La personalización se refleja en todas las vistas correspondientes.
6. Existe un mecanismo administrativo seguro o, si no es viable aún, una alternativa local protegida.

**Visualización**

7. El logo original conserva su hash.
8. El dashboard aprovecha adecuadamente el espacio disponible.
9. La distribución funciona con 1, 2, 3 y 10 medidores.
10. Los medidores deshabilitados no aparecen.
11. Los medidores sin datos permanecen visibles.
12. No existe desplazamiento horizontal innecesario.

**Datos y diagnóstico**

13. Las fechas se presentan en America/Bogota.
14. La lectura de 341 litros se representa como 0,341 m³.
15. La batería conserva la fecha original del reporte.
16. Las alarmas provisionales se identifican correctamente.
17. RSSI y SNR muestran sus unidades.
18. El intervalo observado no se presenta como confirmado.
19. Las diferencias temporales originales se conservan.
20. Los datos desconocidos no se convierten en cero.

**Seguridad y despliegue**

21. La proyección continúa siendo de solo lectura para el servidor público.
22. No se exponen secretos ni datos MQTT originales.
23. Las modificaciones administrativas requieren autorización.
24. Se documenta la corrección systemd del grupo suplementario.
25. Se documenta la ACL de acceso a Uvicorn.
26. Se documenta el acceso LAN directo.
27. Existe procedimiento de instalación y reversión.
28. Se preservan los servicios existentes.

**Pruebas**

29. Las 51 pruebas anteriores continúan aprobadas.
30. Se agregan pruebas automatizadas para las funcionalidades nuevas.
31. Se prueba Python 3.10.6.
32. Se prueba Python 3.12.1.
33. Se verifica la compatibilidad prevista con Python 3.11.2 de Raspberry.
34. Se preparan pruebas específicas para ejecutar posteriormente en Raspberry.
35. Se documentan todas las pruebas no ejecutadas y sus motivos.

---

### 16. PRUEBAS VISUALES

Ejecutar pruebas en los siguientes anchos de pantalla:

- 320 px.
- 360 px.
- 390 px.
- 768 px.
- 1024 px.
- 1366 px.
- 1920 px.

Verificar:

- Dashboard general.
- Dashboard individual.
- Consumo.
- Liquidación.
- Diagnóstico.
- Configuración comercial.
- Accesibilidad mediante teclado.
- Legibilidad.
- Ausencia de desbordamientos.
- Presentación con y sin datos.
- Presentación con múltiples medidores.
- Integridad del logo.

Si se generan capturas de pantalla de pruebas, utilizar datos sintéticos claramente identificados y no incorporar información privada al repositorio.

---

### 17. DOCUMENTACIÓN OBLIGATORIA

Crear o actualizar:

`docs/fase02e_personalizacion_diagnostico.md`

Actualizar:

`docs/fase02d_web.md`

Actualizar el procedimiento de instalación Raspberry correspondiente.

Actualizar:

`docs/bitacora/bitacora_maestra.md`

La bitácora debe contener:

- Prompt completo.
- Fecha de ejecución.
- Rama y commit inicial.
- Estado inicial del repositorio.
- Evidencias reales suministradas.
- Decisiones de arquitectura.
- Justificación de cada cambio.
- Archivos creados.
- Archivos modificados.
- Pruebas ejecutadas.
- Resultados reales.
- Errores encontrados.
- Correcciones realizadas.
- Limitaciones.
- Consideraciones de seguridad.
- Procedimiento de despliegue.
- Procedimiento de reversión.
- Pendientes de validación en Raspberry.
- Estado final de la fase.

Mantener una única bitácora maestra acumulativa. No sustituir ni eliminar el contenido de fases anteriores.

---

### 18. FORMATO DE ENTREGA

Entregar un informe técnico con las siguientes secciones:

1. Resumen ejecutivo.
2. Estado inicial del proyecto.
3. Arquitectura implementada.
4. Personalización de medidores.
5. Mejoras gráficas.
6. Diagnóstico avanzado.
7. Seguridad administrativa.
8. Consolidación systemd.
9. Archivos creados y modificados.
10. Comparación antes y después.
11. Resultados de pruebas por versión de Python.
12. Evidencias visuales.
13. Consumo estimado de recursos, diferenciándolo del consumo realmente medido.
14. Riesgos y limitaciones.
15. Procedimiento de actualización Raspberry.
16. Procedimiento de reversión.
17. Estado de la bitácora maestra.
18. Resultado de `git status`.
19. Resumen de `git diff --stat`.
20. Recomendación de aprobación o rechazo de la candidata.

Clasificar el resultado final como:

- CANDIDATA APROBADA PARA LABORATORIO.
- CANDIDATA APROBADA CON OBSERVACIONES.
- CANDIDATA NO APROBADA.

La clasificación corresponde únicamente a las evidencias realmente obtenidas en el entorno de desarrollo.

Finalizar el trabajo sin realizar commit, push ni despliegue.

Esperar autorización explícita de Jaime Pedraza para continuar con la publicación en Git y la actualización de la Raspberry.

**FIN DEL PROMPT — FASE 02E**

### Resultados observados

Estado inicial: rama feature/fase02-mqtt-ttn, ?rbol limpio, commit 170051f (git status --short --branch; git log -1 --oneline). Se revisaron AGENTS.md, prompt.md, codexrules.md, bit?cora y partes de la arquitectura web. Falta completar la revisi?n de documentaci?n y requisitos.

Cambios parciales: systemd/samee-water-projection.service a?ade SupplementaryGroups=pi seg?n evidencia comunicada por el usuario, sin verificar permisos efectivos en Linux; dashboard/js/app.js muestra la ?ltima recepci?n en America/Bogota y cambia el t?tulo; dashboard/css/style.css aumenta el logo; src/samee_water/web/data_provider.py deja de inferir retraso de comunicaci?n sin intervalo confirmado; tests/test_web_phase02d.py actualiza la expectativa. Los filtros a?n dependen de la zona del navegador.

Comandos ejecutados: Get-Content de solicitud e instrucciones, git status --short --branch, git log -1 --oneline, rg --files, Get-Content de proyecci?n, proveedor, JS, CSS y unidad systemd; Get-FileHash -Algorithm SHA256 dashboard/img/logo_pyp.png; git diff --check; PYTHONPATH=src con unittest discover -s tests en .venv310 y .venv. El hash del logo fue 15038971C06A40E3A6A5714C3E07BEADE298C48D777E14C81A154DFE75A839C1. git diff --check inicial: c?digo 0.

Primeras pruebas simult?neas: 3.10, 51 pruebas con una falla por expectativa anterior de estado; 3.12, 51 con esa misma falla y test_periodic_summary. Actualizada la expectativa y repetidas por separado: 3.10, 51 OK en 4,690 s; 3.12, 51 OK en 4,487 s. No se ejecut? prueba en 3.11 ni Raspberry, validaci?n visual ni systemd-analyze.

Pendiente: personalizaci?n segura y persistente, diagn?stico avanzado, bater?a, alarmas, calidad temporal, seguridad administrativa, filtros Bogot?, documentaci?n de despliegue y reversi?n, pruebas adicionales y visuales, revisi?n de aislamiento y validaci?n Linux. No se hizo commit, push ni despliegue. Estado: CANDIDATA NO APROBADA; trabajo incompleto.


## Continuación FASE 02E, 2026-12-17

### Prompt completo

# PROMPT CODEX — CONTINUACIÓN Y CIERRE DE FASE 02E

## 1. ROL

Actúa como arquitecto de software senior, desarrollador Python Full Stack y especialista en FastAPI, IoT, LoRaWAN, Linux, systemd y ciberseguridad.

## 2. INSTRUCCIÓN PRINCIPAL

Continuar la implementación de la FASE 02E de SAMEE-WATER.

La ejecución anterior quedó incompleta y la candidata no está aprobada para laboratorio.

Esta instrucción autoriza continuar el desarrollo de todas las funcionalidades pendientes de la FASE 02E, pero no autoriza commit, push ni despliegue.

No limitar la ejecución a elaborar otro diagnóstico, propuesta, informe o plan de trabajo. Implementar efectivamente las funcionalidades pendientes y ejecutar las pruebas correspondientes.

## 3. REVISIÓN INICIAL

Leer:

- `AGENTS.md`
- `prompt.md`
- `codexrules.md`
- `docs/bitacora/bitacora_maestra.md`
- `docs/fase02d_web.md`
- Prompt completo de la FASE 02E registrado en la bitácora maestra.

Trabajar exclusivamente en:

`D:\promate\raspberry\SAMEE-WATER`

Rama actual informada:

`feature/fase02-mqtt-ttn`

Ejecutar:

- `git status`
- `git diff --stat`
- `git diff --check`
- Revisión detallada de los cambios existentes.

La ejecución anterior reportó seis archivos modificados, 839 inserciones y 6 eliminaciones.

Preservar los cambios correctos existentes. No utilizar `git reset --hard`, `git clean` ni otros mecanismos que eliminen trabajo previo.

Registrar este prompt en la misma bitácora maestra acumulativa.

## 4. CAMBIOS EXISTENTES QUE DEBEN CONSERVARSE

La ejecución anterior implementó:

- Título institucional solicitado.
- Ampliación del logo original PYP.
- Última recepción en horario de Bogotá.
- Corrección del estado de comunicación cuando no existe un intervalo confirmado.
- Incorporación de `SupplementaryGroups=pi` en la unidad del proyector.

Resultados reportados:

- Python 3.10.6: 51 pruebas aprobadas.
- Python 3.12.1: 51 pruebas aprobadas.
- `git diff --check`: sin errores.
- Logo original: SHA-256 conservado.

Revisar estos resultados y preservar las funcionalidades correctas.

Investigar la falla temporal de la prueba MQTT informada anteriormente. No ocultar pruebas intermitentes mediante repeticiones indefinidas ni modificar expectativas sin justificación técnica.

## 5. PRIORIDAD 1 — PERSONALIZACIÓN DE MEDIDORES

Implementar completamente la funcionalidad principal solicitada por Jaime Pedraza.

Cada uno de los diez medidores debe disponer de metadatos comerciales independientes:

- Nombre personalizado.
- Ubicación.
- Descripción.
- Referencia comercial opcional.

Agregar una cuarta pestaña denominada **Configuración** en la vista individual del medidor, manteniendo las pestañas existentes:

1. Consumo.
2. Liquidación.
3. Diagnóstico.
4. Configuración.

La configuración deberá permitir visualizar y, mediante un mecanismo administrativo seguro, modificar los campos comerciales.

Ejemplo:

- Nombre técnico TTN: calle3sur-103-nuevo.
- Nombre comercial: Apartamento 101.
- Ubicación: Primer piso.
- Descripción: Medidor independiente de agua.
- Referencia comercial: AP-101.

El identificador técnico de TTN, DevEUI, ID interno y perfil de decodificación no deben cambiar al modificar el nombre comercial.

Mostrar el nombre personalizado en todas las vistas.

Cuando no exista personalización, conservar el nombre actual como valor predeterminado.

Implementar persistencia real y verificarla mediante una nueva instancia de la aplicación.

No utilizar exclusivamente localStorage del navegador como mecanismo de persistencia.

Utilizar almacenamiento independiente, protegido y externo al repositorio.

Evaluar la ubicación:

`/var/lib/samee-water-admin/`

Implementar validaciones, escrituras atómicas, control de concurrencia y registro de cambios.

La personalización debe funcionar independientemente para cada uno de los diez medidores.

## 6. PRIORIDAD 2 — ADMINISTRACIÓN SEGURA

Conservar el servidor público de consulta con permisos de solo lectura.

No conceder al usuario `samee-web` acceso de escritura sobre configuraciones privadas ni capturas.

La edición administrativa desde la LAN debe utilizar autenticación y transporte protegido.

No implementar autenticación administrativa mediante contraseñas transmitidas por HTTP sin protección.

No utilizar contraseñas predeterminadas.

No almacenar contraseñas en texto plano.

No incluir secretos en Git.

No exigir un proxy HTTP ni un túnel SSH como mecanismo habitual de acceso al dashboard.

Evaluar una administración HTTPS directa e independiente del servicio público.

Si la administración HTTPS completa no puede validarse todavía:

- Implementar la persistencia de metadatos comerciales.
- Implementar la visualización de los nombres personalizados.
- Implementar una herramienta administrativa local protegida.
- Mantener la edición web deshabilitada por defecto.
- Documentar claramente esta limitación.
- No declarar completamente aprobada la edición web administrativa.

No abandonar toda la personalización por dificultades relacionadas con HTTPS.

## 7. PRIORIDAD 3 — DIAGNÓSTICO AVANZADO

Implementar la extracción, validación, proyección y visualización de información real disponible en las capturas MQTT.

### Batería

Extraer:

`uplink_message.last_battery_percentage`

Validar porcentaje, fecha original, frame counter y antigüedad.

El valor real observado es 96.837944 %, correspondiente al frame counter 2.

Mostrar 96,84 %.

No actualizar la fecha de batería cuando TTN repita un reporte anterior.

### Alarmas

Mostrar códigos originales y descripción en español.

El caso observado contiene:

- Estado: 0x10.
- Alarma interpretada: DRY_PIPE.
- Perfil: LEGACY_TTN.

Mostrar la descripción «Tubería seca — interpretación provisional».

Preservar las advertencias del perfil no validado físicamente.

No modificar el decodificador existente.

### Comunicaciones

Mostrar:

- RSSI en dBm.
- SNR en dB.
- Última recepción.
- Tiempo desde la última recepción.
- Frame counter.
- FPort.
- Longitud del payload.
- Intervalo de transmisión observado.
- Intervalo configurado, si existe.
- Próxima recepción estimada, claramente identificada como estimación.

Los dos paquetes reales tienen una separación aproximada de ocho horas.

Existe solamente un intervalo observado.

No declarar ocho horas como configuración definitiva.

### Calidad temporal

Mostrar independientemente:

- Hora del medidor.
- Hora de TTN.
- Hora de recepción local.
- Hora informada por el gateway.
- Diferencias temporales.
- Advertencias de calidad temporal.

Preservar los timestamps originales.

No corregir automáticamente las diferencias temporales.

## 8. PRIORIDAD 4 — FECHAS Y FILTROS

Completar la implementación de `America/Bogota`.

No limitar la corrección a la última recepción.

Aplicar la zona horaria colombiana a:

- Dashboard general.
- Dashboard individual.
- Diagnóstico.
- Filtros Desde y Hasta.
- Hoy.
- Ayer.
- Últimos siete días.
- Este mes.
- Mes anterior.
- Este año.
- Período personalizado.
- Vista preliminar de liquidación.

Mantener UTC en almacenamiento, auditoría y procesamiento.

No depender de la zona horaria del navegador.

Mantener períodos [inicio, fin).

Agregar pruebas que ejecuten la aplicación con diferentes zonas horarias del navegador y verifiquen resultados equivalentes.

## 9. PRIORIDAD 5 — MEJORAS VISUALES

Preservar el diseño y colores existentes.

Completar:

- Tarjeta ampliada cuando exista un solo medidor.
- Distribución de dos, tres y hasta diez medidores.
- Aprovechamiento adecuado del ancho de pantalla.
- Visualización del nombre personalizado.
- Lectura acumulada en m³ y litros.
- Nivel de batería.
- Alarmas provisionales.
- Diagnóstico de comunicaciones.
- Mayor legibilidad.
- Configuración comercial.
- Nombre y ubicación personalizados en liquidación.

Mantener los datos desconocidos como «No disponible» o equivalente.

No mostrar consumos ficticios.

No mostrar tarjetas de medidores deshabilitados.

Conservar el logo original sin modificar sus bytes.

## 10. PRIORIDAD 6 — PROYECCIÓN SEGURA

Ampliar `meters.json` exclusivamente con los metadatos comerciales y técnicos necesarios.

Mantener:

- Escritura atómica.
- Límite de tamaño.
- Actualización cada 60 segundos.
- Vigencia de 180 segundos.
- Aislamiento entre proyector y servidor web.
- Lectura acotada de capturas.
- Permisos de solo lectura para el servidor público.

No exponer payload MQTT completo, tokens, credenciales, identificadores privados de sesión ni configuraciones YAML privadas.

Verificar la proyección con diez medidores.

## 11. PRIORIDAD 7 — DOCUMENTACIÓN Y DESPLIEGUE

Completar:

- `docs/fase02e_personalizacion_diagnostico.md`
- `docs/fase02d_web.md`
- Procedimiento de instalación Raspberry.
- Procedimiento de actualización.
- Procedimiento de reversión.
- Bitácora maestra acumulativa.

Documentar los ajustes reales validados:

### Proyector

```ini
[Service]
SupplementaryGroups=pi
```

### Acceso Uvicorn

```bash
sudo setfacl -m u:samee-web:--x /home/pi
```

### Acceso directo LAN

```ini
[Service]
ExecStart=
ExecStart=/home/pi/SAMEE-WATER/.venv-web/bin/uvicorn samee_water.web.app:app --host 10.195.6.105 --port 8000 --workers 1
```

Mantener localhost como configuración predeterminada del servicio versionado.

Documentar el acceso directo mediante drop-in específico de cada instalación.

No cambiar el direccionamiento IP de la Raspberry.

No modificar el acceso LAN actualmente operativo.

Preparar instrucciones de actualización que preserven las capturas reales, credenciales y configuraciones privadas existentes.

## 12. PRIORIDAD 8 — PRUEBAS OBLIGATORIAS

No limitarse a ejecutar las 51 pruebas anteriores.

Agregar nuevas pruebas específicas para:

- Personalización de diez medidores.
- Independencia entre metadatos comerciales.
- Persistencia.
- Escritura atómica.
- Concurrencia.
- Validación de entradas.
- Prevención de XSS.
- Protección de campos técnicos.
- Autorización administrativa.
- Datos de batería válidos e inválidos.
- Batería repetida con fecha anterior.
- Alarmas provisionales.
- Intervalo observado.
- Datos de señal.
- Diferencias temporales.
- Proyección ampliada.
- Proyección caducada.
- Fechas y filtros en Bogotá.
- Ausencia de información privada en la API.
- Distribución de tarjetas.
- Compatibilidad con capturas existentes.

Ejecutar las baterías completas de manera independiente en:

- Python 3.10.6.
- Python 3.12.1.

Comprobar Python 3.11 si existe un entorno disponible en el PC.

No instalar otra versión de Python globalmente ni modificar entornos ajenos al proyecto sin autorización.

Si Python 3.11 no está disponible, documentar la limitación y preparar la prueba posterior en Raspberry.

Ejecutar pruebas visuales en:

320, 360, 390, 768, 1024, 1366 y 1920 píxeles.

Verificar las cuatro pestañas, navegación por teclado, logo, nombres personalizados y ausencia de desbordamientos.

Registrar evidencia real de cada prueba.

## 13. RESTRICCIONES

- No implementar FASE 03.
- No incorporar SQLite todavía.
- No implementar liquidaciones económicas definitivas.
- No modificar tarifas privadas.
- No modificar TTN.
- No modificar firmware RAK5146.
- No modificar el proxy LoRaWAN existente.
- No modificar `lorawan-queue.service`.
- No detener el receptor MQTT.
- No intervenir remotamente en la Raspberry.
- No modificar capturas originales.
- No inventar resultados.
- No eliminar pruebas existentes.
- No realizar commit.
- No realizar push.
- No realizar despliegue.

## 14. PROCEDIMIENTO DE EJECUCIÓN

Dividir internamente el trabajo en bloques:

- 02E.1: Personalización y persistencia.
- 02E.2: Seguridad administrativa.
- 02E.3: Diagnóstico avanzado.
- 02E.4: Fechas y filtros.
- 02E.5: Mejoras visuales.
- 02E.6: Consolidación systemd y documentación.
- 02E.7: Pruebas y auditoría final.

Estos bloques pertenecen a la misma FASE 02E y no constituyen fases independientes para publicación.

Implementar, probar y documentar cada bloque antes de continuar con el siguiente.

No cerrar anticipadamente la fase después de implementar cambios menores.

Si existe un bloqueo técnico real, documentarlo y continuar con las demás tareas que no dependan de ese bloqueo.

## 15. CRITERIOS DE CIERRE

Entregar una matriz de trazabilidad con todos los criterios del prompt original de FASE 02E.

Para cada criterio indicar:

- Implementado.
- Probado.
- Evidencia.
- Archivo correspondiente.
- Resultado.
- Pendiente de validación física, cuando corresponda.

La aprobación como candidata deberá basarse en funcionalidades efectivamente implementadas y pruebas ejecutadas.

Una limitación de validación física en Raspberry puede quedar registrada como pendiente de laboratorio, pero no debe confundirse con funcionalidades todavía sin desarrollar.

## 16. FORMATO DE ENTREGA

Entregar:

1. Resumen ejecutivo.
2. Matriz de cumplimiento.
3. Personalización implementada.
4. Persistencia y seguridad administrativa.
5. Diagnóstico avanzado.
6. Evidencias visuales.
7. Archivos creados y modificados.
8. Pruebas nuevas incorporadas.
9. Resultados por versión de Python.
10. Análisis de la prueba MQTT intermitente.
11. Documentación generada.
12. Procedimiento de actualización Raspberry.
13. Procedimiento de reversión.
14. Riesgos y limitaciones.
15. Estado de la bitácora maestra.
16. Resultado de `git status`.
17. Resultado de `git diff --stat`.
18. Resultado de `git diff --check`.
19. Dictamen técnico final.

Clasificar el resultado como:

- CANDIDATA APROBADA PARA LABORATORIO.
- CANDIDATA APROBADA CON OBSERVACIONES.
- CANDIDATA NO APROBADA.

Finalizar sin commit, push ni despliegue.

**Ejecutar la implementación completa de los pendientes. No entregar únicamente otro plan de desarrollo.**

FIN DEL PROMPT.

### Ejecución y resultado

Estado inicial: rama feature/fase02-mqtt-ttn, seis archivos modificados previamente; git diff --stat: 839 inserciones y 6 eliminaciones. Git diff --check sin errores, con aviso de finales de línea. Se revisaron los cambios y docs/fase02d_web.md.

Se agregaron metadatos comerciales independientes con herramienta local protegida por permisos del sistema, validación, bloqueo por archivo y reemplazo atómico; se incorporaron a la proyección y cuarta pestaña de consulta. No hay edición web. Diagnóstico parcial con batería, intervalos observados, alarmas y campos de tiempo; primera fecha de batería es solo primera observación dentro de ventana. Filtros usan UTC-05. Se corrigió título dañado. Web bloquea acceso al directorio administrativo. Documentación en docs/fase02e_personalizacion_diagnostico.md, docs/fase02d_web.md y docs/instalacion_raspberry.md.

Prueba intermitente MQTT: plazo 25 ms y periodo 5 ms sujetos al planificador; puede transcurrir el plazo antes del primer resumen. Se controlaron reloj y espera en la prueba, sin modificar receptor. Ejecución inicial 54 pruebas en 3.10 falló por esta prueba; tras corrección, 54 OK en 3.10 y 3.12. Tras agregar prueba sintética de batería: 55 OK Python 3.10.6 en 5,830 s y 55 OK Python 3.12.1 en 7,153 s, ejecuciones separadas. node --check dashboard/js/app.js: código 0. py -0p solo mostró 3.12; 3.11 no se verificó. SHA256 logo 15038971C06A40E3A6A5714C3E07BEADE298C48D777E14C81A154DFE75A839C1.

Pendientes: pruebas visuales y de distintas zonas horarias; comprobación POSIX, concurrencia real, permisos efectivos y systemd en Raspberry; cobertura completa de diagnóstico, validación de campos proyectados, estimación próxima recepción, estados configurables, trazabilidad completa y procedimientos de actualización/reversión específicos. Auditoría puede fallar después de sustituir metadatos; no se garantiza registro transaccional. No se midió consumo. CANDIDATA NO APROBADA. Sin commit, push ni despliegue.


## FASE 02E.1 ? 2026-12-17

### Prompt completo

# PROMPT CODEX — FASE 02E.1
## Cierre de personalización persistente y auditoría administrativa

### ROL

Actúa como desarrollador senior Python, arquitecto de software y especialista en seguridad, persistencia de datos y pruebas automatizadas.

### TAREA

Completar exclusivamente el bloque 02E.1 de SAMEE-WATER: personalización comercial independiente de medidores, persistencia y auditoría administrativa.

No intentar cerrar toda la FASE 02E en esta ejecución.

### 1. REVISIÓN INICIAL

Leer completamente:

- AGENTS.md.
- prompt.md.
- codexrules.md.
- docs/bitacora/bitacora_maestra.md.
- docs/fase02e_personalizacion_diagnostico.md.

Trabajar exclusivamente en:

D:\promate\raspberry\SAMEE-WATER

Rama informada:

feature/fase02-mqtt-ttn

Ejecutar git status y revisar los cambios existentes.

Actualmente existen once archivos modificados y tres archivos nuevos sin seguimiento.

Preservar todos los cambios correctos de las ejecuciones anteriores.

No eliminar archivos ni revertir modificaciones existentes sin justificación.

Registrar íntegramente este prompt en la bitácora maestra acumulativa.

### 2. ESTADO ACTUAL INFORMADO

Existe una implementación inicial en:

- src/samee_water/web/admin.py.
- src/samee_water/web/projection.py.
- src/samee_water/web/data_provider.py.

La herramienta administrativa local permite gestionar los metadatos comerciales de hasta diez medidores.

Existe validación, bloqueo y reemplazo atómico.

La pestaña Configuración actualmente es de consulta.

Las baterías existentes reportan:

- Python 3.10.6: 55 pruebas aprobadas.
- Python 3.12.1: 55 pruebas aprobadas.

Existe una deficiencia identificada: la auditoría se escribe después del reemplazo de los metadatos, por lo que un fallo puede dejar una modificación persistente sin registrar.

### 3. OBJETIVO FUNCIONAL

Completar y verificar la personalización independiente de los diez medidores.

Campos comerciales:

- Nombre personalizado.
- Ubicación.
- Descripción.
- Referencia comercial opcional.

Ejemplo:

- ID interno: 1.
- Identificación técnica: calle3sur-103-nuevo.
- Nombre personalizado: Apartamento 101.
- Ubicación: Primer piso.
- Descripción: Medidor independiente.
- Referencia comercial: AP-101.

Los identificadores técnicos deben permanecer protegidos.

El nombre personalizado debe reflejarse en:

- Dashboard general.
- Dashboard individual.
- Consumo.
- Liquidación.
- Diagnóstico.
- Configuración.

Cuando no exista personalización, conservar el nombre previamente configurado.

### 4. CORREGIR LA AUDITORÍA

Revisar la arquitectura actual de persistencia.

Resolver el riesgo de que se produzca una modificación administrativa sin evidencia de auditoría.

Evaluar una solución transaccional basada en archivos, mediante registro previo de intención, identificador de transacción, confirmación y recuperación de operaciones incompletas, u otro mecanismo que garantice trazabilidad equivalente.

No utilizar SQLite todavía.

La solución debe garantizar:

- Identificación del medidor.
- Fecha UTC.
- Identificador de la operación.
- Identidad administrativa disponible.
- Valores anteriores.
- Valores nuevos.
- Resultado de la operación.
- Detección de operaciones incompletas.
- Recuperación o reconciliación después de fallos.
- Protección contra escrituras concurrentes.

No afirmar que dos archivos independientes se actualizan atómicamente si no existe un mecanismo que garantice su consistencia.

Agregar pruebas de fallos antes y después del reemplazo de metadatos y durante la escritura de auditoría.

### 5. HERRAMIENTA ADMINISTRATIVA LOCAL

Completar la herramienta administrativa existente.

Debe permitir:

- Consultar la configuración comercial de un medidor.
- Actualizar el nombre.
- Actualizar la ubicación.
- Actualizar la descripción.
- Actualizar la referencia comercial.
- Restaurar los valores comerciales predeterminados.
- Consultar el registro de cambios.
- Detectar errores de persistencia.
- Rechazar identificadores inexistentes o no autorizados.

Documentar los comandos reales implementados, con ejemplos para los diez medidores.

No inventar interfaces de línea de comandos que no hayan sido desarrolladas.

### 6. PROYECCIÓN WEB

Comprobar que los metadatos personalizados se incorporan a meters.json.

Preservar:

- Actualización cada 60 segundos.
- Vigencia de 180 segundos.
- Escritura atómica.
- Límite de tamaño.
- Permisos de solo lectura para samee-web.

El usuario web no debe tener acceso de escritura sobre los metadatos.

No modificar la recepción MQTT.

No modificar las capturas originales.

### 7. PESTAÑA CONFIGURACIÓN

Verificar que la cuarta pestaña muestra:

- Nombre comercial.
- Ubicación.
- Descripción.
- Referencia comercial.
- ID interno protegido.
- Identificación técnica protegida.

Mantener temporalmente la edición web deshabilitada.

La edición administrativa segura mediante navegador se implementará en el bloque 02E.2.

No intentar implementar HTTPS ni autenticación web en esta ejecución.

### 8. PRUEBAS OBLIGATORIAS

Agregar pruebas independientes para:

1. Personalización de diez medidores.
2. Independencia entre medidores.
3. Persistencia después de reiniciar la aplicación.
4. Conservación de identificadores técnicos.
5. Recuperación de valores predeterminados.
6. Rechazo de datos inválidos.
7. Rechazo de identificadores inexistentes.
8. Protección frente a contenido HTML y XSS.
9. Escritura atómica.
10. Escrituras concurrentes.
11. Fallo antes de confirmar la modificación.
12. Fallo después de modificar metadatos.
13. Fallo durante la auditoría.
14. Recuperación de transacciones incompletas.
15. Reflejo del nombre personalizado en la proyección.
16. Reflejo del nombre personalizado en las vistas.
17. Compatibilidad con configuraciones anteriores.
18. Ausencia de secretos en la proyección pública.

Ejecutar todas las pruebas nuevas y anteriores en:

- Python 3.10.6.
- Python 3.12.1.

Ejecutar ambas baterías por separado.

Registrar el número real de pruebas aprobadas, fallidas y omitidas.

Si alguna prueba no puede ejecutarse en Windows, documentar el motivo y preparar una prueba concreta para Linux.

### 9. RESTRICCIONES

- No implementar FASE 03.
- No utilizar SQLite.
- No modificar el decodificador.
- No modificar el receptor MQTT.
- No modificar TTN.
- No modificar las capturas originales.
- No modificar el firmware.
- No modificar los servicios LoRaWAN.
- No intervenir en la Raspberry.
- No implementar todavía la edición administrativa HTTPS.
- No realizar commit.
- No realizar push.
- No desplegar.

No trabajar en batería, alarmas, intervalos, filtros ni diagnóstico avanzado durante esta ejecución, salvo correcciones estrictamente necesarias para preservar compatibilidad.

### 10. CRITERIOS DE ACEPTACIÓN

El bloque 02E.1 solamente podrá aprobarse cuando:

- Exista personalización persistente e independiente.
- Los diez medidores puedan configurarse individualmente.
- El nombre personalizado aparezca en todas las vistas correspondientes.
- Los identificadores técnicos permanezcan protegidos.
- Exista trazabilidad de cambios administrativos.
- Los fallos de escritura puedan detectarse y recuperarse.
- Las pruebas nuevas y existentes estén aprobadas.
- La documentación contenga comandos reales de administración.
- Se documenten las validaciones Linux pendientes.

### 11. FORMATO DE ENTREGA

Entregar exclusivamente un informe del bloque 02E.1:

1. Estado inicial.
2. Arquitectura de persistencia.
3. Corrección de auditoría.
4. Mecanismo de recuperación.
5. Comandos administrativos implementados.
6. Archivos creados y modificados.
7. Pruebas nuevas.
8. Resultados Python 3.10.6.
9. Resultados Python 3.12.1.
10. Validaciones Linux pendientes.
11. Resultado git status.
12. Resultado git diff --stat.
13. Resultado git diff --check.
14. Actualización de la bitácora maestra.
15. Dictamen del bloque.

Clasificar exclusivamente el bloque como:

- 02E.1 APROBADO EN DESARROLLO.
- 02E.1 APROBADO CON OBSERVACIONES.
- 02E.1 NO APROBADO.

No clasificar toda la FASE 02E como aprobada.

No cerrar la ejecución con otro plan de trabajo: implementar, probar y documentar.

Finalizar sin commit, push ni despliegue.

FIN DEL PROMPT.

### Ejecución

Estado inicial: rama feature/fase02-mqtt-ttn; 11 archivos modificados y 3 sin seguimiento. Revisados AGENTS.md, prompt.md, codexrules.md, bitácora, documentación 02E y cambios existentes. Comandos: git status --short --branch, git diff --stat, git diff --check, Get-Content de fuentes y documentos.

Cambios de esta ejecución: src/samee_water/web/admin.py almacena metadatos y auditoría en un documento atómico, migra lectura antigua, incluye ID de transacción, UID, SUDO_UID, valores anteriores/nuevos, resultado; comandos --show, --audit, --reset y --recover. Una operación interrumpida antes del reemplazo deja intacto el estado confirmado; --recover elimina temporales no confirmados, previo retiro manual de bloqueo obsoleto tras verificar que no haya escritor. Fsync de directorio POSIX no validado en Linux. La auditoría anterior audit.jsonl se conserva separada. El límite del documento es 4 MiB; no hay rotación automática.

src/samee_water/web/projection.py incluye nombre configurado previo y dashboard/js/app.js lo presenta junto al ID protegido. El nombre configurado no demuestra que sea el device ID TTN; este dato no se proyecta. docs/fase02e_personalizacion_diagnostico.md actualizada. tests/test_phase02e.py añade fallos antes y después de reemplazo, error de serialización de auditoría, restauración, recuperación, concurrencia de hilos y escape de HTML; no sustituye pruebas POSIX ni visuales.

Pruebas ejecutadas separadamente: PYTHONPATH=src .venv310/Scripts/python.exe -m unittest discover -s tests: 61 pruebas, OK, 4,884 s, 0 fallidas, 0 omitidas; .venv/Scripts/python.exe equivalente: 61 pruebas, OK, 5,696 s, 0 fallidas, 0 omitidas. git diff --check código 0 con avisos LF/CRLF. Pendientes pruebas de cortes de energía, permisos POSIX, concurrencia entre procesos en Linux, verificación visual de todas las vistas e identificación técnica TTN. No se ejecutaron comandos en Raspberry ni hubo commit o push. Dictamen 02E.1 NO APROBADO por verificaciones y requisitos pendientes.


## Cierre 02E.1 ? 2026-12-17

### Prompt completo

# PROMPT CODEX — CIERRE FINAL 02E.1

## ROL

Actúa como desarrollador senior Python, especialista en FastAPI, pruebas automatizadas, persistencia y auditoría de software industrial IoT.

## TAREA

Completar exclusivamente los pendientes del bloque 02E.1 de SAMEE-WATER.

No rediseñar las funcionalidades que ya están implementadas y probadas.

## 1. REVISIÓN INICIAL

Leer:

- AGENTS.md.
- prompt.md.
- codexrules.md.
- docs/bitacora/bitacora_maestra.md.
- docs/fase02e_personalizacion_diagnostico.md.

Trabajar exclusivamente en:

D:\promate\raspberry\SAMEE-WATER

Rama informada:

feature/fase02-mqtt-ttn

Preservar los once archivos modificados y los tres archivos nuevos de las ejecuciones anteriores.

Ejecutar git status y revisar las modificaciones existentes.

Incorporar este prompt a la bitácora maestra acumulativa.

## 2. CONSERVAR LO IMPLEMENTADO

No modificar innecesariamente:

- Persistencia de metadatos comerciales.
- Auditoría integrada en un único documento.
- Reemplazo atómico.
- Compatibilidad con formatos anteriores.
- Herramienta administrativa local.
- Mecanismos --show, --audit, --reset y --recover.
- Las 61 pruebas existentes.

Conservar la auditoría histórica audit.jsonl. No eliminarla ni migrarla automáticamente.

## 3. PENDIENTE A — IDENTIFICACIÓN TÉCNICA TTN

Resolver la identificación técnica del dispositivo dentro de la pestaña Configuración.

Diferenciar claramente:

- ID interno.
- Nombre comercial personalizado.
- Nombre original de configuración.
- Device ID de TTN.

El nombre original de configuración no debe presentarse como Device ID TTN si no existe evidencia que confirme esa relación.

Obtener el Device ID real desde los registros MQTT normalizados, cuando esté disponible y corresponda al medidor identificado.

Verificar la asociación mediante la identidad técnica existente.

No utilizar el nombre comercial para asociar paquetes.

No modificar el decodificador ni el receptor MQTT.

Para medidores que todavía no hayan recibido información, mostrar:

«Device ID TTN: No disponible».

Para el medidor real con ID interno 1, las capturas disponibles identifican el dispositivo TTN como calle3sur-103-nuevo.

Utilizar únicamente datos comprobados.

Mantener la identificación técnica como información de solo lectura.

## 4. PENDIENTE B — PERSONALIZACIÓN EN TODAS LAS VISTAS

Verificar mediante pruebas automatizadas y visuales que el nombre personalizado aparece correctamente en:

1. Dashboard general.
2. Encabezado del medidor individual.
3. Pestaña Consumo.
4. Pestaña Liquidación.
5. Pestaña Diagnóstico.
6. Pestaña Configuración.

Utilizar como ejemplo sintético:

- ID interno: 1.
- Nombre comercial: Apartamento 101.
- Ubicación: Primer piso.
- Descripción: Medidor independiente.
- Referencia comercial: AP-101.

Verificar que:

- El nombre personalizado sustituye al nombre original en la presentación comercial.
- La identidad técnica permanece disponible en Configuración.
- La personalización no altera otros medidores.
- Restaurar los valores predeterminados recupera el nombre original.
- La información persiste al crear una nueva instancia de la aplicación.

Mantener la edición web deshabilitada durante este bloque.

## 5. PENDIENTE C — CONCURRENCIA Y AUDITORÍA

Agregar pruebas de concurrencia entre procesos independientes, no solamente entre hilos.

Comprobar:

- Dos procesos actualizando diferentes medidores.
- Dos procesos actualizando el mismo medidor.
- Ausencia de pérdida silenciosa de actualizaciones.
- Integridad del documento.
- Correspondencia entre metadatos y auditoría.
- Detección de bloqueo residual.

Revisar el crecimiento del documento de auditoría.

Documentar límites, comportamiento ante almacenamiento insuficiente y riesgos de crecimiento.

No eliminar automáticamente registros de auditoría.

No implementar todavía SQLite.

Si las pruebas POSIX y de durabilidad no pueden ejecutarse en Windows, preparar comandos y procedimientos concretos para su validación posterior en Raspberry.

No declarar ejecutadas pruebas que solamente se hayan documentado.

## 6. PRUEBAS

Ejecutar las baterías completas por separado:

- Python 3.10.6.
- Python 3.12.1.

Agregar pruebas específicas de identificación TTN y personalización en todas las vistas.

Realizar una comprobación visual mediante navegador local o Chrome headless.

Verificar como mínimo los anchos:

- 390 px.
- 1366 px.
- 1920 px.

Estas comprobaciones se limitan a la personalización del bloque 02E.1. Las pruebas visuales completas de toda la fase se realizarán posteriormente.

Registrar evidencias reales y resultados.

## 7. RESTRICCIONES

- No implementar 02E.2 todavía.
- No implementar autenticación web ni HTTPS.
- No implementar FASE 03.
- No utilizar SQLite.
- No modificar el receptor MQTT.
- No modificar el decodificador.
- No modificar TTN.
- No modificar capturas originales.
- No intervenir en la Raspberry.
- No modificar servicios LoRaWAN.
- No realizar commit.
- No realizar push.
- No desplegar.

## 8. CRITERIOS DE APROBACIÓN

El bloque 02E.1 podrá clasificarse como APROBADO EN DESARROLLO CON VALIDACIONES DE LABORATORIO PENDIENTES cuando:

- La personalización sea persistente e independiente.
- El Device ID TTN esté correctamente identificado o se indique que no está disponible.
- El nombre personalizado aparezca en todas las vistas.
- Los identificadores técnicos permanezcan protegidos.
- La auditoría conserve consistencia con los metadatos.
- Las pruebas de concurrencia entre procesos estén aprobadas en el entorno disponible.
- Las baterías completas de Python estén aprobadas.
- Existan procedimientos concretos para verificar permisos POSIX y durabilidad en Raspberry.

No considerar la ausencia de Raspberry en el entorno de desarrollo como una funcionalidad sin implementar.

Diferenciar claramente entre implementación incompleta y validación física pendiente.

## 9. FORMATO DE ENTREGA

Entregar:

1. Correcciones realizadas.
2. Identificación técnica TTN.
3. Evidencias de personalización en las seis vistas.
4. Resultados de concurrencia entre procesos.
5. Pruebas nuevas.
6. Resultados Python 3.10.6 y 3.12.1.
7. Validaciones pendientes en Linux.
8. Archivos modificados.
9. Actualización de documentación y bitácora maestra.
10. Git status.
11. Git diff --stat.
12. Git diff --check.
13. Dictamen final del bloque 02E.1.

Ejecutar los cambios y pruebas, no entregar otro plan de trabajo.

Finalizar sin commit, push ni despliegue.

FIN DEL PROMPT.

### Trabajo y pruebas

Estado inicial: feature/fase02-mqtt-ttn, 11 archivos modificados y 3 sin seguimiento; revisados documentos requeridos, git status, git diff --stat y git diff --check. Se corrigió la ausencia del botón Configuración. El Device ID TTN se obtiene de capturas normalizadas de lectura mediante DevEUI y ID interno coincidentes; no se supone que el nombre configurado sea Device ID. Sin evidencia, No disponible.

Se agregaron pruebas de asociación TTN correcta e incorrecta, persistencia en nuevas instancias y dos procesos independientes para mismo y distinto medidor. El bloqueo rechaza una operación concurrente cuando corresponde; las exitosas tienen auditoría y sin pérdida silenciosa. Auditoría límite 4 MiB, sin eliminación automática. Documentados comandos de permisos y pruebas Linux, y condiciones de disco lleno y falla después de reemplazo; no ejecutados en Raspberry.

Chrome headless con tests/visual_02e1_server.py y datos sintéticos: anchos interiores 390, 1366 y 1920 mediante iframe; resumen y detalle con nombre visible; consumo, liquidación, diagnóstico y configuración con nombre visible en encabezado, sin desbordamiento horizontal de página detectado al ejecutar sonda. Evidencias docs/evidencias_02e1/exacto-*.png. El primer intento con window-size tuvo anchos interiores 482, 1348 y 1902; se repitió con iframe exacto. El servidor sintético se detuvo.

PYTHONPATH=src .venv310/Scripts/python.exe -m unittest discover -s tests: 64 OK en 5,633 s, 0 fallidas, 0 omitidas. Repetición independiente .venv/Scripts/python.exe: 64 OK en 7,026 s, 0 fallidas, 0 omitidas. node --check dashboard/js/app.js: código 0. No se hicieron pruebas POSIX reales ni cortes de energía. No commit, push ni despliegue. Dictamen: 02E.1 APROBADO EN DESARROLLO CON VALIDACIONES DE LABORATORIO PENDIENTES.


## FASE 02E.2 ? 2026-12-17, implementación parcial

### Prompt completo

# PROMPT CODEX — FASE 02E.2
## Administración web segura y edición comercial de medidores SAMEE-WATER

### 1. ROL

Actúa como arquitecto de software senior, desarrollador Python Full Stack y especialista en FastAPI, HTTPS, autenticación, ciberseguridad, Linux, systemd y sistemas industriales IoT.

### 2. TAREA

Implementar exclusivamente el bloque 02E.2 de SAMEE-WATER.

El objetivo principal es permitir que un administrador autorizado pueda editar directamente desde el navegador el nombre personalizado, ubicación, descripción y referencia comercial de cada medidor.

No entregar únicamente un diseño o una propuesta. Implementar las funcionalidades y ejecutar las pruebas correspondientes.

### 3. REVISIÓN INICIAL OBLIGATORIA

Leer completamente:

- AGENTS.md.
- prompt.md.
- codexrules.md.
- docs/bitacora/bitacora_maestra.md.
- docs/fase02e_personalizacion_diagnostico.md.
- Documentación y resultados del bloque 02E.1.

Directorio de desarrollo:

D:\promate\raspberry\SAMEE-WATER

Rama actual informada:

feature/fase02-mqtt-ttn

Ejecutar git status, git diff --stat y git diff --check.

La última ejecución informó once archivos modificados y cinco rutas nuevas sin seguimiento.

Preservar los cambios existentes.

No utilizar comandos destructivos de Git.

Incorporar íntegramente este prompt en la bitácora maestra acumulativa.

### 4. ESTADO VALIDADO DEL BLOQUE 02E.1

El bloque 02E.1 está aprobado en desarrollo, con validaciones de laboratorio pendientes.

Funcionalidades existentes:

- Personalización independiente de diez medidores.
- Persistencia de metadatos comerciales.
- Auditoría integrada en el mismo documento.
- Reemplazo atómico.
- Bloqueo de modificaciones concurrentes.
- Compatibilidad con el formato anterior.
- Herramienta administrativa local.
- Consulta mediante --show.
- Auditoría mediante --audit.
- Restauración mediante --reset.
- Recuperación mediante --recover.
- Identificación independiente del Device ID TTN.
- Pestaña Configuración de solo consulta.
- Personalización visible en las seis vistas verificadas.

La auditoría tiene un límite de 4 MiB y no elimina registros automáticamente.

Resultados reportados:

- Python 3.10.6: 64 pruebas aprobadas.
- Python 3.12.1: 64 pruebas aprobadas.
- Chrome headless: personalización verificada en 390, 1366 y 1920 px.
- Pruebas de concurrencia entre procesos aprobadas en el entorno de desarrollo.

Pendientes de laboratorio:

- Permisos POSIX.
- Concurrencia efectiva en Linux.
- Durabilidad en Linux.
- Validación en Raspberry Pi.

No rediseñar innecesariamente la persistencia ni duplicar la lógica administrativa existente.

### 5. ARQUITECTURA ADMINISTRATIVA

Implementar una separación efectiva entre:

A. Servicio público de consulta:

- Puerto actual 8000.
- Usuario samee-web.
- Acceso de solo lectura.
- Sin capacidad de modificar metadatos comerciales.
- Sin acceso a credenciales MQTT.
- Sin acceso a capturas originales.

B. Servicio administrativo protegido:

- Aplicación administrativa independiente.
- Usuario de sistema dedicado con privilegios mínimos.
- HTTPS directo.
- Puerto configurable, inicialmente 8443.
- Autenticación administrativa.
- Escritura autorizada exclusivamente sobre los metadatos comerciales y su auditoría.

Evaluar la creación de:

samee-water-admin.service

El servicio administrativo debe reutilizar la lógica de persistencia implementada en 02E.1.

No ejecutar la herramienta administrativa mediante comandos shell construidos a partir de entradas del navegador.

No utilizar sudo desde la aplicación web.

No conceder privilegios root al servidor administrativo.

No incorporar un proxy HTTP adicional ni exigir túneles SSH para el uso habitual de la administración.

Mantener localhost como configuración segura predeterminada.

Documentar el procedimiento para habilitar una dirección LAN específica mediante configuración local.

### 6. INTERFAZ DE CONFIGURACIÓN

En el dashboard individual conservar:

- Consumo.
- Liquidación.
- Diagnóstico.
- Configuración.

Dentro de Configuración agregar un botón:

Editar configuración

El botón deberá dirigir al acceso administrativo HTTPS configurado.

No transmitir credenciales, tokens ni secretos mediante parámetros URL.

Después de autenticarse, permitir editar:

- Nombre personalizado.
- Ubicación.
- Descripción.
- Referencia comercial.

Agregar:

- Guardar cambios.
- Cancelar.
- Restaurar valores predeterminados.
- Confirmación de restauración.
- Mensajes de validación.
- Confirmación de guardado.
- Advertencia de cambios sin guardar.

Ejemplo:

Nombre: Apartamento 101.

Ubicación: Primer piso.

Descripción: Medidor independiente de agua.

Referencia comercial: AP-101.

Proteger como información de solo lectura:

- ID interno.
- Device ID TTN.
- Nombre original de configuración.
- Modelo.
- Identidad técnica del medidor.

No permitir que un cambio comercial altere la asociación de paquetes MQTT.

### 7. ADMINISTRACIÓN CENTRALIZADA

En el servicio administrativo implementar una vista general que permita seleccionar cualquiera de los medidores habilitados.

Mostrar:

- ID interno.
- Nombre comercial.
- Ubicación.
- Referencia.
- Acción de editar.

No mostrar medidores deshabilitados como disponibles para modificación.

No permitir modificar un medidor inexistente o deshabilitado mediante manipulación de URLs o solicitudes directas a la API.

La herramienta local existente deberá conservar su funcionamiento.

### 8. AUTENTICACIÓN ADMINISTRATIVA

Implementar inicialmente un rol administrador.

Requisitos:

- Usuario configurable.
- Contraseña creada mediante procedimiento local seguro.
- Sin usuarios o contraseñas predeterminados.
- Hash de contraseña robusto con salt individual.
- Preferir Argon2id o una alternativa técnicamente justificada.
- No almacenar contraseñas en texto plano.
- No incluir credenciales en Git.
- No mostrar contraseñas en logs.
- Comparaciones y manejo de errores seguros.
- Protección contra intentos repetidos de autenticación.
- Cierre de sesión.
- Expiración configurable de sesiones.
- Invalidación de sesiones cuando corresponda.
- Identificación de la cuenta autenticada en la auditoría.

Documentar un procedimiento seguro de creación, cambio y recuperación de la contraseña administrativa.

No utilizar argumentos de línea de comandos que expongan contraseñas en el historial del shell o listado de procesos.

No implementar todavía administración multiusuario compleja ni recuperación por correo electrónico.

### 9. SEGURIDAD DE SESIONES Y SOLICITUDES

Implementar:

- Cookies Secure.
- Cookies HttpOnly.
- SameSite apropiado.
- Protección CSRF.
- Validación de Origin y Host cuando corresponda.
- Control de autorización en cada operación de escritura.
- Validación de entradas.
- Escape de contenido HTML.
- Protección contra XSS.
- Límites de longitud de solicitudes.
- Límites de tamaño de campos.
- Prevención de manipulación de identificadores.
- Prevención de acceso a rutas privadas.
- Prevención de redirecciones abiertas.

No utilizar localStorage para almacenar contraseñas ni tokens administrativos.

No confiar únicamente en ocultar botones para proteger las operaciones.

Las solicitudes no autenticadas deberán ser rechazadas por el servidor.

El servidor público del puerto 8000 no debe incorporar endpoints administrativos de escritura.

### 10. HTTPS DIRECTO

Configurar el servicio administrativo para operar mediante TLS directamente en Uvicorn o mediante una alternativa equivalente que no requiera un proxy HTTP adicional.

Utilizar certificados y claves externas al repositorio.

No incluir certificados privados ni claves privadas en Git.

Documentar:

- Generación de certificados para laboratorio.
- Inclusión de Subject Alternative Name correspondiente a la IP o nombre autorizado.
- Configuración de certificados en Uvicorn.
- Permisos de acceso a la clave privada.
- Instalación de confianza del certificado en los equipos administrativos.
- Renovación.
- Sustitución.
- Revocación o retiro cuando corresponda.

No recomendar ignorar permanentemente advertencias de seguridad del navegador.

No habilitar la administración mediante HTTP sin cifrado.

Si faltan los certificados, el servicio administrativo deberá fallar de forma segura o permanecer deshabilitado.

Mantener operativo el dashboard público independientemente del estado del servicio administrativo.

### 11. PERSISTENCIA Y AUDITORÍA

Reutilizar la lógica existente del bloque 02E.1.

Cada modificación administrativa deberá guardar:

- Identificador de operación.
- Fecha UTC.
- ID del medidor.
- Identidad administrativa autenticada.
- Valores anteriores.
- Valores nuevos.
- Resultado.

No registrar contraseñas ni tokens.

Preservar el reemplazo atómico del documento único.

Conservar el límite de auditoría existente de 4 MiB.

Cuando el límite impida una nueva modificación, devolver un error controlado sin perder registros ni modificar los metadatos parcialmente.

Revisar conflictos cuando dos sesiones administrativas editan simultáneamente un mismo medidor.

Implementar un mecanismo de versión o control equivalente para detectar formularios desactualizados y evitar sobrescribir silenciosamente cambios realizados por otro administrador.

Preservar la compatibilidad con la herramienta administrativa local.

### 12. ACTUALIZACIÓN DEL DASHBOARD

Después de guardar los cambios, mostrar una confirmación indicando que la configuración ha sido almacenada correctamente.

La información debe reflejarse en el dashboard público mediante el siguiente ciclo de proyección.

Mantener:

- Actualización del proyector cada 60 segundos.
- Vigencia máxima de 180 segundos.
- Escritura atómica de meters.json.
- Permisos de solo lectura para samee-web.

No modificar directamente meters.json desde la aplicación administrativa.

No conceder al administrador web acceso innecesario a las capturas MQTT originales.

Mostrar claramente si una modificación está guardada pero todavía pendiente de reflejarse en la proyección.

### 13. SERVICIO SYSTEMD Y PERMISOS

Preparar la unidad versionada del servicio administrativo.

Evaluar:

- User.
- Group.
- UMask.
- NoNewPrivileges.
- PrivateTmp.
- ProtectSystem.
- ProtectHome.
- ReadWritePaths.
- InaccessiblePaths.
- Restart.
- RestartSec.

Conceder únicamente acceso a:

- Código necesario.
- Entorno Python.
- Certificados administrativos autorizados.
- Archivo privado de autenticación.
- Metadatos comerciales y auditoría.

Mantener inaccesibles:

- Credenciales MQTT.
- Configuración MQTT.
- Tarifas privadas.
- Capturas JSONL.
- Configuraciones y servicios LoRaWAN.

Si se necesita una referencia de los medidores habilitados, utilizar una fuente mínima de consulta o un mecanismo autorizado que no requiera exponer los archivos privados completos.

Documentar cómo coordinar los permisos entre la herramienta local, el proyector y el servicio administrativo sin romper la escritura atómica ni el bloqueo entre procesos.

Preparar procedimiento de instalación, actualización y reversión.

No instalar ni activar el servicio en la Raspberry todavía.

### 14. PRUEBAS OBLIGATORIAS

Conservar y ejecutar las 64 pruebas anteriores.

Agregar pruebas para:

1. Inicio de sesión válido.
2. Contraseña incorrecta.
3. Usuario inexistente.
4. Protección contra intentos repetidos.
5. Expiración de sesión.
6. Cierre de sesión.
7. Escritura sin autenticación rechazada.
8. Solicitud CSRF rechazada.
9. Edición de un medidor habilitado.
10. Rechazo de medidor inexistente.
11. Rechazo de medidor deshabilitado.
12. Protección de identificadores técnicos.
13. Validación de longitudes.
14. Protección XSS.
15. Protección frente a manipulación de solicitudes.
16. Persistencia de los cuatro campos comerciales.
17. Restauración de valores predeterminados.
18. Registro correcto del administrador.
19. Conflicto de edición entre dos sesiones.
20. Compatibilidad con herramienta local.
21. Límite de auditoría.
22. Fallos de escritura y recuperación.
23. Ausencia de secretos en las respuestas.
24. Ausencia de endpoints de escritura en el servidor público.
25. Actualización mediante la proyección.
26. Comportamiento seguro sin certificado.
27. Validación de conexión HTTPS.
28. Cookies administrativas protegidas.

Ejecutar las baterías completas por separado en:

- Python 3.10.6.
- Python 3.12.1.

Preparar pruebas específicas para Python 3.11 y Linux cuando estos entornos no estén disponibles.

No afirmar que las pruebas de permisos POSIX o systemd se ejecutaron en Windows.

### 15. PRUEBAS VISUALES

Utilizar Chrome headless o navegador local.

Verificar como mínimo:

- 390 px.
- 1366 px.
- 1920 px.

Probar:

- Pantalla de autenticación.
- Selección de medidores.
- Formulario de edición.
- Guardado.
- Cancelación.
- Restauración.
- Mensajes de error.
- Cierre de sesión.
- Navegación mediante teclado.
- Actualización posterior de la presentación comercial.

Utilizar datos exclusivamente sintéticos para las pruebas visuales.

No incluir credenciales, certificados privados ni información real de clientes en capturas de prueba.

### 16. RESTRICCIONES

- No implementar 02E.3 todavía.
- No implementar FASE 03.
- No incorporar SQLite.
- No modificar el decodificador.
- No modificar el receptor MQTT.
- No modificar TTN.
- No modificar capturas originales.
- No modificar el firmware RAK5146.
- No modificar servicios LoRaWAN.
- No modificar las tarifas.
- No intervenir en la Raspberry.
- No cambiar la configuración LAN operativa.
- No realizar commit.
- No realizar push.
- No realizar despliegue.

Limitar el desarrollo a la administración web segura.

Preservar el trabajo parcial existente de los demás bloques.

### 17. CRITERIOS DE ACEPTACIÓN

El bloque 02E.2 deberá permitir:

- Acceder a la administración desde un navegador mediante HTTPS.
- Autenticarse de forma segura.
- Seleccionar un medidor habilitado.
- Editar los cuatro campos comerciales.
- Guardar los cambios de forma persistente.
- Registrar la operación en auditoría.
- Visualizar posteriormente los cambios en el dashboard público.
- Restaurar los valores predeterminados.
- Cerrar la sesión.

Además:

- Los identificadores técnicos permanecen protegidos.
- El dashboard público conserva su condición de solo lectura.
- Los servicios IoT permanecen independientes.
- Las pruebas anteriores y nuevas están aprobadas.
- Existe evidencia visual.
- Existe documentación de instalación y reversión.

Diferenciar entre funcionalidades implementadas, pruebas ejecutadas y validaciones de laboratorio pendientes.

### 18. FORMATO DE ENTREGA

Entregar un informe que contenga:

1. Resumen ejecutivo.
2. Arquitectura administrativa implementada.
3. Interfaz de edición.
4. Autenticación.
5. HTTPS y certificados.
6. Seguridad de sesiones.
7. Persistencia y auditoría.
8. Control de concurrencia.
9. Permisos y systemd.
10. Archivos creados y modificados.
11. Pruebas incorporadas.
12. Resultados Python 3.10.6.
13. Resultados Python 3.12.1.
14. Evidencias visuales.
15. Procedimiento de creación de administrador.
16. Procedimiento de instalación y reversión.
17. Validaciones pendientes en Raspberry.
18. Riesgos y limitaciones.
19. Actualización de documentación.
20. Actualización de la bitácora maestra.
21. Git status.
22. Git diff --stat.
23. Git diff --check.
24. Dictamen técnico.

Clasificar exclusivamente el bloque como:

- 02E.2 APROBADO EN DESARROLLO.
- 02E.2 APROBADO EN DESARROLLO CON VALIDACIONES DE LABORATORIO PENDIENTES.
- 02E.2 NO APROBADO.

No declarar aprobada toda la FASE 02E.

Finalizar sin commit, push ni despliegue.

Implementar, probar y documentar.

FIN DEL PROMPT.

### Estado y resultados

Estado inicial: feature/fase02-mqtt-ttn; 11 archivos modificados y cinco rutas sin seguimiento. Se consultaron AGENTS.md, prompt.md, codexrules.md, bitácora, documentación 02E y estado Git. Se preservó el trabajo anterior.

Archivos nuevos: src/samee_water/web/admin_app.py, admin_credentials.py, dashboard/admin/index.html, app.js y style.css, systemd/samee-water-admin.service, tests/test_phase02e2.py y docs/fase02e2_administracion.md. Archivos modificados en esta ejecución: src/samee_water/web/admin.py, src/samee_water/web/app.py, dashboard/js/app.js y bitácora. Lógica: aplicación separada, scrypt y configuración local interactiva, cookie de sesión, expiración, origen, CSRF, limitador local, validación, versión por medidor bajo bloqueo, actor en auditoría y proyección solo lectura; enlace configurable HTTPS desde el dashboard.

Comandos de pruebas: PYTHONPATH=src .venv310/Scripts/python.exe -m unittest discover -s tests y .venv/Scripts/python.exe equivalente por separado; 68 pruebas OK en 8,776 s con 3.10.6, 68 OK en 8,934 s con 3.12.1; cero fallidas y omitidas. Pruebas ASGI simulan esquema HTTPS, no prueban transporte TLS ni certificados reales. node --check dashboard/admin/app.js y dashboard/js/app.js: código 0. git diff --check inicial sin error con avisos LF/CRLF.

Pendiente crítico: la fuente de habilitados es proyección de hasta 180 s y no garantiza rechazo inmediato después de deshabilitar. La coordinación de propietarios/grupos entre root, samee-admin y proyector requiere diseño y validación POSIX: el reemplazo cambia propietario. Faltan HTTPS real y gestión completa de certificados, pruebas visuales, auditoría de seguridad integral, casos obligatorios adicionales, systemd y Linux/Raspberry. Limitador y sesiones son de un proceso y se reinician; no son defensa distribuida. Servicio no aprobado, no instalar. No se hizo commit, push ni despliegue. Dictamen 02E.2 NO APROBADO.


## Cierre 02E.2 ? 2026-12-17, parcial

### Prompt completo

# PROMPT CODEX — CIERRE 02E.2
## Administración web segura y arquitectura de conectividad local SAMEE-WATER

### 1. ROL

Actúa como arquitecto de software senior, desarrollador Python Full Stack y especialista en FastAPI, Linux, Raspberry Pi, systemd, seguridad de redes, LoRaWAN, MQTT TLS, módems celulares y sistemas industriales IoT.

El proyecto pertenece a PYP Tecnología Electrónica S.A.S.

### 2. TAREA PRINCIPAL

Completar los pendientes del bloque 02E.2 de SAMEE-WATER, incorporando las condiciones definitivas de conectividad local y remota establecidas por Jaime Pedraza.

Implementar, probar y documentar las funcionalidades pendientes.

No limitar la ejecución a generar otro diseño o plan de trabajo.

### 3. REVISIÓN INICIAL OBLIGATORIA

Leer completamente:

- AGENTS.md.
- prompt.md.
- codexrules.md.
- docs/bitacora/bitacora_maestra.md.
- docs/fase02e_personalizacion_diagnostico.md.
- docs/fase02e2_administracion.md.

Trabajar exclusivamente en:

D:\promate\raspberry\SAMEE-WATER

Repositorio:

https://github.com/pyptec/SAMEE-WATER.git

Rama informada:

feature/fase02-mqtt-ttn

Ejecutar:

- git status.
- git diff --stat.
- git diff --check.

Preservar los cambios existentes.

La ejecución anterior reportó doce archivos modificados y once rutas nuevas sin seguimiento.

Registrar este prompt íntegramente en la bitácora maestra acumulativa.

### 4. ESTADO ACTUAL

El bloque 02E.1 está aprobado en desarrollo, con validaciones Linux y Raspberry pendientes.

El bloque 02E.2 contiene una implementación administrativa candidata, todavía no aprobada.

Funcionalidades existentes:

- Personalización de diez medidores.
- Persistencia atómica.
- Auditoría integrada.
- Herramienta administrativa local.
- Aplicación administrativa web independiente.
- Hash de contraseñas mediante scrypt.
- Sesiones administrativas protegidas.
- Protección CSRF.
- Validación de origen.
- Control de formularios desactualizados.
- Servicio systemd administrativo propuesto.

Resultados anteriores:

- Python 3.10.6: 68 pruebas aprobadas.
- Python 3.12.1: 68 pruebas aprobadas.

Las pruebas ASGI con esquema HTTPS no constituyen evidencia de una conexión TLS real.

### 5. ARQUITECTURA DEFINITIVA DE CONECTIVIDAD

SAMEE-WATER es un equipo IoT industrial de operación autónoma.

La Raspberry Pi deberá disponer de tres canales de conectividad diferenciados:

#### A. Access Point Wi-Fi local

Interfaz prevista:

wlan0

Dirección IP objetivo:

192.168.5.169

Finalidad exclusiva:

- Consulta del dashboard.
- Consulta de consumos.
- Consulta de diagnósticos.
- Consulta de reportes.
- Liquidaciones y descargas futuras.
- Administración comercial local autorizada.

El usuario deberá poder conectar un computador, tablet o celular directamente al Access Point del equipo, sin requerir Internet.

El dashboard deberá funcionar sin servicios externos, CDN, recursos gráficos remotos o dependencias de Internet en el navegador.

Dirección objetivo del dashboard:

http://192.168.5.169:8000/

Dirección objetivo de administración protegida:

https://192.168.5.169:8443/

La dirección del Access Point deberá ser configurable por instalación, utilizando 192.168.5.169 como referencia del producto.

No configurar todavía hostapd, DHCP, NetworkManager ni otros componentes del Access Point en la Raspberry.

Esta configuración física se realizará posteriormente bajo autorización explícita.

#### B. Conectividad celular 4G

La conexión a Internet definitiva utilizará un módem SIM7600G en formato dongle USB, pendiente de instalación física.

El canal celular será utilizado para:

- Comunicación MQTT TLS con TTN.
- Comunicación saliente del gateway LoRaWAN hacia TTN.
- Soporte técnico remoto autorizado de PYP.
- Sincronización horaria.
- Actualizaciones autorizadas.
- Futuras integraciones remotas, únicamente cuando sean aprobadas.

La conectividad celular será independiente del Access Point local.

No utilizar la conexión 4G para publicar directamente el dashboard público ni la administración web.

No configurar redireccionamiento de puertos hacia Internet.

No asumir que el módem utilizará obligatoriamente wwan0 o usb0.

La identificación efectiva de interfaces, modo USB, controladores, APN, rutas y DNS se realizará cuando el hardware esté conectado.

Evaluar posteriormente ModemManager y NetworkManager, según el modo operativo real del dongle.

No instalar ni configurar todavía el módem.

#### C. Ethernet

La interfaz eth0 podrá utilizarse para:

- Desarrollo.
- Laboratorio.
- Instalación.
- Mantenimiento autorizado.
- Diagnóstico temporal.

La dirección actual del laboratorio es:

10.195.6.105/20

Esta dirección no corresponde al acceso definitivo del producto.

No incorporar esta IP como valor fijo universal en el código.

No deshabilitar ni modificar la interfaz Ethernet actualmente operativa.

### 6. SOPORTE REMOTO MEDIANTE CONEXIÓN INVERSA

PYP accederá al equipo mediante el mecanismo de conexión inversa autorizado, utilizando el canal celular.

La conexión inversa estará destinada al mantenimiento y diagnóstico técnico.

No utilizar la conexión inversa para publicar automáticamente el dashboard ni la interfaz administrativa en Internet.

El acceso remoto deberá estar autenticado y restringido al personal autorizado.

No incorporar credenciales, claves SSH ni direcciones privadas de servidores de soporte al repositorio.

No implementar ni modificar todavía el mecanismo de conexión inversa.

Documentarlo como requisito de una fase posterior de conectividad celular.

### 7. AISLAMIENTO ENTRE REDES

La arquitectura deberá considerar:

- Separación entre Access Point y conexión celular.
- Ausencia de redireccionamiento de los puertos 8000 y 8443 hacia Internet.
- Restricción del acceso web a la interfaz o red local autorizada.
- Ausencia de reenvío de tráfico entre el Access Point y el módem, salvo autorización posterior.
- Ausencia de NAT o Internet compartido para los clientes del Access Point por defecto.
- Protección de servicios administrativos.
- Independencia de MQTT respecto al estado del Access Point.
- Conservación de la consulta local si se pierde Internet.

No considerar suficiente la ausencia de una IP pública para garantizar el aislamiento.

Preparar recomendaciones de firewall y control de interfaces, sin aplicar cambios reales a la Raspberry.

No habilitar indiscriminadamente 0.0.0.0 en los servidores web.

### 8. FUNCIONAMIENTO SIN INTERNET

El dashboard y sus recursos gráficos deberán funcionar completamente de manera local.

Cuando se pierda la conexión celular:

- El dashboard deberá continuar accesible desde el Access Point.
- Los datos previamente almacenados deberán continuar disponibles.
- La configuración comercial deberá continuar disponible.
- Los reportes existentes deberán poder consultarse.
- Debe indicarse la fecha de última recepción.
- No presentar datos antiguos como mediciones recientes.
- No convertir ausencia de información en consumo cero.

La pérdida de Internet puede impedir la recepción de nuevos mensajes desde TTN.

No afirmar que el sistema recibirá nuevas mediciones MQTT sin conectividad con TTN.

Preservar el comportamiento existente de la cola LoRaWAN, sin modificarla en esta fase.

La implementación de históricos completos y liquidaciones definitivas permanece fuera del alcance de 02E.2.

### 9. AUTORIZACIÓN VIGENTE DE MEDIDORES

Corregir el problema identificado en la utilización de meters.json como fuente de autorización administrativa.

La proyección puede tener hasta 180 segundos de antigüedad.

Implementar una fuente de autorización vigente, independiente de la proyección pública.

Requisitos:

- Verificar existencia del medidor.
- Verificar que continúa habilitado antes de confirmar una modificación.
- Rechazar medidores deshabilitados.
- Rechazar identificadores inexistentes.
- Rechazar modificaciones si no existe una fuente de autorización confiable.
- Evitar condiciones de carrera entre autorización y escritura.
- Utilizar una fuente mínima de información autorizada.
- No exponer credenciales MQTT, tarifas ni capturas originales.

Documentar el mecanismo de sincronización y bloqueo utilizado.

Agregar una prueba en la que un medidor sea deshabilitado después de cargar el formulario, pero antes de guardar.

La modificación debe rechazarse, aunque el medidor todavía figure en una proyección anterior.

### 10. ADMINISTRACIÓN WEB LOCAL

Conservar la aplicación administrativa independiente.

Permitir al administrador editar:

- Nombre personalizado.
- Ubicación.
- Descripción.
- Referencia comercial.

Mantener protegidos:

- ID interno.
- Device ID TTN.
- DevEUI.
- Modelo.
- Perfil de decodificación.

Conservar:

- Guardado persistente.
- Restauración de valores predeterminados.
- Auditoría.
- Bloqueo de escritura.
- Detección de formularios desactualizados.
- Herramienta administrativa local.

El dashboard público continuará siendo de consulta.

La administración deberá funcionar desde el Access Point sin necesidad de Internet, proxy HTTP ni túnel SSH.

### 11. AUTENTICACIÓN Y HTTPS

Aunque la interfaz administrativa será exclusivamente local, conservar la protección de autenticación y transporte.

Una red Wi-Fi local no garantiza por sí sola la confidencialidad de las contraseñas administrativas.

Mantener:

- Hash de contraseñas scrypt.
- Creación interactiva de credenciales.
- Cookies Secure.
- Cookies HttpOnly.
- SameSite.
- Protección CSRF.
- Validación de Origin y Host.
- Expiración de sesiones.
- Cierre de sesión.
- Protección contra intentos repetidos.
- Auditoría de la cuenta autenticada.

Revisar el aislamiento de cookies entre los puertos 8000 y 8443.

No confiar exclusivamente en el número de puerto para separar las cookies.

La administración HTTPS debe funcionar localmente, sin depender de autoridades certificadoras externas durante la operación.

Evaluar certificados generados por una autoridad local de PYP o certificados individuales de instalación correctamente confiados por los dispositivos administrativos.

Incluir SAN correspondiente a la IP local configurada o al nombre autorizado.

No utilizar contraseñas administrativas por HTTP sin cifrado.

No incorporar claves privadas al repositorio.

### 12. PRUEBAS TLS REALES

Implementar y ejecutar una prueba real de Uvicorn mediante HTTPS utilizando certificados temporales de laboratorio.

Verificar:

1. Inicio del servidor TLS.
2. Validación del certificado.
3. Validación del SAN.
4. Rechazo de certificados no confiables.
5. Rechazo por nombre o IP incorrectos.
6. Inicio de sesión mediante HTTPS.
7. Edición de metadatos.
8. Persistencia.
9. Auditoría.
10. Cierre de sesión.
11. Comportamiento seguro sin certificado.
12. Rechazo de administración mediante HTTP.

No desactivar la verificación TLS para aprobar las pruebas.

No utilizar únicamente solicitudes ASGI con esquema HTTPS como evidencia.

### 13. CONFIGURACIÓN SYSTEMD

Conservar los servicios existentes:

- ttn-gateway.service.
- lorawan-queue.service.
- samee-water.service.
- samee-water-projection.service.
- samee-water-projection.timer.
- samee-water-web.service.

Completar la unidad propuesta:

samee-water-admin.service

Mantener localhost como configuración segura predeterminada de las unidades versionadas.

Documentar perfiles de configuración local mediante drop-ins:

#### Perfil de laboratorio

Dashboard de consulta:

10.195.6.105:8000

#### Perfil definitivo SAMEE-WATER

Dashboard de consulta:

192.168.5.169:8000

Administración:

192.168.5.169:8443

No utilizar las direcciones de laboratorio como parámetros universales.

Evaluar el comportamiento de los servidores cuando la dirección del Access Point todavía no esté disponible durante el arranque.

Preparar mecanismos de arranque y recuperación apropiados, sin modificar todavía los servicios de red.

El dashboard deberá arrancar independientemente de la disponibilidad de la conexión celular.

No introducir una dependencia que impida iniciar el servidor web cuando el módem 4G esté desconectado.

### 14. MATRIZ DE PERMISOS

Completar la coordinación de permisos entre:

- pi.
- samee-web.
- Usuario administrativo dedicado.
- Proyector.
- Herramienta administrativa local.

Verificar:

- Código y entorno virtual.
- Metadatos comerciales.
- Auditoría.
- Directorios temporales.
- Archivos de bloqueo.
- Credenciales administrativas.
- Certificados.
- Proyección pública.
- Configuración técnica.

El usuario samee-web deberá continuar con acceso de solo lectura.

El administrador web deberá tener escritura exclusivamente sobre los recursos comerciales autorizados.

No conceder acceso innecesario a:

- Credenciales MQTT.
- Capturas originales.
- Tarifas privadas.
- Configuración LoRaWAN.

No utilizar chmod 777.

No agregar el administrador al grupo pi indiscriminadamente.

Preparar pruebas reproducibles POSIX para Raspberry y ejecutar las disponibles en el entorno de desarrollo.

### 15. PRUEBAS DE SEGURIDAD

Conservar las 68 pruebas existentes.

Agregar pruebas individuales para:

- Autenticación incorrecta.
- Intentos repetidos.
- Expiración de sesión.
- Cierre de sesión.
- Cambio de credenciales.
- Cookies protegidas.
- CSRF.
- Origin y Host.
- Escritura no autenticada.
- Formularios desactualizados.
- Medidores deshabilitados después de cargar el formulario.
- Campos inválidos.
- Solicitudes demasiado grandes.
- XSS.
- Redirecciones abiertas.
- Ausencia de secretos en logs.
- Límite de auditoría.
- Fallos de persistencia.
- Separación de endpoints públicos y administrativos.

Agregar pruebas que simulen indisponibilidad de Internet y verifiquen que la interfaz local y sus recursos siguen funcionando con datos previamente disponibles.

No depender de Internet para ejecutar las pruebas funcionales del dashboard.

### 16. PRUEBAS VISUALES

Utilizar Chrome headless o navegador local.

Verificar como mínimo:

- 390 px.
- 1366 px.
- 1920 px.

Comprobar:

- Dashboard general.
- Acceso al medidor individual.
- Pestaña Configuración.
- Botón Editar configuración.
- Autenticación administrativa.
- Edición de los cuatro campos.
- Guardado.
- Cancelación.
- Restauración.
- Mensajes de error.
- Cierre de sesión.
- Navegación mediante teclado.
- Actualización del nombre personalizado.

Utilizar datos sintéticos.

No utilizar recursos externos durante las pruebas.

### 17. DOCUMENTACIÓN DE CONECTIVIDAD

Crear o actualizar:

docs/arquitectura_conectividad.md

Documentar:

- Arquitectura del Access Point.
- Dirección objetivo 192.168.5.169.
- Separación de interfaces.
- Dashboard local.
- Administración local.
- Canal celular SIM7600G.
- Conexión inversa de soporte.
- Comunicación MQTT TLS.
- Comunicación LoRaWAN con TTN.
- Operación sin Internet.
- Aislamiento de redes.
- Restricciones de publicación web.
- Diferencia entre configuración de laboratorio y configuración definitiva.

Clasificar claramente cada elemento como:

- Implementado.
- Validado.
- Diseñado.
- Pendiente de instalación física.

No afirmar que el Access Point o el módem ya están configurados si no existe evidencia.

Actualizar:

- docs/fase02e2_administracion.md.
- docs/fase02e_personalizacion_diagnostico.md.
- docs/bitacora/bitacora_maestra.md.

### 18. FUTURA FASE DE CONECTIVIDAD CELULAR

Dejar documentado un bloque futuro, provisionalmente denominado:

FASE CONECTIVIDAD — SIM7600G Y ACCESS POINT

Su alcance será:

- Identificación del dongle SIM7600G.
- Verificación de controladores y modo USB.
- Configuración APN.
- Registro en red celular.
- Configuración de rutas.
- DNS.
- Reconexión automática.
- Pruebas MQTT TLS mediante 4G.
- Pruebas de comunicación LoRaWAN con TTN mediante 4G.
- Configuración del Access Point.
- DHCP local.
- IP fija 192.168.5.169.
- Aislamiento mediante firewall.
- Verificación de ausencia de publicación web por 4G.
- Configuración de conexión inversa autorizada.
- Pruebas de pérdida y recuperación de conectividad.
- Arranque automático.

No desarrollar ni ejecutar esta fase todavía.

Jaime Pedraza conectará físicamente el dongle cuando corresponda y autorizará su configuración.

### 19. RESTRICCIONES OBLIGATORIAS

- No implementar FASE 03.
- No utilizar SQLite todavía.
- No modificar el receptor MQTT.
- No modificar el decodificador.
- No modificar TTN.
- No generar downlinks.
- No modificar el firmware RAK5146.
- No modificar la cola LoRaWAN.
- No modificar capturas originales.
- No modificar tarifas.
- No configurar todavía el SIM7600G.
- No modificar NetworkManager.
- No modificar ModemManager.
- No modificar hostapd.
- No modificar DHCP.
- No modificar rutas ni firewall reales.
- No cambiar la configuración Ethernet actual.
- No intervenir en la Raspberry.
- No publicar el dashboard en Internet.
- No incorporar credenciales a Git.
- No realizar commit.
- No realizar push.
- No desplegar.

### 20. CRITERIOS DE ACEPTACIÓN

El bloque 02E.2 podrá aprobarse en desarrollo cuando:

- La administración web funcione correctamente.
- Los cuatro campos comerciales sean editables.
- La autorización de medidores sea vigente.
- Exista evidencia de TLS real.
- Las pruebas de seguridad estén aprobadas.
- La auditoría sea consistente.
- El dashboard público permanezca de solo lectura.
- La interfaz funcione sin Internet.
- Los recursos web sean completamente locales.
- La dirección del servidor sea configurable.
- La arquitectura Access Point y SIM7600G esté documentada.
- Las pruebas visuales estén ejecutadas.
- Las baterías completas estén aprobadas.
- Existan procedimientos concretos de validación Linux.
- Los pendientes físicos estén claramente diferenciados de los pendientes de desarrollo.

La instalación física del SIM7600G no es un requisito para aprobar el desarrollo de 02E.2.

La configuración real del Access Point tampoco debe bloquear el cierre del desarrollo de este bloque.

Ambos componentes se validarán posteriormente en la Raspberry.

### 21. FORMATO DE ENTREGA

Entregar:

1. Resumen ejecutivo.
2. Correcciones implementadas.
3. Autorización vigente de medidores.
4. Evidencias TLS reales.
5. Seguridad administrativa.
6. Arquitectura de conectividad definitiva.
7. Operación local sin Internet.
8. Matriz de permisos.
9. Pruebas nuevas.
10. Resultados Python 3.10.6.
11. Resultados Python 3.12.1.
12. Evidencias visuales.
13. Procedimiento de instalación.
14. Procedimiento de reversión.
15. Validaciones Linux pendientes.
16. Pendientes de Access Point y SIM7600G.
17. Archivos creados y modificados.
18. Actualización de documentación.
19. Actualización de bitácora maestra.
20. Git status.
21. Git diff --stat.
22. Git diff --check.
23. Dictamen técnico.

Clasificar exclusivamente:

- 02E.2 APROBADO EN DESARROLLO.
- 02E.2 APROBADO EN DESARROLLO CON VALIDACIONES DE LABORATORIO PENDIENTES.
- 02E.2 NO APROBADO.

Finalizar sin commit, push ni despliegue.

FIN DEL PROMPT.

### Ejecución y resultados

Estado inicial: rama feature/fase02-mqtt-ttn; 12 modificados y 11 rutas nuevas sin seguimiento. Leídos documentos obligatorios; git status, git diff --stat y git diff --check; este último sin errores y avisos LF/CRLF.

La fábrica administrativa por defecto rechaza escrituras con 503 si no hay autoridad coordinada; no existe aún una fuente real confiable coordinada con los cambios de medidores.yml. admin.update admite comprobación dentro del bloqueo de metadatos; la prueba con callback sintético demuestra rechazo tras revocación, no evita carreras con editores externos de configuración. No afirmar que hay autorización vigente implementada.

Nueva prueba tests/test_admin_tls_02e2.py arrancó Uvicorn real en loopback con certificado temporal autofirmado SAN 127.0.0.1; validó confianza y SAN, rechazó certificado no confiable y nombre incorrecto, inició y cerró sesión. No efectuó edición real por TLS porque escritura de fábrica se mantiene bloqueada. Se agregó prueba ASGI de recursos locales con socket.create_connection bloqueado y datos proyectados. No se probaron cortes de Internet físicos.

docs/arquitectura_conectividad.md describe AP wlan0 192.168.5.169 como objetivo, SIM7600G no instalado, Ethernet de laboratorio, aislamiento, soporte inverso futuro y limitaciones offline. Se actualizaron documentos 02E.2 y 02E. No se modificaron redes ni servicios en Raspberry.

Pruebas completas separadas: Python 3.10.6 72 OK, 14,558 s; Python 3.12.1 72 OK, 16,537 s; sin fallos ni omisiones. Pendiente fuente de autorización coordinada, matriz y validación POSIX, TLS de edición, pruebas visuales y requisitos de seguridad restantes, instalación/reversión verificada. Ninguna prueba POSIX, visual, AP o módem se afirma ejecutada. Sin commit, push ni despliegue. Dictamen 02E.2 NO APROBADO.


## 02E.2 ? registro comercial y cierre funcional parcial, 2026-12-17

### Prompt completo

# PROMPT CODEX — 02E.2
## Resolución del bloqueo administrativo y cierre funcional

### 1. ROL

Actúa como arquitecto de software senior, desarrollador Python Full Stack y especialista en FastAPI, seguridad de aplicaciones, Linux y sistemas industriales IoT.

### 2. TAREA PRINCIPAL

Resolver el bloqueo que actualmente impide editar los metadatos comerciales desde la aplicación administrativa de SAMEE-WATER.

No rediseñar toda la aplicación.

Implementar una solución proporcionada al alcance real del producto y completar las pruebas de edición mediante HTTPS.

### 3. REVISIÓN INICIAL

Leer:

- AGENTS.md.
- prompt.md.
- codexrules.md.
- docs/bitacora/bitacora_maestra.md.
- docs/fase02e_personalizacion_diagnostico.md.
- docs/fase02e2_administracion.md.
- docs/arquitectura_conectividad.md.

Trabajar exclusivamente en:

D:\promate\raspberry\SAMEE-WATER

Rama informada:

feature/fase02-mqtt-ttn

Preservar los cambios existentes.

La ejecución anterior reportó doce archivos modificados y trece rutas nuevas sin seguimiento.

Ejecutar git status, git diff --stat y git diff --check.

Incorporar este prompt a la bitácora maestra acumulativa.

### 4. RESULTADOS EXISTENTES

Conservar:

- Persistencia atómica.
- Auditoría integrada.
- Herramienta administrativa local.
- Autenticación scrypt.
- Cookies protegidas.
- Control CSRF.
- Validación de origen.
- Control de formularios desactualizados.
- Aplicación administrativa independiente.
- Prueba TLS real.
- Validación de certificado y SAN.
- Rechazo de certificados no confiables.
- Rechazo de nombres incorrectos.
- Inicio y cierre de sesión HTTPS.
- Recursos web locales.

Resultados anteriores:

- Python 3.10.6: 72 pruebas aprobadas.
- Python 3.12.1: 72 pruebas aprobadas.

La edición permanece bloqueada debido a que no existe coordinación entre la autoridad administrativa y posibles ediciones externas de medidores.yml.

### 5. NUEVA DECISIÓN DE ARQUITECTURA

Jaime Pedraza autoriza separar formalmente las responsabilidades técnicas y comerciales.

La configuración técnica pertenece exclusivamente a PYP.

Incluye:

- ID interno.
- DevEUI.
- Device ID TTN.
- Modelo.
- Perfil de decodificación.
- Estado habilitado o deshabilitado.
- Asociación de dispositivos físicos.
- Parámetros de comunicación.

La configuración comercial pertenece a la administración local autorizada.

Incluye exclusivamente:

- Nombre personalizado.
- Ubicación.
- Descripción.
- Referencia comercial.

Una modificación comercial no tiene efectos sobre la configuración técnica, la recepción MQTT, las mediciones ni el estado habilitado de un medidor.

### 6. RESOLUCIÓN DEL BLOQUEO DE AUTORIZACIÓN

Revisar el criterio anterior que exigía garantizar de forma absoluta que ningún editor externo de medidores.yml pudiera deshabilitar un medidor simultáneamente con una modificación comercial.

Este criterio debe sustituirse por un modelo de autorización adecuado a la separación de responsabilidades establecida.

Los metadatos comerciales no constituyen autorización para operar físicamente el medidor.

La administración web podrá modificar metadatos de identidades comerciales previamente registradas por PYP.

Implementar un registro mínimo de identidades autorizadas, independiente de las credenciales MQTT y de las capturas originales.

Este registro deberá:

- Ser creado y actualizado exclusivamente mediante una herramienta técnica autorizada por PYP.
- Identificar los medidores registrados.
- Mantener una vinculación inequívoca con la identidad técnica correspondiente.
- Impedir que el servidor administrativo modifique esa vinculación.
- Permitir distinguir identidades retiradas o reemplazadas.
- Ser independiente de la proyección pública meters.json.

Evaluar utilizar una identidad estable derivada de la asociación entre ID interno y DevEUI, o un identificador persistente equivalente.

No utilizar únicamente el nombre comercial ni únicamente el ID interno si este puede reutilizarse.

La aplicación administrativa no deberá acceder a las credenciales MQTT ni a la configuración técnica completa.

### 7. MEDIDORES DESHABILITADOS

Aplicar las siguientes reglas:

- Los medidores deshabilitados no aparecen en el dashboard público.
- Los metadatos comerciales existentes pueden conservarse.
- La modificación comercial no puede habilitar un medidor.
- La modificación comercial no puede reactivar un dispositivo retirado.
- La información comercial no puede modificar la asociación física del medidor.
- Cuando PYP retire una identidad del registro administrativo autorizado, las nuevas modificaciones deben rechazarse.
- Si una proyección anterior todavía muestra un medidor retirado, esto no debe permitir modificar su registro administrativo.

Si un medidor acaba de ser deshabilitado técnicamente pero conserva una identidad comercial registrada, una modificación exclusivamente comercial no constituye una reactivación del equipo ni una alteración de sus mediciones.

Documentar expresamente esta semántica.

No afirmar que se garantiza sincronización instantánea con editores externos que no participan en el mecanismo administrativo.

### 8. REEMPLAZO DE MEDIDORES FÍSICOS

Agregar una protección específica para el siguiente escenario:

El medidor con ID interno 1 es reemplazado por otro dispositivo con diferente DevEUI.

La configuración comercial anterior no deberá transferirse automáticamente al nuevo dispositivo sin una decisión explícita de PYP.

Implementar:

- Detección de discrepancias de identidad.
- Rechazo de asociaciones ambiguas.
- Conservación del registro histórico anterior.
- Procedimiento documentado de reasignación comercial autorizada.

No modificar las capturas originales.

### 9. HABILITAR LA EDICIÓN WEB

Una vez implementado el mecanismo de autorización, permitir la edición mediante la aplicación administrativa HTTPS.

Verificar:

- Selección del medidor.
- Edición del nombre.
- Edición de ubicación.
- Edición de descripción.
- Edición de referencia comercial.
- Guardado.
- Auditoría.
- Restauración de valores predeterminados.
- Conflictos entre sesiones.
- Persistencia después de reiniciar la aplicación.

La edición deberá permanecer deshabilitada si no existe una configuración de autorización válida, credenciales administrativas o certificados adecuados.

No habilitar escritura mediante una opción insegura que omita los controles.

### 10. PRUEBA TLS COMPLETA

Ampliar la prueba TLS existente.

Ejecutar un flujo completo mediante Uvicorn HTTPS real:

1. Validar el certificado.
2. Iniciar sesión.
3. Seleccionar un medidor registrado.
4. Modificar los cuatro campos comerciales.
5. Guardar los cambios.
6. Verificar la persistencia.
7. Verificar la auditoría.
8. Ejecutar una nueva proyección.
9. Consultar el dashboard público.
10. Confirmar que aparece el nombre personalizado.
11. Restaurar los valores predeterminados.
12. Cerrar sesión.

Utilizar certificados temporales confiables y datos sintéticos.

No desactivar la verificación TLS.

### 11. CONECTIVIDAD DEFINITIVA

Preservar las condiciones documentadas:

- Dashboard local mediante Access Point.
- IP objetivo: 192.168.5.169.
- Consulta: puerto 8000.
- Administración HTTPS: puerto 8443.
- Sin publicación en Internet.
- Internet mediante SIM7600G USB 4G.
- Soporte técnico mediante conexión inversa autorizada.
- Ethernet únicamente para laboratorio o mantenimiento.
- Sin recursos web externos.

No configurar todavía el módem ni modificar las interfaces de red.

### 12. PRUEBAS ADICIONALES

Agregar pruebas para:

- Identidad comercial registrada.
- Identidad comercial no registrada.
- Identidad retirada.
- Medidor reemplazado con diferente DevEUI.
- ID interno reutilizado.
- Proyección pública desactualizada.
- Edición comercial sin modificación de datos técnicos.
- Persistencia y auditoría.
- Concurrencia administrativa.
- Edición completa mediante TLS real.
- Restauración mediante TLS real.
- Actualización de la proyección después de editar.

Conservar las 72 pruebas anteriores.

Ejecutar las baterías completas por separado en:

- Python 3.10.6.
- Python 3.12.1.

### 13. PRUEBAS VISUALES

Ejecutar Chrome headless o navegador local con datos sintéticos.

Verificar como mínimo:

- 390 px.
- 1366 px.
- 1920 px.

Comprobar:

- Inicio de sesión.
- Selección de medidor.
- Edición de los cuatro campos.
- Guardado.
- Restauración.
- Cierre de sesión.
- Aparición del nombre personalizado en el dashboard.

Registrar evidencia real.

### 14. DOCUMENTACIÓN

Actualizar:

- docs/fase02e2_administracion.md.
- docs/fase02e_personalizacion_diagnostico.md.
- docs/arquitectura_conectividad.md.
- docs/bitacora/bitacora_maestra.md.

Documentar especialmente:

- Separación técnica y comercial.
- Registro de identidades autorizadas.
- Procedimiento de alta y retiro de identidades.
- Procedimiento de reemplazo físico.
- Límites de autorización.
- Comandos reales de instalación.
- Matriz de permisos.
- Procedimiento de reversión.
- Pruebas Linux y Raspberry pendientes.

No declarar ejecutadas verificaciones que únicamente estén documentadas.

### 15. RESTRICCIONES

- No implementar FASE 03.
- No utilizar SQLite.
- No modificar el receptor MQTT.
- No modificar el decodificador.
- No modificar TTN.
- No modificar las capturas originales.
- No modificar el firmware RAK5146.
- No modificar la cola LoRaWAN.
- No modificar tarifas privadas.
- No configurar el SIM7600G.
- No configurar el Access Point.
- No intervenir en la Raspberry.
- No realizar commit.
- No realizar push.
- No realizar despliegue.

### 16. CRITERIOS DE ACEPTACIÓN

El bloque 02E.2 podrá aprobarse en desarrollo con validaciones de laboratorio pendientes cuando:

- La edición comercial web esté efectivamente habilitada bajo una configuración válida.
- La autorización no dependa de meters.json.
- Los identificadores técnicos permanezcan protegidos.
- Se detecte la reutilización de identidades.
- Exista una prueba completa de edición mediante HTTPS real.
- Los cambios sean persistentes y auditados.
- El dashboard refleje el nombre personalizado.
- Las pruebas visuales estén ejecutadas.
- Las baterías completas estén aprobadas.
- Existan procedimientos reproducibles para instalación, permisos y reversión.

Las pruebas POSIX, systemd, Access Point y SIM7600G podrán quedar pendientes de laboratorio, siempre que no se confundan con funcionalidades de desarrollo sin implementar.

### 17. FORMATO DE ENTREGA

Entregar:

1. Resumen de la solución.
2. Modelo de autorización implementado.
3. Manejo de identidades retiradas.
4. Manejo de reemplazos físicos.
5. Evidencia de edición HTTPS real.
6. Evidencias visuales.
7. Pruebas nuevas.
8. Resultados de ambas versiones Python.
9. Archivos modificados.
10. Documentación actualizada.
11. Bitácora maestra.
12. Validaciones Linux pendientes.
13. Git status.
14. Git diff --stat.
15. Git diff --check.
16. Dictamen final del bloque 02E.2.

Implementar, probar y documentar.

No finalizar únicamente con otro diseño o propuesta.

Finalizar sin commit, push ni despliegue.

FIN DEL PROMPT.

### Ejecución y evidencia

Estado inicial: feature/fase02-mqtt-ttn; 12 modificados y 13 rutas sin seguimiento. Revisados instrucciones y documentos requeridos, git status, diff stat y diff check.

Se añadió identity_registry.py: registro PYP con huella ID/DevEUI, vínculo opaco, estado, historial, alta, retiro y --adopt explícito si hay metadatos. Usa bloqueo de metadatos para coordinar cambios y escrituras administrativas. Proyección de producción oculta personalización y vínculo ante ausencia de registro, retiro o cambio de DevEUI; app administrativa filtra y autoriza bajo bloqueo contra registro, sin exponer DevEUI. El estado técnico habilitado sigue separado. Ediciones externas que ignoren bloqueo no están sincronizadas.

Prueba TLS sintética real mediante Uvicorn, certificado temporal confiado y SAN: login, cuatro campos, guardado, documento y auditoría, nueva proyección, API pública, restauración y logout; validación TLS positiva y rechazo de CA y nombre incorrectos. Pruebas nuevas de retiro, identidad desconocida, reemplazo de DevEUI, adopción explícita y migración de metadatos.

Pruebas completas independientes: Python 3.10.6 75 OK en 10,452 s; Python 3.12.1 75 OK en 12,130 s; sin omisiones ni fallos. Pruebas visuales de esta fase NO ejecutadas; quedan pendientes. Matriz POSIX, systemd y procedimientos en docs/fase02e2_administracion.md son propuestas no validadas en Linux; grupo samee-registry debe existir antes de instalar unidades. No se comprobó instalación/reversión ni se accedió a Raspberry. Sin commit ni push. Estado 02E.2 NO APROBADO por pruebas visuales y permisos/procedimientos pendientes.


## Verificación final 02E.2 ? 2026-12-17

### Prompt completo

# PROMPT CODEX — VERIFICACIÓN FINAL 02E.2
## SAMEE-WATER — Administración comercial local

### ROL

Actúa como ingeniero senior de software, especialista en QA, FastAPI, Linux, systemd y seguridad de aplicaciones industriales IoT.

### TAREA

Completar exclusivamente las verificaciones pendientes del bloque 02E.2.

La funcionalidad de edición comercial mediante HTTPS real ya está implementada y probada.

No rediseñar la arquitectura ni ampliar el alcance funcional.

### 1. REVISIÓN INICIAL

Leer:

- AGENTS.md.
- prompt.md.
- codexrules.md.
- docs/bitacora/bitacora_maestra.md.
- docs/fase02e2_administracion.md.
- docs/fase02e_personalizacion_diagnostico.md.
- docs/arquitectura_conectividad.md.

Trabajar exclusivamente en:

D:\promate\raspberry\SAMEE-WATER

Rama:

feature/fase02-mqtt-ttn

Estado anterior informado:

- Doce archivos modificados.
- Quince rutas nuevas sin seguimiento.
- 75 pruebas aprobadas en Python 3.10.6.
- 75 pruebas aprobadas en Python 3.12.1.

Preservar todos los cambios existentes.

Registrar íntegramente este prompt en la bitácora maestra.

### 2. CONSERVAR LA ARQUITECTURA EXISTENTE

No modificar innecesariamente:

- Registro de identidades PYP.
- Vinculación entre ID interno y DevEUI.
- Identificador opaco de identidad.
- Historial de identidades.
- Opción explícita --adopt.
- Persistencia comercial.
- Auditoría atómica.
- Autenticación scrypt.
- Sesiones.
- Protección CSRF.
- Validación TLS.
- Control de concurrencia.
- Proyección pública.
- Aplicación administrativa independiente.

El flujo completo mediante HTTPS real ya fue probado con datos sintéticos.

Únicamente realizar correcciones adicionales si se identifica un defecto concreto durante las verificaciones.

### 3. PRIORIDAD A — PRUEBAS VISUALES

Ejecutar las pruebas visuales mediante Chrome headless o navegador automatizado local.

Utilizar datos sintéticos y certificados temporales confiables.

Resoluciones mínimas:

- 390 px.
- 1366 px.
- 1920 px.

Verificar:

1. Pantalla de inicio de sesión.
2. Listado de medidores habilitados para administración.
3. Selección de un medidor.
4. Formulario de edición.
5. Modificación del nombre.
6. Modificación de ubicación.
7. Modificación de descripción.
8. Modificación de referencia comercial.
9. Guardado.
10. Confirmación de cambios.
11. Cancelación.
12. Restauración de valores predeterminados.
13. Mensajes de error.
14. Cierre de sesión.
15. Nombre personalizado visible en el dashboard público.
16. Navegación mediante teclado.
17. Ausencia de desplazamiento horizontal innecesario.

Verificar específicamente el acceso desde la pestaña Configuración del medidor hacia la administración HTTPS.

No utilizar capturas con información real de clientes.

Guardar las evidencias en:

docs/evidencias_02e2/

No incorporar certificados privados, contraseñas, tokens ni archivos temporales sensibles.

### 4. PRIORIDAD B — MATRIZ DE PERMISOS

Revisar y consolidar los permisos requeridos entre:

- Usuario pi.
- Usuario samee-web.
- Usuario administrativo dedicado.
- Grupo samee-registry.
- Proyector.
- Herramienta administrativa local.

Verificar los permisos previstos para:

- Código fuente.
- Entorno virtual.
- Registro de identidades PYP.
- Metadatos comerciales.
- Auditoría.
- Directorios temporales.
- Archivos de bloqueo.
- Credenciales administrativas.
- Certificado y clave TLS.
- Proyección pública.

El servicio administrativo no debe poder modificar el registro de identidades PYP.

La aplicación pública debe permanecer de solo lectura.

El proyector debe poder leer los metadatos y las identidades autorizadas.

Verificar que el reemplazo atómico preserve los permisos necesarios.

Evaluar propietarios, grupos, setgid y UMask.

No utilizar permisos 777 ni conceder privilegios innecesarios.

### 5. PRIORIDAD C — INSTALACIÓN Y REVERSIÓN

Preparar un procedimiento completo y reproducible para actualizar la Raspberry existente desde la versión 02D.1.

El procedimiento deberá incluir:

1. Verificación del estado inicial.
2. Verificación de servicios existentes.
3. Respaldo de las configuraciones necesarias.
4. Preparación de usuarios y grupos.
5. Creación del grupo samee-registry.
6. Preparación de directorios.
7. Asignación de propietarios y permisos.
8. Creación de credenciales administrativas.
9. Generación y configuración de certificados.
10. Registro PYP de la identidad del medidor.
11. Validación de los archivos systemd.
12. Instalación de la unidad administrativa.
13. Actualización del proyector.
14. Actualización del servidor público.
15. Validación funcional.
16. Procedimiento de reversión.

Todos los comandos deberán corresponder a funcionalidades realmente implementadas.

No inventar argumentos de herramientas administrativas.

El procedimiento debe ser repetible y evitar sobrescribir configuraciones o credenciales existentes.

Preservar las capturas originales y la recepción MQTT durante la actualización.

### 6. VALIDACIÓN LINUX

Comprobar si existe un entorno Linux disponible en el PC.

Si existe, ejecutar allí las verificaciones POSIX y systemd que realmente permita dicho entorno.

Si no existe, documentar la limitación y preparar un protocolo concreto de validación posterior en Raspberry.

No instalar WSL, máquinas virtuales ni componentes globales sin autorización.

No acceder ni modificar remotamente la Raspberry.

Diferenciar claramente:

- Prueba ejecutada.
- Prueba aprobada.
- Prueba no ejecutada.
- Validación física pendiente.

La ausencia de Linux en el PC no deberá impedir aprobar el desarrollo cuando todas las funcionalidades estén implementadas, las pruebas disponibles estén aprobadas y el procedimiento de laboratorio sea reproducible.

### 7. ARQUITECTURA DE CONECTIVIDAD

Conservar los requisitos definitivos:

- Dashboard mediante Access Point local.
- Dirección objetivo: 192.168.5.169.
- Consulta HTTP: puerto 8000.
- Administración HTTPS: puerto 8443.
- Sin publicación web en Internet.
- Salida a Internet mediante SIM7600G USB 4G.
- Conexión inversa para soporte técnico autorizado PYP.
- Recursos gráficos locales.
- Ethernet para laboratorio y mantenimiento.

No configurar todavía el módem SIM7600G ni el Access Point.

Mantener la configuración de laboratorio actual.

### 8. PRUEBAS AUTOMATIZADAS

Ejecutar nuevamente las baterías completas por separado:

- Python 3.10.6.
- Python 3.12.1.

Conservar las 75 pruebas existentes.

Agregar pruebas adicionales únicamente cuando sean necesarias para verificar defectos identificados durante esta ejecución.

Ejecutar:

- node --check, cuando corresponda.
- git diff --check.
- Verificación SHA-256 del logo original PYP.

Registrar los resultados reales.

### 9. DOCUMENTACIÓN

Actualizar:

- docs/fase02e2_administracion.md.
- docs/fase02e_personalizacion_diagnostico.md.
- docs/arquitectura_conectividad.md.
- docs/bitacora/bitacora_maestra.md.

Incluir:

- Evidencias visuales.
- Matriz de permisos definitiva propuesta.
- Procedimiento de instalación.
- Procedimiento de reversión.
- Pruebas realizadas.
- Pruebas pendientes de laboratorio.
- Riesgos y limitaciones.

Mantener una única bitácora maestra acumulativa.

### 10. RESTRICCIONES

- No implementar 02E.3.
- No implementar FASE 03.
- No utilizar SQLite.
- No modificar MQTT.
- No modificar el decodificador.
- No modificar TTN.
- No modificar capturas originales.
- No modificar firmware RAK5146.
- No modificar la cola LoRaWAN.
- No configurar SIM7600G.
- No configurar Access Point.
- No intervenir en la Raspberry.
- No realizar commit.
- No realizar push.
- No desplegar.

### 11. CRITERIOS DE CIERRE

Clasificar el bloque 02E.2 como APROBADO EN DESARROLLO CON VALIDACIONES DE LABORATORIO PENDIENTES cuando:

- La edición web mediante HTTPS real esté probada.
- Las pruebas visuales estén ejecutadas y aprobadas.
- Las baterías completas estén aprobadas.
- Exista una matriz de permisos técnicamente consistente.
- Exista un procedimiento reproducible de instalación.
- Exista un procedimiento reproducible de reversión.
- Las validaciones Linux pendientes estén claramente identificadas.

No declarar aprobación de laboratorio sin ejecutar las pruebas correspondientes en Linux y Raspberry.

### 12. FORMATO DE ENTREGA

Entregar:

1. Resultado de pruebas visuales.
2. Evidencias generadas.
3. Matriz de permisos.
4. Procedimiento de instalación.
5. Procedimiento de reversión.
6. Pruebas Python 3.10.6.
7. Pruebas Python 3.12.1.
8. Validaciones Linux pendientes.
9. Archivos creados y modificados.
10. Actualización de bitácora maestra.
11. Git status.
12. Git diff --stat.
13. Git diff --check.
14. Dictamen final del bloque.

No entregar solamente otro plan de trabajo.

Ejecutar las verificaciones disponibles y finalizar sin commit, push ni despliegue.

FIN DEL PROMPT.

### Ejecución y resultados

Estado inicial: feature/fase02-mqtt-ttn, 12 archivos modificados y 15 rutas nuevas sin seguimiento. Revisados documentos obligatorios, git status, git diff --stat y git diff --check.

Chrome headless con fixture sintética local y certificado temporal: localizó el enlace HTTPS en Configuración, pero al abrirlo mostró Error de privacidad. Una excepción SPKI temporal no constituyó confianza de certificado ni permitió completar el flujo. No hay evidencia visual aprobada ni capturas de sesión administrativa; fixture y servidores detenidos. tests/visual_02e2_fixture.py y tests/visual_02e2_chrome.js conservan el intento reproducible. No se instaló una CA en el equipo.

Defecto corregido en admin_credentials.py: al heredar samee-registry en el directorio de credenciales, el archivo de hash podía adquirir un grupo con acceso del proyector. Antes de publicar, fchown asigna el grupo samee-admin en POSIX. No se ejecutó verificación POSIX de este cambio. Se documentó matriz de permisos y protocolo de laboratorio parcial en docs/fase02e2_administracion.md; reemplazo y reversión de unidades aún no tienen comandos validados para el estado existente. Actualizados docs/fase02e_personalizacion_diagnostico.md y docs/arquitectura_conectividad.md.

WSL --list --quiet: acceso denegado Wsl/EnumerateDistros/Service/E_ACCESSDENIED. Docker version: sin acceso a config de usuario y pipe de daemon ausente. No se ejecutaron pruebas Linux, permisos POSIX ni systemd-analyze. Python 3.10.6: 75 pruebas OK en 24,038 s; Python 3.12.1: 75 OK en 19,672 s, ejecuciones separadas, ninguna omitida. node --check de ambos JS código 0. SHA256 logo 15038971C06A40E3A6A5714C3E07BEADE298C48D777E14C81A154DFE75A839C1. git diff --check sin errores, avisos LF/CRLF.

Pendiente: certificar visualmente login, edición, guardado, cancelación, restauración y cierre en 390/1366/1920 con certificado confiable; probar ACL y usuarios reales, fsync, systemd y procedimientos concretos de sustitución/reversión en laboratorio. Dictamen 02E.2 NO APROBADO. No commit, push ni despliegue.


## Cierre 02E.2 y preparación multiproveedor ? 2026-12-17

### Prompt completo

# PROMPT CODEX — CIERRE 02E.2 Y PREPARACIÓN MULTIPROVEEDOR LoRaWAN

## 1. ROL

Actúa como arquitecto de software senior, desarrollador Python, especialista en FastAPI, LoRaWAN, AWS IoT Core, ChirpStack, TTN, Linux, TLS, systemd y sistemas industriales IoT.

El producto SAMEE-WATER pertenece a PYP Tecnología Electrónica S.A.S. y está orientado a comercialización e instalación de múltiples equipos.

## 2. TAREA

Ejecutar dos bloques de trabajo claramente diferenciados:

A. Completar las verificaciones pendientes de 02E.2.

B. Preparar la configuración y arquitectura multiproveedor LoRaWAN mediante YAML.

No implementar todavía la migración efectiva hacia AWS o ChirpStack.

No rediseñar las funcionalidades administrativas ya verificadas.

Implementar, probar y documentar.

## 3. REVISIÓN INICIAL OBLIGATORIA

Leer completamente:

- AGENTS.md.
- prompt.md.
- codexrules.md.
- docs/bitacora/bitacora_maestra.md.
- docs/fase02e2_administracion.md.
- docs/fase02e_personalizacion_diagnostico.md.
- docs/arquitectura_conectividad.md.

Directorio:

D:\promate\raspberry\SAMEE-WATER

Repositorio:

https://github.com/pyptec/SAMEE-WATER.git

Rama informada:

feature/fase02-mqtt-ttn

Estado anterior:

- Doce archivos modificados.
- Diecisiete rutas nuevas sin seguimiento.
- 75 pruebas aprobadas en Python 3.10.6.
- 75 pruebas aprobadas en Python 3.12.1.
- TLS real verificado.
- Pruebas visuales administrativas bloqueadas por confianza del certificado en Chrome.
- WSL con acceso denegado.
- Docker sin conexión con daemon.

Ejecutar git status, git diff --stat y git diff --check.

Preservar todos los cambios existentes.

Registrar íntegramente este prompt en la bitácora maestra acumulativa.

---

# BLOQUE A — CIERRE 02E.2

## 4. CONFIANZA TLS EN CHROME

Resolver la advertencia de privacidad que impidió ejecutar las pruebas visuales administrativas.

La prueba independiente de TLS real ya verificó correctamente:

- Certificado confiable.
- SAN.
- Rechazo de certificados no confiables.
- Rechazo de nombres incorrectos.
- Inicio de sesión.
- Edición de los cuatro campos comerciales.
- Persistencia.
- Auditoría.
- Restauración.
- Cierre de sesión.

No modificar innecesariamente la implementación HTTPS.

Revisar el mecanismo de generación del certificado temporal de pruebas.

Preparar una autoridad certificadora exclusiva para laboratorio y un certificado de servidor con SAN apropiado.

Configurar un entorno de navegador de pruebas que confíe en dicha autoridad, utilizando mecanismos soportados por el entorno disponible.

No instalar autoridades certificadoras de forma permanente en el sistema operativo sin autorización.

Si es necesario utilizar un almacén de confianza temporal, documentar su creación, alcance y limpieza.

No utilizar:

- --ignore-certificate-errors.
- verify=False.
- Desactivación global de TLS.
- Omisión indiscriminada de advertencias de seguridad.

No declarar aprobada la prueba visual HTTPS si el navegador no confía efectivamente en el certificado.

## 5. PRUEBAS VISUALES ADMINISTRATIVAS

Ejecutar Chrome headless o un navegador local automatizado utilizando datos sintéticos.

Resoluciones:

- 390 px.
- 1366 px.
- 1920 px.

Verificar:

- Acceso desde Configuración hacia administración.
- Inicio de sesión HTTPS.
- Listado de medidores.
- Edición del nombre.
- Edición de ubicación.
- Edición de descripción.
- Edición de referencia comercial.
- Guardado.
- Cancelación.
- Restauración.
- Mensajes de error.
- Cierre de sesión.
- Actualización posterior del nombre en el dashboard.
- Navegación mediante teclado.
- Ausencia de desplazamiento horizontal innecesario.

Guardar evidencias sintéticas en:

docs/evidencias_02e2/

No incorporar claves privadas, contraseñas ni tokens.

## 6. INSTALACIÓN Y REVERSIÓN

Completar los procedimientos para actualizar la Raspberry existente desde 02D.1.

Incluir comandos reales para:

- Comprobar estado inicial.
- Respaldar unidades systemd y drop-ins.
- Preparar grupos y usuarios.
- Crear el grupo samee-registry.
- Preparar permisos de metadatos.
- Preparar permisos del registro PYP.
- Preparar credenciales administrativas.
- Preparar certificados.
- Registrar el medidor autorizado.
- Actualizar dependencias.
- Sustituir unidades versionadas.
- Preservar configuraciones locales.
- Ejecutar pruebas.
- Revertir a la versión anterior.

Preservar especialmente:

- El drop-in del proyector con SupplementaryGroups=pi.
- El drop-in de acceso LAN actualmente operativo.
- Las capturas JSONL.
- Las credenciales MQTT.
- El receptor MQTT.
- Los servicios LoRaWAN existentes.

Revisar que la reversión restaure código, dependencias y unidades compatibles, sin eliminar configuraciones comerciales ni datos capturados durante las pruebas.

No activar ni modificar servicios de la Raspberry todavía.

WSL y Docker no están disponibles en el entorno informado.

No intentar instalarlos nuevamente sin autorización.

Preparar las validaciones POSIX y systemd como un protocolo ejecutable posteriormente en Raspberry.

Diferenciar las pruebas ejecutadas de las pendientes de laboratorio.

## 7. DICTAMEN 02E.2

Clasificar el bloque como:

- APROBADO EN DESARROLLO.
- APROBADO EN DESARROLLO CON VALIDACIONES DE LABORATORIO PENDIENTES.
- NO APROBADO.

No exigir una validación física en Raspberry para aprobar el desarrollo si las funcionalidades están completas, las pruebas disponibles están aprobadas y los procedimientos pendientes son concretos y reproducibles.

No declarar aprobada toda la FASE 02E.

---

# BLOQUE B — ARQUITECTURA MULTIPROVEEDOR LoRaWAN

## 8. OBJETIVO COMERCIAL

SAMEE-WATER deberá poder evolucionar hacia una solución comercial independiente del proveedor de red LoRaWAN.

Se contemplarán tres proveedores:

1. TTN / The Things Stack.
2. AWS IoT Core for LoRaWAN.
3. ChirpStack local.

TTN es el proveedor actualmente operativo y debe conservarse sin modificaciones en su comportamiento.

AWS y ChirpStack se incorporarán inicialmente como opciones previstas en la arquitectura y configuración, no como integraciones operativas.

## 9. NUEVO ARCHIVO YAML

Diseñar un archivo de configuración independiente:

/etc/samee-water/lorawan.yml

Crear una plantilla versionada dentro de la estructura de configuración existente del repositorio.

Estructura inicial propuesta:

```yaml
lorawan:
  provider: ttn

  providers:
    ttn:
      config_file: /etc/samee-water/mqtt.yml

    aws:
      region: us-east-1
      config_file: /etc/samee-water/aws.yml

    chirpstack:
      config_file: /etc/samee-water/chirpstack.yml
```

Revisar esta estructura frente a las convenciones existentes del proyecto.

No duplicar innecesariamente los parámetros MQTT ya configurados.

No incluir secretos en la plantilla.

Mantener las configuraciones privadas fuera del repositorio.

No crear archivos privados reales en la Raspberry.

## 10. CONFIGURACIÓN COMPATIBLE CON VERSIONES ANTERIORES

La versión actualmente instalada funciona sin lorawan.yml.

Por tanto:

- Si el archivo nuevo no existe, conservar TTN como proveedor predeterminado.
- Mantener la configuración mqtt.yml existente.
- No exigir migraciones manuales para seguir utilizando TTN.
- No cambiar las credenciales actuales.
- No modificar los topics actuales.
- No cambiar el comportamiento de la recepción MQTT.
- No modificar las capturas existentes.

La ausencia del archivo nuevo no debe impedir iniciar el receptor existente.

Un archivo existente pero inválido debe generar un error controlado, sin seleccionar silenciosamente otro proveedor.

## 11. VALIDACIÓN DE PROVEEDORES

Valores permitidos:

- ttn.
- aws.
- chirpstack.

Implementar validación de configuración.

Rechazar:

- Proveedores desconocidos.
- Configuraciones mal formadas.
- Valores duplicados o ambiguos.
- Configuraciones inseguras.
- Rutas o parámetros requeridos inválidos.

AWS y ChirpStack deberán quedar identificados como proveedores pendientes de implementación.

Si el usuario selecciona uno de estos proveedores antes de implementar su adaptador, devolver un mensaje explícito y controlado.

No simular una conexión funcional.

No iniciar automáticamente TTN cuando se selecciona AWS o ChirpStack.

No establecer conexiones simultáneas con distintos servidores LoRaWAN.

## 12. INTERFAZ COMÚN DE PROVEEDORES

Diseñar y preparar el contrato de integración común de proveedores LoRaWAN.

El formato interno de SAMEE-WATER deberá conservar, cuando esté disponible:

- Proveedor de origen.
- Identidad del dispositivo.
- DevEUI.
- ID interno.
- Device ID del proveedor.
- Identificador de sesión, cuando exista.
- Frame counter.
- FPort.
- Payload original.
- Fecha de medición.
- Fecha de recepción del proveedor.
- Fecha de recepción local.
- RSSI.
- SNR.
- Información del gateway.
- Metadatos adicionales.
- Advertencias de calidad.
- Indicadores de procedencia.

Identificar campos obligatorios, opcionales y específicos de cada proveedor.

No inventar valores para campos ausentes.

No asumir que AWS, TTN y ChirpStack generan exactamente los mismos campos.

Conservar los datos originales para trazabilidad.

Preparar la arquitectura para que el decodificador Axioma, la persistencia, los indicadores y el dashboard no dependan directamente del formato particular de cada servidor LoRaWAN.

No refactorizar todavía el receptor MQTT operativo.

Implementar únicamente componentes nuevos y aislados que permitan preparar la selección y el contrato común sin alterar el comportamiento existente.

Cualquier integración del nuevo selector con el receptor activo deberá realizarse posteriormente, mediante una fase específica y pruebas de regresión.

## 13. ARQUITECTURA TTN

Documentar la arquitectura actual:

Axioma → RAK5146 → Packet Forwarder UDP → cola LoRaWAN → TTN → MQTT TLS → SAMEE-WATER.

Conservar la configuración actual:

- Banda AU915.
- RAK5146.
- Raspberry Pi 4.
- Cola LoRaWAN.
- Receptor MQTT TTN.
- Capturas JSONL.
- Dashboard local.

No modificar estos componentes.

## 14. ARQUITECTURA AWS IoT Core for LoRaWAN

Preparar el diseño de una futura integración:

Axioma → RAK5146 → LoRa Basics Station → SIM7600G → AWS IoT Core for LoRaWAN → enrutamiento seguro → SAMEE-WATER.

Documentar las necesidades futuras:

- Compatibilidad del RAK5146.
- LoRa Basics Station.
- Certificados del gateway.
- Registro de dispositivos.
- Parámetros AU915.
- Aprovisionamiento.
- Integración mediante reglas AWS IoT.
- Receptor de mensajes.
- Normalización.
- Seguridad por instalación.
- Gestión de flotas.
- Recuperación de información después de fallos 4G.
- Costos operativos.

No instalar Basics Station.

No crear recursos AWS.

No utilizar credenciales AWS reales.

No migrar medidores existentes.

No asumir que la cola UDP actual es compatible con Basics Station.

## 15. ARQUITECTURA CHIRPSTACK LOCAL

Preparar el diseño de una futura integración:

Axioma → RAK5146 → ChirpStack local → MQTT local → SAMEE-WATER.

La finalidad es permitir que el equipo reciba y procese nuevas mediciones incluso sin Internet, una vez completada y validada la implementación.

Evaluar documentalmente:

- Compatibilidad RAK5146.
- Gateway Bridge o componente equivalente.
- PostgreSQL.
- Redis.
- Broker MQTT local.
- Consumo de CPU.
- Consumo de RAM.
- Escrituras en almacenamiento.
- Arranque automático.
- Recuperación después de cortes eléctricos.
- Aprovisionamiento de medidores.
- Seguridad de claves LoRaWAN.
- Capacidad para diez medidores.
- Escalabilidad futura.

Considerar que el hardware actual es Raspberry Pi 4 de 2 GB.

No instalar PostgreSQL, Redis, Mosquitto ni ChirpStack.

No reactivar servicios anteriormente deshabilitados.

No afirmar que ChirpStack ya fue probado en la Raspberry.

## 16. ARQUITECTURA HÍBRIDA CHIRPSTACK + AWS

Documentar como alternativa comercial:

- ChirpStack recibe y procesa LoRaWAN localmente.
- SAMEE-WATER conserva mediciones y reportes localmente.
- SIM7600G proporciona conectividad celular.
- AWS IoT Core convencional recibe información normalizada cuando existe Internet.
- Una futura cola de sincronización permite reenviar información pendiente.

Diferenciar:

AWS IoT Core for LoRaWAN como servidor LoRaWAN administrado.

AWS IoT Core convencional como plataforma de integración y sincronización IoT.

No considerar obligatorio utilizar ambos servicios simultáneamente.

No implementar todavía la sincronización AWS.

## 17. CONFIGURACIÓN DE CONECTIVIDAD

Mantener los requisitos establecidos por Jaime Pedraza:

- Access Point privado.
- IP objetivo: 192.168.5.169.
- Dashboard HTTP: puerto 8000.
- Administración HTTPS: puerto 8443.
- Sin publicación de la web en Internet.
- Internet mediante SIM7600G USB 4G.
- Soporte técnico PYP mediante conexión inversa autorizada.
- Ethernet para laboratorio y mantenimiento.
- Sin CDN ni dependencias externas del navegador.
- Sin modificación de la infraestructura de red actual.

No configurar todavía SIM7600G, hostapd, DHCP, rutas, firewall, ModemManager ni NetworkManager.

## 18. PREPARACIÓN PARA COMERCIALIZACIÓN

Documentar cómo podría evolucionar SAMEE-WATER para administrar múltiples instalaciones.

Evaluar:

- Identificación única de cada equipo.
- Identificación independiente de medidores.
- Configuración por instalación.
- Aislamiento entre clientes.
- Certificados individuales.
- Configuración privada por equipo.
- Aprovisionamiento reproducible.
- Actualizaciones controladas.
- Diagnóstico remoto autorizado.
- Monitoreo de conectividad.
- Versiones de software.
- Recuperación después de fallos.
- Protección de históricos.

No implementar todavía una plataforma multiempresa ni un portal centralizado.

No publicar los dashboards locales de clientes.

## 19. PRUEBAS NUEVAS

Agregar pruebas específicas para:

1. Ausencia de lorawan.yml.
2. Selección predeterminada TTN.
3. Configuración explícita TTN.
4. Reconocimiento de AWS como opción prevista.
5. Reconocimiento de ChirpStack como opción prevista.
6. Rechazo de proveedores desconocidos.
7. Rechazo de YAML inválido.
8. Rechazo seguro de proveedores no implementados.
9. Compatibilidad con mqtt.yml existente.
10. Validación del contrato común.
11. Conservación de campos opcionales.
12. Ausencia de secretos en plantillas.
13. Ausencia de conexiones externas durante las pruebas.
14. Regresión de las pruebas MQTT existentes.

Conservar las 75 pruebas anteriores.

Ejecutar las baterías completas por separado en:

- Python 3.10.6.
- Python 3.12.1.

Registrar el resultado real de cada batería.

## 20. DOCUMENTACIÓN

Crear:

docs/arquitectura_multiproveedor_lorawan.md

Actualizar:

- docs/arquitectura_conectividad.md.
- docs/fase02e2_administracion.md.
- docs/fase02e_personalizacion_diagnostico.md.
- docs/bitacora/bitacora_maestra.md.

Incluir:

- Arquitectura actual TTN.
- Arquitectura futura AWS.
- Arquitectura futura ChirpStack.
- Arquitectura híbrida.
- Plantilla YAML.
- Contrato común.
- Compatibilidad con versiones anteriores.
- Riesgos.
- Requisitos de hardware.
- Estrategia comercial.
- Plan de evaluación de proveedores.

Registrar claramente qué componentes están implementados y cuáles solamente están diseñados.

Mantener una única bitácora maestra acumulativa.

## 21. RESTRICCIONES OBLIGATORIAS

- No implementar FASE 03.
- No utilizar SQLite todavía.
- No modificar el receptor MQTT operativo.
- No modificar el decodificador Axioma.
- No modificar TTN.
- No instalar AWS IoT Core for LoRaWAN.
- No crear recursos en AWS.
- No instalar ChirpStack.
- No instalar PostgreSQL.
- No instalar Redis.
- No instalar Mosquitto.
- No modificar el firmware RAK5146.
- No modificar el packet forwarder.
- No modificar la cola LoRaWAN.
- No modificar las capturas originales.
- No configurar SIM7600G.
- No configurar el Access Point.
- No intervenir en Raspberry.
- No incorporar secretos al repositorio.
- No realizar commit.
- No realizar push.
- No desplegar.

## 22. FORMATO DE ENTREGA

Entregar dos resultados independientes.

### Resultado A — 02E.2

- Pruebas visuales ejecutadas.
- Evidencia de confianza TLS en Chrome.
- Matriz de permisos.
- Procedimiento de instalación.
- Procedimiento de reversión.
- Validaciones Linux pendientes.
- Dictamen del bloque 02E.2.

### Resultado B — Arquitectura multiproveedor

- Plantilla YAML implementada.
- Validaciones implementadas.
- Contrato común de proveedores.
- Compatibilidad con TTN.
- Estado real de AWS.
- Estado real de ChirpStack.
- Pruebas nuevas.
- Documentación.
- Limitaciones.
- Dictamen de preparación multiproveedor.

### Resultado general

- Pruebas Python 3.10.6.
- Pruebas Python 3.12.1.
- Archivos creados y modificados.
- Git status.
- Git diff --stat.
- Git diff --check.
- Actualización de bitácora maestra.

No confundir la preparación de la arquitectura multiproveedor con una integración AWS o ChirpStack funcional.

No declarar aprobada toda la FASE 02E.

Finalizar sin commit, push ni despliegue.

FIN DEL PROMPT.

### Estado y trabajo

Estado inicial feature/fase02-mqtt-ttn: 12 archivos modificados y 17 rutas nuevas sin seguimiento. Se revisaron instrucciones y documentos requeridos, git status, diff stat y diff check. Bloque A: no se logró establecer confianza temporal aislada en Chrome sin modificar el almacén persistente de Windows; no se ejecutaron visuales HTTPS ni se utilizaron flags que deshabiliten verificación TLS en esta ejecución. La excepción SPKI intentada en una ejecución anterior no se considera confianza. No se instalaron certificados de sistema, WSL, Docker, ni se accedió a Raspberry. El protocolo previo de instalación y reversión sigue parcial, no validado ni reproducible para todas las condiciones. 02E.2 NO APROBADO.

Bloque B: nuevos config/lorawan.example.yml, src/samee_water/config/lorawan.py, src/samee_water/ingestion/provider_contract.py, tests/test_lorawan_preparation.py y docs/arquitectura_multiproveedor_lorawan.md. Selector aislado, archivo ausente retorna TTN y mqtt.yml existente; archivo inválido falla; AWS y ChirpStack reconocidos y no implementados; contrato independiente. El receptor existente no lee el archivo ni se modificó, por tanto seleccionar AWS en YAML no cambia ni detiene el receptor actual: no afirmar migración ni rechazo operativo integrado.

Pruebas completas tras validar tamaño YAML: 79 OK Python 3.10.6 en 20,741 s y 79 OK Python 3.12.1 en 11,524 s, sin fallos ni omisiones. La adición posterior del protocolo de tipos no ejecuta I/O. Sin despliegue, commit o push. Validaciones POSIX y pruebas visuales pendientes.

Repetición final después de incorporar el protocolo: Python 3.10.6 79 OK en 18,909 s; Python 3.12.1 79 OK en 22,184 s; sin fallos ni omisiones.


## FASE 02E.3 ? 2026-12-18

### Prompt completo

# PROMPT CODEX — FASE 02E.3
## Diagnóstico avanzado de medidores LoRaWAN SAMEE-WATER

### 1. ROL

Actúa como arquitecto de software senior, desarrollador Python y especialista en LoRaWAN, IoT, FastAPI, análisis temporal, telemetría y sistemas industriales de medición de agua.

### 2. TAREA

Completar exclusivamente el bloque 02E.3: diagnóstico avanzado de medidores.

La implementación administrativa de 02E.2 permanece pendiente de verificaciones visuales y de laboratorio.

No intentar resolver nuevamente los problemas del almacén de confianza de Chrome ni instalar WSL o Docker durante esta ejecución.

El desarrollo de 02E.3 queda autorizado en paralelo, sin aprobar 02E.2.

### 3. REVISIÓN INICIAL

Leer completamente:

- AGENTS.md.
- prompt.md.
- codexrules.md.
- docs/bitacora/bitacora_maestra.md.
- docs/fase02e_personalizacion_diagnostico.md.
- docs/fase02e2_administracion.md.
- docs/arquitectura_conectividad.md.
- docs/arquitectura_multiproveedor_lorawan.md.

Trabajar exclusivamente en:

D:\promate\raspberry\SAMEE-WATER

Rama:

feature/fase02-mqtt-ttn

Preservar todos los cambios existentes.

La última ejecución reportó:

- 79 pruebas aprobadas en Python 3.10.6.
- 79 pruebas aprobadas en Python 3.12.1.
- Plantilla lorawan.example.yml.
- Validador config/lorawan.py.
- Contrato ingestion/provider_contract.py.
- Selector multiproveedor todavía no integrado al receptor operativo.
- Cambios sin commit ni push.

Ejecutar git status, git diff --stat y git diff --check.

Registrar este prompt íntegramente en la bitácora maestra acumulativa.

### 4. OBJETIVO FUNCIONAL

Completar la pestaña Diagnóstico de cada medidor, utilizando exclusivamente información realmente disponible en los mensajes recibidos.

Presentar:

- Estado de comunicación.
- Última recepción.
- Lectura acumulada.
- Nivel de batería.
- Alarmas.
- Señal LoRaWAN.
- Intervalos de transmisión.
- Próxima recepción estimada.
- Calidad temporal.
- Procedencia y antigüedad de los datos.

No inventar información inexistente.

### 5. EVIDENCIAS REALES

Utilizar como referencia las evidencias previamente registradas:

Paquete 1:

- Recepción local UTC: 2026-12-16T23:06:04.801130+00:00.
- Frame counter: 2.
- FPort: 100.
- Lectura acumulada: 341 litros.
- Lectura histórica: 341 litros.
- RSSI: -10 dBm.
- SNR: 12.8 dB.
- Payload: 47 bytes.
- Estado: 0x10.

Paquete 2:

- Recepción local UTC: 2026-12-17T07:06:06.244478+00:00.
- Frame counter: 3.
- FPort: 100.
- Lectura acumulada: 341 litros.
- Lectura histórica: 341 litros.
- RSSI: -9 dBm.
- SNR: 13.2 dB.
- Payload: 47 bytes.
- Estado: 0x10.

Ambos contienen 15 deltas históricos iguales a cero.

Intervalo observado entre recepciones: 8 horas y aproximadamente 1,44 segundos.

No afirmar que ocho horas es el intervalo configurado definitivamente.

### 6. NIVEL DE BATERÍA

Corregir la implementación parcial de batería.

Extraer de forma controlada:

uplink_message.last_battery_percentage

Cuando corresponda, interpretar el mensaje MQTT original almacenado dentro de las capturas existentes.

Realizar esta extracción únicamente en el proyector autorizado.

Campos:

- Porcentaje informado.
- Fecha original del reporte.
- Frame counter asociado.
- Procedencia.
- Antigüedad.
- Estado de disponibilidad.

El caso real presenta:

- Porcentaje: 96.837944.
- Frame counter: 2.
- Fecha original TTN: 2026-12-16T23:06:04.529233759Z.

Mostrar 96,84 %.

No utilizar como fecha del reporte la primera observación dentro de la ventana de capturas si existe la fecha original.

El paquete posterior repite la información de batería.

No actualizar artificialmente su fecha.

Si no existe fecha original, indicarlo claramente.

Validar porcentajes entre 0 y 100 y rechazar valores no numéricos, infinitos o inválidos.

No estimar autonomía restante sin información suficiente.

### 7. ALARMAS

Completar la visualización de alarmas.

Conservar los códigos técnicos originales y presentar descripciones en español.

- DRY_PIPE: tubería seca.
- LEAK: posible fuga.
- BURST: posible rotura de tubería.
- BACKFLOW: flujo inverso.
- FREEZE: riesgo de congelamiento.
- LOW_BATTERY: batería baja.
- PERMANENT_ERROR: error permanente.

Para el perfil LEGACY_TTN mostrar claramente:

«Interpretación provisional del perfil».

Conservar las advertencias:

- PROFILE_NOT_PHYSICALLY_VALIDATED.
- STATUS_MAPPING_CONFLICTS_WITH_AXIOMA_V2.

No afirmar que existe físicamente una alarma confirmada si el perfil no está validado.

Diferenciar:

- Sin alarmas reportadas.
- Alarmas interpretadas.
- Alarmas no disponibles.
- Estado desconocido.

No modificar el mapeo actual del decodificador.

### 8. DIAGNÓSTICO DE COMUNICACIONES

Mostrar:

- RSSI en dBm.
- SNR en dB.
- Frame counter.
- FPort.
- Longitud del payload.
- Última recepción.
- Tiempo transcurrido desde la última recepción.
- Proveedor de origen, cuando esté disponible.

Para las capturas actuales identificar TTN como proveedor de origen de manera compatible con su procedencia comprobada.

Cuando el dato no pueda determinarse, mostrar «No disponible».

No implementar conexiones AWS o ChirpStack.

No modificar el receptor operativo.

No exponer identificadores privados de sesión, tokens ni información innecesaria de la infraestructura.

### 9. INTERVALO DE TRANSMISIÓN

Implementar el cálculo de intervalos observados entre recepciones válidas de cada medidor.

Considerar:

- Identidad técnica.
- Sesiones LoRaWAN.
- Duplicados.
- Tramas fuera de orden.
- Cambios de sesión.
- Reinicio de frame counter.
- Fechas inválidas.
- Capturas incompletas.

No mezclar datos de diferentes medidores.

Mostrar:

- Último intervalo observado.
- Intervalo representativo, cuando exista evidencia suficiente.
- Número de intervalos analizados.
- Intervalo configurado, si está disponible.
- Diferencia entre intervalo observado y configurado.

Una única diferencia temporal deberá identificarse como observación preliminar.

No presentar un intervalo estimado como valor configurado.

### 10. PRÓXIMA RECEPCIÓN ESTIMADA

Calcular la próxima recepción únicamente cuando exista:

- Un intervalo configurado válido; o
- Evidencia observada suficiente según una política documentada.

Cuando solo exista un intervalo observado, se podrá mostrar una estimación preliminar expresamente identificada.

Si no existe información suficiente, mostrar «No disponible».

No generar una hora estimada artificialmente.

La fecha estimada debe actualizarse cuando llegue una nueva recepción válida.

### 11. ESTADO DE COMUNICACIÓN

Implementar una política configurable y documentada para determinar estados.

Considerar:

- Esperando primera medición.
- Recepción registrada.
- Comunicación dentro del intervalo esperado.
- Recepción atrasada.
- Sin comunicación según umbral configurado.
- Intervalo no confirmado.

No declarar un medidor fuera de servicio únicamente porque no ha transmitido durante un período arbitrario.

Diferenciar el estado del medidor del estado de la conexión MQTT.

Si MQTT está desconectado, no atribuir automáticamente la falta de nuevos paquetes a una falla del medidor.

La configuración de los criterios de diagnóstico debe ser independiente de los metadatos comerciales.

No incorporar credenciales ni modificar configuraciones privadas existentes.

### 12. CALIDAD TEMPORAL

Mostrar separadamente:

- Fecha informada por el medidor.
- Fecha de recepción del proveedor.
- Fecha de recepción local.
- Fecha informada por el gateway.
- Diferencia entre medidor y proveedor.
- Diferencia entre gateway y proveedor.
- Advertencias originales.

Evidencias:

Paquete 1:

- Medidor respecto a TTN: -571.737407195 segundos.
- Gateway respecto a TTN: +61.809592805 segundos.

Paquete 2:

- Medidor respecto a TTN: -572.177827807 segundos.
- Gateway respecto a TTN: +1073.421172193 segundos.

Presentar las diferencias en segundos y en minutos y segundos cuando corresponda.

Mantener los timestamps originales.

No sustituir el reloj del medidor por el reloj del gateway.

No corregir automáticamente las anomalías temporales.

Utilizar America/Bogota para la visualización.

Mantener UTC para almacenamiento y procesamiento.

### 13. PROYECCIÓN SEGURA

Ampliar meters.json exclusivamente con los campos necesarios para diagnóstico.

Preservar:

- Escritura atómica.
- Actualización cada 60 segundos.
- Vigencia de 180 segundos.
- Lectura acotada de las capturas.
- Límite de tamaño documentado.
- Acceso de solo lectura para samee-web.
- Aislamiento de credenciales y capturas originales.

Comprobar el comportamiento con diez medidores.

No incluir mensajes MQTT completos, payloads originales, tokens, secretos ni identificadores privados de sesión en la API pública.

### 14. PRESENTACIÓN VISUAL

Mejorar exclusivamente la pestaña Diagnóstico y los indicadores técnicos necesarios del dashboard.

Conservar la identidad visual PYP.

Mostrar de forma clara:

- Batería.
- Señal.
- Alarmas.
- Comunicación.
- Próxima recepción.
- Calidad temporal.
- Procedencia.

Usar recursos completamente locales.

No utilizar CDN.

No mostrar datos desconocidos como cero.

No deformar ni modificar el logo original.

### 15. PREPARACIÓN MULTIPROVEEDOR

Revisar el contrato común de uplinks implementado en:

src/samee_water/ingestion/provider_contract.py

Evitar introducir dependencias innecesarias del formato específico de TTN en el nuevo diagnóstico.

Cuando una funcionalidad dependa actualmente de TTN, documentar esta dependencia.

No modificar el receptor operativo ni integrar todavía el selector YAML.

No implementar adaptadores AWS o ChirpStack durante este bloque.

### 16. PRUEBAS OBLIGATORIAS

Conservar las 79 pruebas anteriores.

Agregar pruebas para:

1. Batería válida.
2. Batería inválida.
3. Batería ausente.
4. Reporte de batería repetido.
5. Conservación de la fecha original.
6. Alarmas provisionales.
7. Alarmas desconocidas.
8. Ausencia de alarmas.
9. RSSI y SNR válidos e inválidos.
10. Intervalos entre paquetes.
11. Duplicados.
12. Tramas fuera de orden.
13. Cambios de sesión.
14. Independencia de diez medidores.
15. Próxima recepción estimada.
16. Intervalo desconocido.
17. Estados configurables de comunicación.
18. Diferencias temporales.
19. Proyección sin secretos.
20. Compatibilidad con capturas anteriores.

Ejecutar las baterías completas por separado en:

- Python 3.10.6.
- Python 3.12.1.

Ejecutar node --check si se modifica JavaScript.

Realizar pruebas visuales del dashboard público HTTP cuando el entorno lo permita.

No intentar nuevamente configurar el almacén permanente de confianza de Windows.

No utilizar omisiones de seguridad para aprobar las pruebas administrativas HTTPS.

### 17. RESTRICCIONES

- No implementar FASE 03.
- No utilizar SQLite.
- No modificar el decodificador.
- No modificar el receptor MQTT.
- No modificar TTN.
- No instalar ChirpStack.
- No crear recursos AWS.
- No integrar todavía el selector multiproveedor con el receptor.
- No modificar capturas originales.
- No modificar firmware RAK5146.
- No modificar servicios LoRaWAN.
- No configurar SIM7600G.
- No configurar Access Point.
- No intervenir en la Raspberry.
- No realizar commit.
- No realizar push.
- No desplegar.

### 18. DOCUMENTACIÓN

Crear o actualizar:

docs/fase02e3_diagnostico.md

Actualizar:

- docs/fase02e_personalizacion_diagnostico.md.
- docs/arquitectura_multiproveedor_lorawan.md, cuando corresponda.
- docs/bitacora/bitacora_maestra.md.

Registrar las decisiones técnicas, pruebas, limitaciones y validaciones pendientes.

Mantener una única bitácora maestra acumulativa.

### 19. CRITERIOS DE ACEPTACIÓN

El bloque 02E.3 podrá aprobarse en desarrollo cuando:

- La batería conserve la fecha original.
- Las alarmas provisionales estén correctamente identificadas.
- Los indicadores de señal sean correctos.
- Los intervalos observados se calculen sin duplicados.
- Las estimaciones estén claramente diferenciadas.
- Los estados de comunicación utilicen criterios configurables.
- Las referencias temporales originales permanezcan intactas.
- La proyección no exponga secretos.
- Las pruebas existentes y nuevas estén aprobadas.
- Exista documentación reproducible.

No declarar aprobada toda la fase 02E.

### 20. FORMATO DE ENTREGA

Entregar:

1. Resumen ejecutivo.
2. Correcciones implementadas.
3. Batería.
4. Alarmas.
5. Comunicación.
6. Intervalos.
7. Próxima recepción estimada.
8. Calidad temporal.
9. Proyección segura.
10. Pruebas nuevas.
11. Resultados Python 3.10.6.
12. Resultados Python 3.12.1.
13. Evidencias visuales disponibles.
14. Archivos creados y modificados.
15. Limitaciones.
16. Validaciones Raspberry pendientes.
17. Actualización de bitácora maestra.
18. Git status.
19. Git diff --stat.
20. Git diff --check.
21. Dictamen del bloque 02E.3.

Implementar, probar y documentar.

Finalizar sin commit, push ni despliegue.

FIN DEL PROMPT.

### Resultados de ejecución

Estado inicial: rama feature/fase02-mqtt-ttn; 12 archivos modificados y cambios no seguidos preexistentes. Se consultaron AGENTS.md, prompt.md, codexrules.md, bitácora y documentación 02E, conectividad y multiproveedor; git status, git diff --stat y git diff --check.

Se agregó src/samee_water/web/diagnostics.py; proyector utiliza modo diagnóstico privado para extraer batería acotada. Fecha de recepción original TTN de primera observación se conserva con nanosegundos; no se afirma como fecha original de medición cuando no existe evidencia en el campo numérico. Se filtran datos sensibles, alarmas, timestamps y valores de señal; estados por entorno, intervalos con contador/sesión, estimación y presentación. El contrato multiproveedor no se conectó al receptor.

Prueba específica inicial falló en Python 3.10 al validar timestamp de nueve decimales; corregida truncando solo para validación y conservando cadena original; repetición OK. Se detectó y corrigió anclaje de estimación a un duplicado. Pruebas completas finales, por separado: Python 3.10.6 85 OK en 13,097 s y Python 3.12.1 85 OK en 14,072 s, sin fallos ni omisiones. node --check dashboard/js/app.js código 0; hash logo 15038971C06A40E3A6A5714C3E07BEADE298C48D777E14C81A154DFE75A839C1.

Chrome headless público HTTP con tests/visual_02e3_server.py, datos sintéticos y 1366 px, después del último cambio de interfaz: DOM contiene 96,84, DRY_PIPE, advertencia y encabezado; screenshot docs/evidencias_02e3/diagnostico-sintetico.png. Servidor sintético detenido. No se comprobaron otras resoluciones ni se probaron capturas reales, POSIX o Raspberry.

Pendiente determinar fecha original verificable de batería a partir de evidencia estructurada; la fecha del primer paquete observado no prueba que no hubiera reporte anterior. La configuración de intervalo es global, no por medidor, y debe configurarse solo con evidencia. Persisten validaciones reales de rotación, permisos y rendimiento. 02E.2 no aprobado. Dictamen 02E.3 NO APROBADO por fecha original no verificable y validaciones pendientes; no commit, push ni despliegue.

## Ejecución FASE 02E.4 - 2026-12-18

### Prompt íntegro autorizado


# SAMEE-WATER — FASE 02E.4

## 1. ROL

Actúa como arquitecto senior de software IoT, especialista en Python, Raspberry Pi, LoRaWAN, TTN, AWS, FastAPI, ciberseguridad, Linux y aseguramiento de calidad.

## 2. OBJETIVO

Consolidar las funcionalidades desarrolladas en FASE 02E, corregir los pendientes del diagnóstico de batería y preparar una candidata integrada para validación controlada en Raspberry Pi 4 de 2 GB.

No iniciar FASE 03.

## 3. DOCUMENTOS OBLIGATORIOS

Leer íntegramente:

- AGENTS.md
- prompt.md
- codexrules.md
- docs/arquitectura.md
- docs/arquitectura_conectividad.md
- docs/arquitectura_multiproveedor_lorawan.md
- docs/requisitos_dashboard.md
- docs/fase02e_personalizacion_diagnostico.md
- docs/fase02e2_administracion.md
- docs/fase02e3_diagnostico.md
- docs/bitacora/bitacora_maestra.md

Repositorio oficial:

D:\promate\raspberry\SAMEE-WATER

Rama:

feature/fase02-mqtt-ttn

## 4. CORRECCIÓN DEL DIAGNÓSTICO DE BATERÍA

Inspeccionar la estructura original del fixture TTN, las capturas autorizadas disponibles y el esquema generado por el receptor.

TTN puede suministrar:

```json
"last_battery_percentage": {
    "value": 96.837944,
    "received_at": "2026-11-26T21:11:41.892025417Z"
}
```

Diferenciar:

- Porcentaje de batería.
- Fecha reportada por TTN para la batería.
- Primera observación disponible localmente.
- Fecha del último uplink.
- Fecha de medición física, cuando exista evidencia suficiente.

No renovar la fecha de batería simplemente porque llega otro uplink con el mismo porcentaje.

Si la captura conserva el campo estructurado received_at, utilizarlo y conservar su precisión original.

Si no está disponible, mostrar la primera observación y su limitación.

No deducir que un porcentaje repetido representa una nueva medición de batería.

Comprobar el caso real comunicado:

- Frame 2.
- Batería: 96,837944 %.
- Fecha reportada: 2026-12-16T23:06:04.529233759Z.

No confundir este reporte con el registro anterior del fixture de noviembre.

Si el receptor actual no conserva la información necesaria, documentar el cambio mínimo propuesto y solicitar autorización antes de modificarlo.

## 5. CONFIGURACIÓN INDEPENDIENTE POR MEDIDOR

Preparar parámetros opcionales individuales para:

- Intervalo esperado de transmisión.
- Tolerancia de comunicación.
- Umbral de batería baja.
- Umbrales de diagnóstico RSSI y SNR.
- Habilitación de alarmas operativas.
- Perfil de decodificación.

Mantener compatibilidad con las configuraciones existentes.

Si no existe un intervalo confirmado, utilizar el estado recepción registrada, sin declarar automáticamente un fallo.

Los umbrales de diagnóstico no deben modificar las alarmas originales del fabricante.

## 6. ARQUITECTURA COMERCIAL MULTIPROVEEDOR

Conservar la preparación YAML para:

- TTN.
- AWS IoT Core for LoRaWAN.
- ChirpStack.
- Arquitectura híbrida.

TTN debe continuar siendo el proveedor operativo.

No conectar todavía los nuevos adaptadores al receptor.

No instalar AWS ni ChirpStack.

Documentar claramente qué componentes están implementados y cuáles son únicamente preparaciones de arquitectura.

## 7. DASHBOARD LOCAL

Verificar:

- Logo corporativo PYP.
- Presentación responsive.
- Una tarjeta por cada medidor habilitado.
- Capacidad de cero a diez medidores.
- Personalización independiente.
- Fechas en America/Bogota.
- Consumo en litros y metros cúbicos.
- Diagnóstico avanzado.
- Configuración comercial.
- Vista preliminar de liquidación.
- Estados sin datos y datos desactualizados.

Mantener un diseño corporativo original, con organización funcional inspirada en los recibos de servicios públicos.

No presentar liquidaciones preliminares como facturas oficiales.

No utilizar recursos web externos, CDN ni fuentes que requieran Internet.

## 8. ARQUITECTURA DE CONECTIVIDAD DEFINITIVA

La configuración comercial prevista será:

Access Point local:

- Dirección IP: 192.168.5.169.
- Acceso local al dashboard y reportes.
- Funcionamiento sin Internet.
- Sin acceso a configuraciones privadas.
- Sin compartir Internet por defecto.

Conectividad celular:

- Módem USB SIM7600G 4G.
- ModemManager.
- NetworkManager.
- Conexiones salientes hacia el proveedor LoRaWAN y servicios autorizados de PYP.

Soporte remoto:

- Túnel SSH inverso autenticado.
- Exclusivo para personal autorizado de PYP.
- Sin publicación directa del dashboard en Internet.
- Sin exposición pública de los servicios administrativos.

Ethernet:

- Uso de laboratorio o red local autorizada.
- No asumir disponibilidad de Internet.

No aplicar cambios de red en esta fase.

La conexión física del módem se realizará posteriormente por el administrador.

## 9. SEGURIDAD

Conservar:

- Separación de servicios.
- Usuario web sin privilegios administrativos.
- Proyección mínima de datos.
- Credenciales fuera de Git.
- HTTPS para administración web.
- Control de sesiones y CSRF.
- Registro de identidades autorizadas.
- Auditoría persistente de cambios.
- Configuración privada de tarifas.
- Acceso exclusivo de PYP a los parámetros económicos.

No debilitar los controles de seguridad para aprobar pruebas visuales.

## 10. PREPARACIÓN DEL DESPLIEGUE

Crear un procedimiento reproducible que contemple:

1. Inventario de servicios existentes.
2. Respaldo del estado anterior.
3. Verificación de hash Git.
4. Entornos virtuales independientes.
5. Validación de usuarios y grupos.
6. Validación de permisos POSIX.
7. Validación de unidades systemd.
8. Conservación de los drop-ins existentes.
9. Actualización controlada de los componentes web.
10. Validación de la API y del dashboard.
11. Comprobación de continuidad MQTT.
12. Reversión a la versión anterior.

No modificar ni reiniciar los servicios protegidos:

- ttn-gateway.service
- lorawan-queue.service
- samee-water.service

La actualización de la web no debe interrumpir la recepción de los medidores.

## 11. PRUEBAS OBLIGATORIAS

Mantener las 85 pruebas de regresión existentes y agregar las necesarias.

Verificar:

- Batería con fecha TTN estructurada.
- Batería repetida.
- Batería sin fecha disponible.
- Cambio de reporte sin cambio de porcentaje.
- Intervalos independientes por medidor.
- Duplicados y cambios de sesión.
- Configuración de cero, uno, dos, cinco y diez medidores.
- Persistencia de personalización.
- Autenticación administrativa.
- Protección de datos privados.
- Funcionamiento web sin conexiones externas.
- Integridad del logo.
- Sintaxis JavaScript.
- Compatibilidad Python 3.10 y 3.12.

Python 3.11, permisos POSIX, systemd y rendimiento deberán validarse en Raspberry si no existe un entorno Linux disponible en desarrollo.

No repetir indefinidamente pruebas bloqueadas por WSL o Docker.

Registrar los bloqueos reales.

## 12. RESTRICCIONES

- No implementar SQLite todavía.
- No implementar el motor definitivo de liquidación.
- No modificar RAK5146.
- No modificar lorawan_queue.
- No modificar TTN.
- No enviar downlinks.
- No modificar el decoder validado.
- No desplegar en Raspberry.
- No realizar commit.
- No realizar push.
- No integrar en main.
- No iniciar FASE 03.
- No inventar evidencias.

## 13. BITÁCORA MAESTRA

Actualizar exclusivamente la bitácora maestra acumulativa existente como registro de ejecución.

Incluir:

- Prompt completo.
- Cambios realizados.
- Comandos ejecutados.
- Resultados reales.
- Pruebas aprobadas y fallidas.
- Riesgos.
- Pendientes.
- Archivos modificados.
- Estado Git.
- Procedimiento propuesto de instalación y reversión.

## 14. FORMATO DE ENTREGA

1. Diagnóstico inicial.
2. Corrección de batería.
3. Configuración individual.
4. Validación del dashboard.
5. Seguridad.
6. Arquitectura multiproveedor.
7. Resultados de pruebas.
8. Procedimiento de despliegue.
9. Procedimiento de reversión.
10. Estado Git.
11. Riesgos y pendientes.
12. Dictamen de candidata.

Diferenciar entre:

- Aprobada en desarrollo.
- Candidata para validación de laboratorio.
- Aprobada en Raspberry.
- Aprobada para producción.

Detenerse antes de commit, push o despliegue.


### Resultado y comandos observados

Se leyeron los documentos obligatorios y se inspeccionaron receptor, fixture, proyección, dashboard, configuración, pruebas y estado Git mediante Get-Content, rg y git status. No se localizaron JSONL en el árbol y el fixture no contiene batería. El receptor conserva MQTT original codificado en las lecturas; no se cambió receptor ni decoder. El caso frame 2 se probó sintéticamente, sin captura física verificada.

Cambios de esta fase: src/samee_water/web/diagnostics.py, data_provider.py, projection.py; src/samee_water/config/diagnostics.py; config/diagnostico.example.yml; dashboard/js/app.js; tests/test_phase02e4.py; docs/fase02e3_diagnostico.md; docs/fase02e4_consolidacion.md y esta bitácora. Se preservaron los cambios anteriores no confirmados. Se agregó lectura de batería estructurada y ajustes diagnósticos privados independientes. La habilitación de alarmas es preparación, no filtro de alarmas originales.

Comandos: $env:PYTHONPATH='src'; .\.venv310\Scripts\python.exe -m unittest discover -s tests y equivalente .venv (Python 3.12). Primera ejecución: 90 pruebas aprobadas en cada versión. Tras añadir prueba de integración: 91 pruebas aprobadas en Python 3.10 (24.222 s) y 91 en 3.12 (24.718 s). node --check dashboard/js/app.js aprobado; Get-FileHash -Algorithm SHA256 dashboard/img/logo_pyp.png: 15038971C06A40E3A6A5714C3E07BEADE298C48D777E14C81A154DFE75A839C1. git diff --check salió 0 con advertencias de conversión LF/CRLF. Un primer intento de editar JavaScript mediante Python por tubería falló con AssertionError por codificación de la consola; no modificó el archivo y se repitió exitosamente usando escapes Unicode.

No se validaron Python 3.11, systemd, POSIX, rendimiento, hardware ni confianza visual TLS de administración. Los resultados de pruebas y evidencia visual previa son de desarrollo; no demuestran funcionamiento físico. La arquitectura AP, celular y túnel, AWS, ChirpStack e híbrido son preparaciones sin despliegue. Sin aprobación Raspberry ni producción. No se hizo commit, push, despliegue ni cambios de red. Candidata de desarrollo con observaciones para validación controlada, no aprobación de campo.

### Procedimiento propuesto de instalación y reversión



1. Sin actuar sobre servicios protegidos, inventariar versiones, `systemctl status`, unidades y drop-ins de servicios web y recepción; registrar hash Git y estado local, usuarios, grupos, entornos y permisos. No mostrar secretos en el inventario.
2. Respaldar fuera de la ruta de actualización el código web anterior, configuración privada, metadatos, identidades, unidades y drop-ins; verificar integridad, confidencialidad y capacidad de restauración. Mantener el entorno Python previo independiente.
3. Con autorización posterior y revisión de cambios, actualizar exclusivamente código web a un hash revisado; verificar hash y conservar drop-ins. Preparar un entorno virtual independiente con dependencias fijadas, usuarios y grupos previstos, acceso mínimo POSIX y lectura privada exclusiva del proyector. Validar unidades con `systemd-analyze verify` antes de activarlas.
4. Reiniciar solo los servicios web y de proyección expresamente autorizados. No modificar ni reiniciar `ttn-gateway.service`, `lorawan-queue.service` ni `samee-water.service`. Verificar continuamente recepción MQTT por las señales disponibles, API, panel local, TLS y permisos de administración, sin exponer datos privados.
5. Si falla cualquier validación, restaurar código web, entorno, unidades y configuración desde respaldos verificados; conservar los drop-ins, validar de nuevo unidades y permisos, reiniciar solo los servicios web autorizados y comprobar API, panel y continuidad MQTT. El hash previo permite identificar la versión restaurada; no utilizar comandos destructivos sobre capturas o configuraciones.

El procedimiento es una propuesta sin ejecución ni ensayo de reversión. Python 3.11, POSIX, systemd, rendimiento y funcionamiento real en Raspberry siguen pendientes. La validación visual de confianza TLS administrativa de 02E.2 sigue pendiente; no debilitar HTTPS para resolverla. No hay aprobación de Raspberry ni de producción.


### Estado Git observado al cierre

```text
## feature/fase02-mqtt-ttn...origin/feature/fase02-mqtt-ttn
 M dashboard/css/style.css
 M dashboard/js/app.js
 M docs/bitacora/bitacora_maestra.md
 M docs/fase02d_web.md
 M docs/instalacion_raspberry.md
 M src/samee_water/web/app.py
 M src/samee_water/web/data_provider.py
 M src/samee_water/web/projection.py
 M systemd/samee-water-projection.service
 M systemd/samee-water-web.service
 M tests/test_mqtt_phase02.py
 M tests/test_web_phase02d.py
?? config/diagnostico.example.yml
?? config/lorawan.example.yml
?? dashboard/admin/
?? docs/arquitectura_conectividad.md
?? docs/arquitectura_multiproveedor_lorawan.md
?? docs/evidencias_02e1/
?? docs/evidencias_02e3/
?? docs/fase02e2_administracion.md
?? docs/fase02e3_diagnostico.md
?? docs/fase02e4_consolidacion.md
?? docs/fase02e_personalizacion_diagnostico.md
?? src/samee_water/config/diagnostics.py
?? src/samee_water/config/lorawan.py
?? src/samee_water/ingestion/provider_contract.py
?? src/samee_water/web/admin.py
?? src/samee_water/web/admin_app.py
?? src/samee_water/web/admin_credentials.py
?? src/samee_water/web/diagnostics.py
?? src/samee_water/web/identity_registry.py
?? systemd/samee-water-admin.service
?? tests/test_admin_tls_02e2.py
?? tests/test_identity_02e2.py
?? tests/test_lorawan_preparation.py
?? tests/test_phase02e.py
?? tests/test_phase02e2.py
?? tests/test_phase02e3.py
?? tests/test_phase02e4.py
?? tests/visual_02e1_server.py
?? tests/visual_02e2_chrome.js
?? tests/visual_02e2_fixture.py
?? tests/visual_02e3_server.py
```

## Cierre y publicación FASE 02E - 2026-12-18

### Prompt completo


# SAMEE-WATER — CIERRE Y PUBLICACIÓN FASE 02E

## ROL

Actúa como arquitecto senior de software IoT, especialista en Git, Linux, Raspberry Pi, FastAPI, LoRaWAN, MQTT y aseguramiento de calidad.

## OBJETIVO

Consolidar, auditar y publicar los cambios acumulados de las fases 02E, 02E.1, 02E.2, 02E.3 y 02E.4 como candidata integrada para validación controlada en Raspberry.

La publicación no constituye aprobación para producción.

## 1. DOCUMENTACIÓN OBLIGATORIA

Leer:

- AGENTS.md
- prompt.md
- codexrules.md
- docs/arquitectura.md
- docs/arquitectura_conectividad.md
- docs/arquitectura_multiproveedor_lorawan.md
- docs/fase02e_personalizacion_diagnostico.md
- docs/fase02e2_administracion.md
- docs/fase02e3_diagnostico.md
- docs/fase02e4_consolidacion.md
- docs/bitacora/bitacora_maestra.md

Repositorio:

D:\promate\raspberry\SAMEE-WATER

Rama autorizada:

feature/fase02-mqtt-ttn

Remoto:

https://github.com/pyptec/SAMEE-WATER.git

## 2. AUDITORÍA PREVIA

Ejecutar y revisar:

- git status --short
- git branch --show-current
- git remote -v
- git log -5 --oneline
- git diff --stat
- git diff --check
- git ls-remote --heads origin

Identificar todos los archivos modificados y nuevos.

Revisar los cambios acumulados desde la versión actualmente desplegada en Raspberry.

No sobrescribir cambios existentes.

## 3. SEGURIDAD

Verificar antes de preparar el commit que no se incluyan:

- API Key TTN.
- Credenciales AWS.
- Tokens GitHub.
- Contraseñas administrativas.
- Certificados privados.
- Claves SSH.
- Archivos credentials.env.
- YAML privados.
- Tarifas reales.
- Capturas reales.
- Bases de datos.
- Entornos virtuales.
- Datos personales de usuarios reales.

Revisar el contenido preparado para publicación y comprobar las exclusiones de Git.

## 4. PRUEBAS DE REGRESIÓN

Ejecutar las 91 pruebas existentes, como mínimo, de manera independiente en Python 3.10 y Python 3.12.

Verificar:

- Decodificación Axioma.
- Recepción MQTT mediante pruebas offline.
- Dashboard dinámico.
- Personalización de medidores.
- Administración segura.
- Auditoría de cambios.
- Diagnóstico individual.
- Reportes de batería.
- Configuración multiproveedor.
- Proyección de datos.
- Integridad del logo.
- Sintaxis JavaScript.
- Compatibilidad con configuraciones anteriores.

No publicar si existen regresiones, fallos nuevos o exposición de información privada.

## 5. INTEGRIDAD DEL LOGO

Verificar:

dashboard/img/logo_pyp.png

SHA-256 esperado:

15038971C06A40E3A6A5714C3E07BEADE298C48D777E14C81A154DFE75A839C1

No modificar la imagen original.

## 6. VALIDACIÓN DEL PROCEDIMIENTO DE DESPLIEGUE

Preparar comandos exactos para la Raspberry existente:

/home/pi/SAMEE-WATER

El procedimiento debe contemplar:

- Diagnóstico previo de servicios.
- Identificación del commit instalado.
- Conservación de configuraciones privadas.
- Respaldo de unidades y drop-ins.
- Respaldo de metadatos comerciales.
- Actualización Git mediante fast-forward.
- Actualización del entorno .venv-web.
- Ejecución de pruebas en Python 3.11.
- Verificación de permisos POSIX.
- Validación de systemd.
- Actualización del proyector.
- Actualización del dashboard.
- Configuración administrativa segura.
- Validación HTTPS.
- Comprobación del medidor real.
- Procedimiento completo de reversión.

Conservar el acceso web local de laboratorio que actualmente funciona en:

http://10.195.6.105:8000/

Documentar el futuro acceso mediante:

http://192.168.5.169:8000/

No cambiar todavía la infraestructura de red.

## 7. SERVICIOS PROTEGIDOS

No modificar, detener ni reiniciar:

- ttn-gateway.service
- lorawan-queue.service
- samee-water.service

La recepción de uplinks debe continuar durante la actualización del dashboard.

No modificar TTN, RAK5146 ni el decoder operativo.

## 8. ARQUITECTURA DE CONECTIVIDAD

Mantener los siguientes requisitos permanentes:

- Dashboard local mediante Access Point.
- IP prevista 192.168.5.169.
- Funcionamiento de reportes sin Internet.
- Sin exposición pública del dashboard.
- Internet futuro mediante SIM7600G 4G.
- Soporte remoto mediante túnel SSH inverso autenticado.
- TTN como proveedor actualmente operativo.
- AWS y ChirpStack preparados para integración posterior mediante YAML.

No instalar ni configurar todavía el módem.

## 9. PUBLICACIÓN AUTORIZADA

Si las pruebas y auditorías son satisfactorias, autorizo explícitamente:

- Preparar los archivos correspondientes a FASE 02E.
- Realizar commit.
- Realizar push exclusivamente a feature/fase02-mqtt-ttn.
- Actualizar y publicar la bitácora maestra.
- Verificar la coincidencia del hash local y remoto.

No utilizar force push.

No integrar en main.

No crear una rama nueva.

No desplegar automáticamente en Raspberry.

Si el remoto contiene cambios inesperados, detenerse y reportarlos.

## 10. BITÁCORA MAESTRA

Registrar:

- Prompt completo.
- Auditoría.
- Pruebas ejecutadas.
- Archivos publicados.
- Hash anterior.
- Hash de implementación.
- Hash final publicado.
- Pendientes de validación.
- Procedimiento de instalación.
- Procedimiento de reversión.

No crear bitácoras paralelas.

## 11. FORMATO DE ENTREGA

1. Diagnóstico inicial.
2. Auditoría de seguridad.
3. Archivos publicados.
4. Resultados de pruebas.
5. Integridad del logo.
6. Estado de Git.
7. Hash final remoto.
8. Comandos exactos para actualizar la Raspberry.
9. Comandos de validación y reversión.
10. Riesgos y pendientes.
11. Dictamen.

Dictamen esperado, únicamente si se cumplen los criterios:

FASE 02E — CANDIDATA PUBLICADA PARA VALIDACIÓN CONTROLADA EN LABORATORIO.

No declarar aprobación definitiva de 02E.2 ni de producción sin las evidencias correspondientes.

No iniciar FASE 03.


### Auditoría y resultados reales

Rama feature/fase02-mqtt-ttn; remoto https://github.com/pyptec/SAMEE-WATER.git; hash previo local y remoto 170051fae83bad0972f1030bcd243586818146d0, verificado con git rev-parse HEAD y git ls-remote --heads origin. Revisados git status --short --branch, git branch --show-current, git remote -v, git log -5 --oneline, git diff --stat y git diff --check; último sin errores y con advertencias LF/CRLF. Los cambios acumulados del árbol previo se conservan. La versión actualmente instalada en Raspberry no pudo verificarse directamente desde este PC; la bitácora contiene referencias históricas informadas por el administrador. No se presume que HEAD sea el hash instalado.

Auditoría: git check-ignore comprobó exclusiones de .venv, .venv310, config/private, tarifas.yml, capturas JSONL, .env y sqlite. Búsqueda de patrones TTN NNSXS, AWS AKIA, tokens GitHub y PEM privado en archivos de texto candidatos no encontró coincidencias. Las evidencias visuales son sintéticas según scripts y bitácora; se inspeccionaron dos imágenes. Esto no demuestra ausencia absoluta de secretos ni datos personales. No se añaden capturas reales, claves, credenciales, bases o entornos virtuales.

Comandos de prueba: $env:PYTHONPATH='src'; .\.venv310\Scripts\python.exe -m unittest discover -s tests y equivalente .venv. Resultados: Python 3.10, 91 pruebas en 20.233 s, OK; Python 3.12, 91 pruebas en 24.258 s, OK. node --check dashboard/js/app.js y dashboard/admin/app.js sin errores. Get-FileHash -Algorithm SHA256 dashboard/img/logo_pyp.png: 15038971C06A40E3A6A5714C3E07BEADE298C48D777E14C81A154DFE75A839C1. No hubo despliegue, cambio de red ni reinicio de servicios.

Se preparó docs/fase02e_actualizacion_laboratorio.md con comandos y puntos de detención para inventario, backup, fast-forward, venv, pruebas, unidades, TLS, continuidad y reversión. El reemplazo concreto de unidades depende de los drop-ins reales y la matriz POSIX no está validada; no se presentan como un despliegue ejecutable universal aprobado. Python 3.11, Raspberry, rendimiento, configuración administrativa, confianza TLS visual y procedimiento real siguen pendientes. 02E.2 no está aprobada.

Estado Git anterior a preparación:

```text
## feature/fase02-mqtt-ttn...origin/feature/fase02-mqtt-ttn
 M dashboard/css/style.css
 M dashboard/js/app.js
 M docs/bitacora/bitacora_maestra.md
 M docs/fase02d_web.md
 M docs/instalacion_raspberry.md
 M src/samee_water/web/app.py
 M src/samee_water/web/data_provider.py
 M src/samee_water/web/projection.py
 M systemd/samee-water-projection.service
 M systemd/samee-water-web.service
 M tests/test_mqtt_phase02.py
 M tests/test_web_phase02d.py
?? config/diagnostico.example.yml
?? config/lorawan.example.yml
?? dashboard/admin/
?? docs/arquitectura_conectividad.md
?? docs/arquitectura_multiproveedor_lorawan.md
?? docs/evidencias_02e1/
?? docs/evidencias_02e3/
?? docs/fase02e2_administracion.md
?? docs/fase02e3_diagnostico.md
?? docs/fase02e4_consolidacion.md
?? docs/fase02e_actualizacion_laboratorio.md
?? docs/fase02e_personalizacion_diagnostico.md
?? src/samee_water/config/diagnostics.py
?? src/samee_water/config/lorawan.py
?? src/samee_water/ingestion/provider_contract.py
?? src/samee_water/web/admin.py
?? src/samee_water/web/admin_app.py
?? src/samee_water/web/admin_credentials.py
?? src/samee_water/web/diagnostics.py
?? src/samee_water/web/identity_registry.py
?? systemd/samee-water-admin.service
?? tests/test_admin_tls_02e2.py
?? tests/test_identity_02e2.py
?? tests/test_lorawan_preparation.py
?? tests/test_phase02e.py
?? tests/test_phase02e2.py
?? tests/test_phase02e3.py
?? tests/test_phase02e4.py
?? tests/visual_02e1_server.py
?? tests/visual_02e2_chrome.js
?? tests/visual_02e2_fixture.py
?? tests/visual_02e3_server.py
```

La referencia del hash final del commit que incluye esta bitácora se obtiene con git rev-parse HEAD y git ls-remote tras publicar; un commit no puede incluir su propio hash sin alterar su contenido.

### Preparación y bloqueo de publicación

`git add` inicialmente falló por acceso denegado a `.git/index.lock`; se prepararon con permisos ampliados 51 archivos explícitos. `git diff --cached --check` terminó sin errores y un análisis de nombres y patrones sobre los 51 blobs preparados no señaló coincidencias. `git commit -m "feat: consolidate phase 02e laboratory candidate"` creó el commit de implementación `1da2751aef770519b175ffafe1a577e6e5d85856`. Antes de publicar, `git ls-remote --heads origin refs/heads/feature/fase02-mqtt-ttn` seguía mostrando `170051fae83bad0972f1030bcd243586818146d0`.

La solicitud de `git push origin feature/fase02-mqtt-ttn` con permisos ampliados fue rechazada por la revisión automática: consideró no verificadas en contenido confiable la propiedad, privacidad y autorización específica del remoto y afirmó que la autorización solo aparecía en mensajes del agente. El prompt íntegro registrado arriba contiene una autorización explícita del usuario, pero el rechazo impide ejecutar el push por otra vía. No se publicó el commit y queda pendiente la aprobación o resolución del bloqueo. La candidata no está publicada; no se debe emitir el dictamen de publicación.
