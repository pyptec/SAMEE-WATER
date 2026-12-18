# Preparación multiproveedor LoRaWAN

## Estado efectivo

El receptor existente sigue conectado a TTN y no consulta el selector nuevo. El flujo informado de laboratorio es Axioma → RAK5146 → packet forwarder UDP → cola LoRaWAN → TTN → MQTT TLS → capturas JSONL → proyector y dashboard local, en AU915. No se modifican receptor, firmware, cola ni configuración. La ausencia de `lorawan.yml` es compatible porque el receptor no lo lee; el componente aislado devuelve además TTN y `/etc/samee-water/mqtt.yml` como valores predeterminados. Un archivo presente inválido genera `ConfigError`; AWS y ChirpStack se reconocen pero `require_implemented()` los rechaza explícitamente. Esto aún **no impide** que el receptor existente use TTN si alguien cambia el YAML, ya que no está integrado. No conectar el selector al servicio activo sin una fase y pruebas de regresión específicas.

La plantilla sin secretos es `config/lorawan.example.yml`, destinada a orientar un futuro `/etc/samee-water/lorawan.yml` privado. Cada bloque contiene una ruta YAML absoluta normalizada; la validación rechaza claves no previstas, duplicados, aliases y rutas relativas o ambiguas. La plantilla no contiene credenciales y no duplica los parámetros de `mqtt.yml`. Las rutas son referencias, no se abren ni se prueban por el selector. AWS y ChirpStack no están integrados ni se inicia ninguna conexión.

## Contrato preparado

`NormalizedUplink` es un contrato aislado: requiere proveedor, identidad de dispositivo, bytes originales y fecha local con zona horaria. DevEUI, ID interno, ID de proveedor, sesión, contador, puerto, hora del medidor, hora del proveedor, RSSI, SNR, gateway, metadatos, advertencias y procedencia son opcionales. Los adaptadores futuros deben conservar el evento original en el almacenamiento privado apropiado; el contrato no sustituye la captura ni la convierte en datos públicos. No se inventan ceros para datos ausentes. Ningún proveedor nuevo ni el receptor actual utiliza aún el contrato, y no se han definido adaptadores específicos.

El diagnóstico 02E.3 usa las capturas actuales del receptor TTN; su extracción de batería aún depende de la forma TTN y no consume el contrato genérico. Los futuros adaptadores deberán conservar procedencia, sesión y tiempo sin exponer secretos en la proyección.

## Alternativas futuras

- **AWS IoT Core for LoRaWAN:** Axioma → RAK5146 → LoRa Basics Station → SIM7600G → servicio LoRaWAN administrado → reglas y receptor seguro → SAMEE-WATER. AWS documenta el requisito de [LoRa Basics Station y conexión LNS/CUPS](https://docs.aws.amazon.com/iot-wireless/latest/developerguide/lorawan-manage-gateways.html). La compatibilidad concreta del RAK5146, AU915, certificados, aprovisionamiento, identidad de instalación, reglas, receptor y recuperación tras pérdida 4G requieren prueba; no se supone que la cola UDP existente sirva para Basics Station. Evaluar consumo y costos vigentes antes de elegir. No se crearon recursos AWS.
- **ChirpStack local:** Axioma → gateway y componente compatible → ChirpStack → MQTT local → SAMEE-WATER. Su [documentación de requisitos](https://www.chirpstack.io/docs/chirpstack/requirements.html) describe MQTT, almacenamiento y Redis; la selección final de componentes debe respetar las restricciones de SAMEE-WATER. Evaluar compatibilidad RAK5146, Gateway Bridge, seguridad de claves, aprovisionamiento, diez medidores y crecimiento; medir RAM, CPU, almacenamiento, arranque y recuperación en la Raspberry Pi 4 de 2 GB. No se instaló ni probó ChirpStack.
- **Híbrida:** ChirpStack y SAMEE-WATER locales procesarían mediciones sin Internet; una futura cola segura reenviaría datos normalizados por SIM7600G a AWS IoT Core convencional. AWS IoT Core convencional y AWS IoT Core for LoRaWAN son servicios de funciones distintas; no se necesitan ambos necesariamente. La cola y sincronización no están implementadas.

## Comercialización y evaluación

Una instalación futura requiere identidad única de equipo y medidores, configuración y certificados individuales, aislamiento de clientes, aprovisionamiento repetible, actualizaciones autorizadas, soporte inverso restringido, monitoreo, recuperación, protección de históricos y estrategia de claves. No se implementa plataforma multiempresa ni publicación de dashboards. Comparar proveedores con pruebas de campo de radio, compatibilidad AU915, cortes 4G, pérdida o duplicación de mensajes, costos y capacidad en hardware real antes de una migración. Los requisitos de tarifas privadas del proyecto siguen vigentes.
