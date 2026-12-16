# Arquitectura inicial

## Alcance y flujo previsto

Hasta diez medidores configurables inicialmente, cada uno identificado por DevEUI normalizado, con usuario, ubicación, serial, tarifas vigentes y alarmas independientes. La meta es un histórico consultable desde/hasta y liquidaciones individuales; no se implementan en fase 00.

Flujo previsto: medidor → gateway RAK existente → TTN → MQTT TLS → ingesta → normalización/validación y decoder versionado → SQLite → API → dashboard, liquidación y reportes. TTN es necesario para la recepción inicial; QoS 0 no garantiza recuperar mensajes perdidos. Normalizar tanto ApplicationUp directo como el evento de consola envuelto en `data`. No se cambia RAK, TTN ni su formatter.

## Componentes

`config` gestionará configuración; `decoders` interpretación; `ingestion` recepción; `storage` persistencia; `api` acceso; `billing` liquidación; `reports` documentos y exportación. `dashboard` y `systemd` se reservan para interfaces y despliegue. Las carpetas son marcadores, no servicios operativos. Se proponen FastAPI, SQLite WAL, Chart.js y ReportLab; dependencias y versiones se evaluarán en sus fases.

## Modelo lógico propuesto

Medidor (DevEUI único y datos configurables); dispositivo/sesión y contador; evento raw inmutable (payload, timestamps, metadatos y versión de decoder); lectura (litros enteros, origen y calidad); alarma; tarifa y cargos con vigencia; liquidación con snapshots de fronteras y tarifas, estado y auditoría. Cada lectura, alarma y liquidación pertenece a un medidor. Períodos [inicio, fin), tiempos UTC y presentación America/Bogota. La selección de fronteras y tratamiento de reinicios requieren diseño y pruebas.

## Calidad y seguridad

Conservar el raw; validar y poner en cuarentena eventos desconocidos sin asignarlos a clientes. Deduplificar por DevEUI, sesión y contador, detectando conflictos sin sobrescritura silenciosa. No reconstruir deltas hasta validar intervalo, orden y semántica. Datos ausentes no equivalen a cero; bloquear emisión definitiva con fronteras insuficientes o reloj no confiable. El fixture suministrado muestra un único caso y no valida el decoder; el reloj de gateway observado requiere revisión. Tarifas reales y política de redondeo Decimal quedan pendientes; documentos internos no son facturas oficiales ni tributarias por defecto.

Secretos por entorno, fuera de Git; no registrar datos sensibles innecesarios. Autenticación y permisos antes de exposición en red. SQLite con transacciones, migraciones, índices y WAL; respaldos consistentes mediante API de backup de SQLite o procedimiento validado, no copia directa de una base activa. Pruebas offline con fixtures reales separados de sintéticos.

## Compatibilidad y decisiones pendientes

El esqueleto usa biblioteca estándar compatible con Python 3.10 y 3.12; 3.11 es el objetivo de despliegue y debe verificarse en Raspberry Pi OS ARM. Las futuras versiones de dependencias deben probarse en ambas plataformas antes de fijarlas; la compatibilidad de este esqueleto no demuestra la de toda la arquitectura. Pendientes: semántica de payload y alarmas, relojes, límites de sesión para deduplicación, fronteras, tarifas, permisos y ensayo de restauración.

## Requisitos permanentes de tarifas privadas

Las tarifas reales se administrarán exclusivamente mediante YAML privado fuera de Git; ubicación propuesta de producción: `/etc/samee-water/tarifas.yml`. Solo PYP tendrá autorización de escritura y el servicio de liquidación tendrá permisos restringidos de lectura; los clientes no podrán modificarlas. Cada medidor tendrá asignación independiente y cada tarifa fechas de vigencia. Cada liquidación conservará una copia inmutable de las tarifas aplicadas. No emitir liquidaciones definitivas si faltan tarifas o lecturas suficientes; la ausencia de datos nunca equivale a consumo cero. Estos son requisitos, aún no implementados.

## Captura MQTT FASE 02

Receptor Paho TLS, cola acotada y worker desacoplado entregan a interfaz Sink; captura JSONL temporal con rotación. QoS 0 y RAM no garantizan recuperación. Sin SQLite ni reconstrucción. Véase [integración MQTT](integracion_mqtt_ttn.md).

## Protección de infraestructura existente

Según el administrador, el packet forwarder y lorawan_queue operan independientemente. SAMEE-WATER recibe MQTT desde TTN sin acceder a UDP 1700, SPI, GPIO ni a la base de datos del proxy. El desfase creciente de rxpk.time reportado requiere investigación separada; se conservan timestamps originales y no se sustituye el tiempo del medidor por el del gateway.

## Dashboard futuro y separación de servicios

La futura API proporcionará al dashboard los medidores administrativamente habilitados; el navegador no accederá a YAML técnicos ni económicos privados. El dashboard generará dinámicamente una tarjeta por medidor habilitado, también si no comunica, e indicará el estado y la falta de datos. Sin habilitados mostrará un mensaje informativo. CSS Grid responsive organizará las tarjetas sin espacios reservados. Los requisitos y pruebas futuras están en [requisitos del dashboard](requisitos_dashboard.md); nada de ello se implementa en esta fase.

Se mantienen independientes `ttn-gateway.service`, `lorawan-queue.service` y `samee-water.service`; `samee-water-web.service` es un servicio futuro, todavía no implementado. Las tarifas privadas se usan en el servidor para el cálculo futuro, sin exponer los YAML al navegador.

## Diseño futuro de consulta y liquidación

La capacidad de diez medidores es inicial y no un límite arquitectónico permanente. La API futura consultará SQLite y proporcionará al frontend datos autorizados, calidad y cobertura; los recursos visuales y bibliotecas se servirán localmente. La interfaz individual tendrá consumo, liquidación y diagnóstico. La generación futura de PDF tamaño carta mediante ReportLab o equivalente compartirá identidad y valores con la web. El archivo original `dashboard/img/logo_pyp.png` se conservará sin modificación ni alteración de sus proporciones.

El cálculo económico se realizará en servidor con Decimal, períodos [inicio, fin), lecturas de frontera y tarifas privadas con vigencia. Cambios de tarifa dentro de un período requieren una política verificable y datos suficientes para aplicar cada vigencia; si no existen, no se emitirá liquidación definitiva. Se conservarán snapshots inmutables de tarifas, lecturas y resultados. Los servicios `ttn-gateway.service`, `lorawan-queue.service`, `samee-water.service` y el futuro `samee-water-web.service` serán independientes; actualizar la web no debe interrumpir MQTT. FastAPI, SQLite y ReportLab son objetivos de fases futuras, no funcionalidad implementada por esta actualización.

## Prototipo FASE 02D

Se incorpora una interfaz de laboratorio separada del receptor, con FastAPI v0 y lector JSONL acotado de solo lectura; la persistencia y API definitivas siguen pendientes. Consulte [prototipo web](fase02d_web.md) para límites, seguridad y despliegue propuesto.
