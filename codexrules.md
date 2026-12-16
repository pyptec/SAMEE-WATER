# Reglas obligatorias

- Desarrollo Windows/VS Code; Python compatible con Raspberry Pi OS ARM y Python 3.11 como objetivo inicial, verificar entorno real antes de desplegar.
- No modificar `/opt/ttn-gateway`, packet forwarder, configuración TTN ni servicios existentes.
- No incluir secretos, claves MQTT, tokens, bases de datos reales o entornos virtuales en Git. Usar variables de entorno y `.env.example` sin credenciales.
- Guardar volúmenes como litros enteros, tiempos UTC; presentar America/Bogota. Intervalos [inicio, fin), con lecturas de frontera explícitas.
- Conservar payload original, versión del decoder, timestamps de medidor, TTN y gateway. Identificar medidores por DevEUI normalizado y sesión/contador para deduplicación; detectar conflictos, no sobrescribir silenciosamente.
- No reconstruir deltas sin intervalo, orden y semántica validados. No confundir falta de datos con cero. Identificar lecturas directas, reconstruidas, estimadas y faltantes. No emitir liquidación definitiva con fronteras insuficientes, reloj no confiable o reinicio de contador sin resolver.
- Tarifas configurables con vigencia; cálculos monetarios Decimal, política de redondeo explícita. Documentos internos, no facturas oficiales EAAB ni tributarias por defecto. Mantener snapshots de tarifas, lecturas y liquidaciones; impedir duplicados de períodos emitidos.
- Pruebas reproducibles por fase, separar fixtures reales de datos sintéticos. Nunca inventar pruebas, tiempos, cobertura ni resultados. Registrar comandos y salidas reales.
- SQLite WAL, transacciones, migraciones, índices y respaldo consistente; no copiar una base activa sin mecanismo seguro.
- Desarrollo, commit y push exclusivamente desde PC, bajo autorización. Raspberry solo pull para código. No force push ni cambios destructivos.
- Al terminar cada fase, actualizar la bitácora maestra con prompt completo, evidencias, archivos y pendientes, y detenerse.

## Requisitos permanentes de tarifas privadas

Las tarifas reales se administrarán exclusivamente mediante YAML privado fuera de Git; ubicación propuesta de producción: `/etc/samee-water/tarifas.yml`. Solo PYP tendrá autorización de escritura y el servicio de liquidación tendrá permisos restringidos de lectura; los clientes no podrán modificarlas. Cada medidor tendrá asignación independiente y cada tarifa fechas de vigencia. Cada liquidación conservará una copia inmutable de las tarifas aplicadas. No emitir liquidaciones definitivas si faltan tarifas o lecturas suficientes; la ausencia de datos nunca equivale a consumo cero. Estos son requisitos, aún no implementados.
