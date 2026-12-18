# Consolidación 02E.4

El receptor existente conserva el mensaje MQTT completo en `raw_mqtt_base64` en los registros de lectura; la proyección privada extrae únicamente los campos necesarios. El fixture versionado no incluye batería y no se localizaron capturas JSONL en el árbol de trabajo. El caso del frame 2 es una prueba sintética de los valores comunicados, no una verificación de dispositivo.

## Ajustes independientes

`config/diagnostico.example.yml` documenta el formato opcional privado `/etc/samee-water/diagnostico.yml`. El proyector aplica ajustes por ID de medidor; su ausencia mantiene la configuración global existente. Intervalo esperado y factores de retraso determinan el estado; sin intervalo confirmado se conserva recepción registrada. `historical_interval_seconds` no representa el intervalo de transmisión. Los umbrales de batería, RSSI y SNR producen indicadores separados con valor desconocido cuando faltan datos. La habilitación de alarmas operativas se conserva como ajuste preparado, sin alterar ni filtrar las alarmas originales. El perfil de decodificación sigue en el YAML técnico privado existente y no se edita desde la interfaz comercial. La configuración no contiene tarifas.

Los estados dependen de la ventana disponible y no demuestran continuidad del receptor MQTT. Los ajustes no constituyen un sistema de notificaciones. El archivo inválido impide generar una nueva proyección, conservando la última publicación atómica; esta caduca según la política existente.

## Estado de arquitectura

TTN sigue siendo el único proveedor operativo existente. AWS, ChirpStack y el esquema híbrido son preparaciones, no adaptadores conectados. El AP 192.168.5.169, módem SIM7600G con ModemManager/NetworkManager y túnel SSH inverso para PYP son arquitectura prevista, no cambios aplicados ni validados. Ethernet es solo laboratorio o red autorizada; no se presupone Internet. No publicar dashboard ni administración directamente en Internet.

## Procedimiento propuesto para laboratorio, pendiente de validación Linux

1. Sin actuar sobre servicios protegidos, inventariar versiones, `systemctl status`, unidades y drop-ins de servicios web y recepción; registrar hash Git y estado local, usuarios, grupos, entornos y permisos. No mostrar secretos en el inventario.
2. Respaldar fuera de la ruta de actualización el código web anterior, configuración privada, metadatos, identidades, unidades y drop-ins; verificar integridad, confidencialidad y capacidad de restauración. Mantener el entorno Python previo independiente.
3. Con autorización posterior y revisión de cambios, actualizar exclusivamente código web a un hash revisado; verificar hash y conservar drop-ins. Preparar un entorno virtual independiente con dependencias fijadas, usuarios y grupos previstos, acceso mínimo POSIX y lectura privada exclusiva del proyector. Validar unidades con `systemd-analyze verify` antes de activarlas.
4. Reiniciar solo los servicios web y de proyección expresamente autorizados. No modificar ni reiniciar `ttn-gateway.service`, `lorawan-queue.service` ni `samee-water.service`. Verificar continuamente recepción MQTT por las señales disponibles, API, panel local, TLS y permisos de administración, sin exponer datos privados.
5. Si falla cualquier validación, restaurar código web, entorno, unidades y configuración desde respaldos verificados; conservar los drop-ins, validar de nuevo unidades y permisos, reiniciar solo los servicios web autorizados y comprobar API, panel y continuidad MQTT. El hash previo permite identificar la versión restaurada; no utilizar comandos destructivos sobre capturas o configuraciones.

El procedimiento es una propuesta sin ejecución ni ensayo de reversión. Python 3.11, POSIX, systemd, rendimiento y funcionamiento real en Raspberry siguen pendientes. La validación visual de confianza TLS administrativa de 02E.2 sigue pendiente; no debilitar HTTPS para resolverla. No hay aprobación de Raspberry ni de producción.
