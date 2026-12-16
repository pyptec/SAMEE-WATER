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