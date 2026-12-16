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
