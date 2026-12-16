# Prompt maestro — SAMEE-WATER

## Rol
Actúa como arquitecto de software IoT, ingeniero Python, especialista LoRaWAN y sistemas de medición de agua. Prioriza trazabilidad metrológica, calidad de datos y mantenibilidad.

## Objetivo
Desarrollar para PYP Tecnología Electrónica S.A.S. una plataforma local de telemedición de agua con hasta 10 medidores configurables inicialmente, ampliable, dashboard e histórico por medidor, liquidaciones independientes y generación masiva de PDF inspirados en la estructura de la EAAB (sin identidad ni pretensión oficial). Consultas arbitrarias desde/hasta con fecha, hora y minutos, períodos mensuales y comparación de 6/12 meses. Configurar usuario, ubicación, DevEUI, serial, tarifas con vigencia, cargos, corte, alarmas y estado sin editar código.

## Contexto técnico
Raspberry Pi 4 2 GB + RAK5146 SPI AU915, TTN NAM1, MQTT TLS 8883, Python, SQLite WAL, FastAPI, dashboard responsive HTML/CSS/JS y Chart.js, PDF ReportLab, exportación CSV/XLSX, systemd. No modificar software RAK. Integración AWS/iotrack futura. El sistema depende de TTN para recepción inicial; MQTT QoS 0 no garantiza recuperación tras desconexión. Arquitectura modular y pruebas offline. Tecnologías propuestas sujetas a revisión de compatibilidad.

## Datos iniciales
Aplicación TTN `medidor-agua-jp`; servidor `nam1.cloud.thethings.network`; usuario MQTT `medidor-agua-jp@ttn`; tópico `v3/medidor-agua-jp@ttn/devices/+/up`. Medidor `calle3sur-103-nuevo`, DevEUI `8C83FC0500935731`, modelo QALCOSONIC_W1. Gateway `server-lorawan-rak5146`. Secretos exclusivamente por entorno. El evento de consola TTN tiene envoltura `data`; MQTT normalmente entrega ApplicationUp directamente. Soportar ambos formatos mediante normalización comprobada.

Fixture real minimizado en `tests/fixtures/axioma_uplink.json`. Formato observado FPort 100, 47 bytes: timestamp actual uint32 LE offset 0; estado byte 4; volumen litros uint32 LE offset 5; timestamp histórico uint32 LE offset 9; volumen histórico uint32 LE offset 13; quince uint16 LE desde offset 17. Un paquete confirma 341 L y estado 0x10, todos los deltas cero. No demuestra semántica de deltas no nulos, intervalo ni todos los códigos de alarma. El timestamp gateway está adelantado respecto a TTN unos 38 min; revisar relojes antes de facturar. Conservar el formatter TTN existente sin cambios.

## Requisitos funcionales
- Ingesta MQTT con reconexión, validación, deduplicación, almacenamiento raw y cuarentena de paquetes desconocidos; no asignar automáticamente medidores desconocidos a clientes.
- Lecturas y alarmas por medidor, calidad y cobertura; reconstrucción histórica solo tras validación documental y experimental.
- Dashboard dinámico con una tarjeta por medidor habilitado, sin posiciones vacías ni dispositivos deshabilitados; medidores habilitados sin comunicación permanecen visibles con su estado. Ver `docs/requisitos_dashboard.md` para contenido, diseño y criterios futuros.
- Liquidación por diferencia de lecturas acumuladas válidas, litros y m³; fechas reales de frontera, promedio diario, histórico, tarifas independientes, cargos y total COP. Sin datos suficientes mostrar pendiente, no cero. Borrador y emisión auditada, PDF individual y lote, exportaciones CSV/XLSX. Tarifas reales no definidas; no inventarlas.
- Autenticación y permisos antes de exposición en red; no exponer datos personales o secretos.

## Fases
00 inicialización; 01 decoder; 02 MQTT; 03 persistencia e histórico; 04 administración; 05 API; 06 dashboard; 07 liquidación; 08 PDF; 09 exportaciones; 10 alarmas; 11 seguridad; 12 despliegue; 13 AWS/iotrack; 14 laboratorio/campo. Solo ejecutar fase expresamente autorizada.

## Formato de entrega por fase
Rol, tarea, alcance, criterios de aceptación, plan, archivos, comandos ejecutados, resultados reales, pruebas, riesgos, pendientes y estado Git. Añadir prompt íntegro y evidencias a bitácora acumulativa. Detenerse al final y esperar autorización para siguiente fase.

## Requisitos permanentes de tarifas privadas

Las tarifas reales se administrarán exclusivamente mediante YAML privado fuera de Git; ubicación propuesta de producción: `/etc/samee-water/tarifas.yml`. Solo PYP tendrá autorización de escritura y el servicio de liquidación tendrá permisos restringidos de lectura; los clientes no podrán modificarlas. Cada medidor tendrá asignación independiente y cada tarifa fechas de vigencia. Cada liquidación conservará una copia inmutable de las tarifas aplicadas. No emitir liquidaciones definitivas si faltan tarifas o lecturas suficientes; la ausencia de datos nunca equivale a consumo cero. Estos son requisitos, aún no implementados.

## Requisitos futuros de dashboard y liquidación individual

El recurso corporativo suministrado es `dashboard/img/logo_pyp.png`; conservar su archivo y proporciones y utilizarlo localmente en la web, inicio de sesión, reportes y PDF. El dashboard general mostrará solo medidores habilitados y consumo consolidado con calidad y cobertura; diez es una capacidad inicial, no límite arquitectónico permanente.

El dashboard individual tendrá pestañas Consumo, Liquidación y Diagnóstico. La liquidación interna de consumo de agua, inspirada funcionalmente en la organización de un recibo de servicios, usará identidad PYP y no se presentará como factura oficial EAAB. Incluirá lecturas, períodos, histórico, calidad, conceptos habilitados y totales; no inventar datos ni tarifas. El detalle, criterios de aceptación, controles de vigencia, privacidad y exportaciones constan en `docs/requisitos_dashboard.md`. Son requisitos futuros, sin implementación en esta actualización.
