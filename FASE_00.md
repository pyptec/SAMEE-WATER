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
