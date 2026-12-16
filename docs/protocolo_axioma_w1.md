# Protocolo Axioma W1 — FASE 01A

## Documentos y alcance

- [W1/F1 LoRa Payload Extended V2.0, 26-06-2019](https://tanix.cz/documents/QalcosonicW1/1/Axioma_Lora_Payload_W1_F1_V2.0%20%281%29.pdf), copia de documento de Axioma alojada por tercero: W1 y F1.
- [W1 LoRa Payload Extended V01.8, 06-04-2020](https://www.thethingsnetwork.org/forum/uploads/short-url/kuH5l32vPgjYAWsTwiNEHOXzmnm.pdf), copia de documento de Axioma en foro TTN: W1. La URL Heitland suministrada no abrió directamente en la herramienta web; se consultó esta copia alternativa. La fecha de V01.8 es posterior a V2.0: no inferir jerarquía por número de versión.

Ambos muestran FPort 100 con fecha actual (4 bytes), estado (1), volumen (4), fecha histórica (4), volumen histórico (4) y 15 deltas de 2 bytes LE en su ejemplo de 47 bytes; V2.0 también menciona padding en la tabla. El decoder solo admite el perfil estricto de 47 bytes; no interpreta otros layouts o padding. Timestamps UNIX en segundos, volúmenes en litros, conversión a m³ con Decimal. Los 15 uint16 se conservan crudos sin reconstruir.

## Interpretación de estado por perfil

| Valor | LEGACY_TTN | W1_EXTENDED_V018 | W1_F1_EXTENDED_V20 |
|---|---|---|---|
| 0x04 / 0x08 | batería / permanente | batería / permanente | batería / permanente |
| 0x10 | tubería seca | temporal; posible tubería vacía, ambiguo | tubería seca |
| 0x20 / 0x30 | fuga / desconocido | fuga / fuga + temporal | desconocido / fuga |
| 0x60 / 0x70 | inverso / desconocido | inverso / inverso + temporal | desconocido / inverso |
| 0x80 / 0x90 | congelación / desconocido | congelación / congelación + temporal | desconocido / baja temperatura |
| 0xA0 / 0xB0 | rotura / desconocido | rotura / rotura + temporal | desconocido / rotura |
| 0xD0 | desconocido | desconocido | manipulación |

V01.8 describe 0x10 como error temporal y, si aparece solo, tubería vacía; las combinaciones no demuestran simultáneamente tubería vacía. Se marca ambigüedad, no se asigna automáticamente DRY_PIPE. V2.0 documenta 0xD0 como manipulación en su tabla, cuya asignación W1/F1 debe confirmarse para el equipo concreto. Ambos documentos indican prioridad en errores temporales: no afirmar que las demás alarmas están ausentes. Las alarmas son interpretaciones documentales no validadas físicamente; el JavaScript real no estuvo disponible. El perfil por omisión conserva compatibilidad con FASE 01 y emite advertencia. No elegir perfil a partir de 0x10.

## Puertos 101 y 103

En 101 ambos describen configuración DIF/VIF: DIF identifica formato/longitud y VIF el dato. V2.0 indica VIF 0xFD2C para período en segundos; sus ejemplos de perfil compacto y V01.8 muestran longitud 0x20, control 0x62 (incremento, horas, valores de 2 bytes) y separación 0x01, lo que sugiere 15 deltas y una hora para ese ejemplo, no para el equipo actual. V01.8 incluye VIF del volumen actual en el ejemplo, mientras V2.0 presenta otros campos; formatos configurables e inconsistencias editoriales requieren muestras y pruebas antes de un parser confiable. No se implementó parser 101.

En 103 ambos describen alarma de 4 bytes de timestamp y 1 de estado, distinta de 100. No hay parser ni paquete real 101/103 validado; no se realizó downlink.

## Fixture, tiempo y calidad

Fixture real: 341 L, estado 0x10, 15 deltas cero. Solo demuestra este caso, no orden, escala, intervalo, reinicio, desbordamiento o flujo inverso del equipo. Medidor−TTN: −572.754519849 s; gateway−TTN: +2288.560480151 s. Una medición antigua puede ser demora normal y se etiqueta como antigüedad, no desajuste de reloj; timestamp futuro, cero, orden histórico inconsistente y discrepancia gateway se tratan separadamente. No se corrigen relojes. La hora histórica no es necesariamente evidencia del intervalo. La interpretación del estado no valida los relojes ni autoriza facturación.
