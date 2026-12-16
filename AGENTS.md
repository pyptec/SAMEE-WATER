# SAMEE-WATER — instrucciones para agentes

Antes de trabajar, leer `prompt.md`, `codexrules.md` y `docs/bitacora/bitacora_maestra.md`. Ejecutar únicamente la fase autorizada. Registrar el prompt íntegro, comandos, resultados observados, archivos modificados, pruebas y pendientes en la bitácora. Nunca inventar resultados. No modificar el software RAK ni efectuar despliegues, commits o push sin autorización. Desarrollo en PC; Raspberry únicamente pull para actualizar código.

## Requisitos permanentes de tarifas privadas

Las tarifas reales se administrarán exclusivamente mediante YAML privado fuera de Git; ubicación propuesta de producción: `/etc/samee-water/tarifas.yml`. Solo PYP tendrá autorización de escritura y el servicio de liquidación tendrá permisos restringidos de lectura; los clientes no podrán modificarlas. Cada medidor tendrá asignación independiente y cada tarifa fechas de vigencia. Cada liquidación conservará una copia inmutable de las tarifas aplicadas. No emitir liquidaciones definitivas si faltan tarifas o lecturas suficientes; la ausencia de datos nunca equivale a consumo cero. Estos son requisitos, aún no implementados.
