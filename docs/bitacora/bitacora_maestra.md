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
