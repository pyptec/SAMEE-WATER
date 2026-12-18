# Arquitectura de conectividad SAMEE-WATER

## Estado y separación

| Canal | Propósito | Estado |
|---|---|---|
| Wi-Fi local, previsto en `wlan0` | AP local, consulta y administración sin Internet; referencia configurable `192.168.5.169` | Diseñado; configuración física, DHCP y aislamiento pendientes de autorización y validación. No se afirma que el AP esté operativo. |
| SIM7600G USB | MQTT TLS y salida LoRaWAN hacia TTN, hora, mantenimiento y actualizaciones autorizadas | Diseñado; dongle pendiente de instalación física. No se presupone nombre de interfaz, modo USB, controlador, APN ni rutas. |
| Ethernet `eth0` | Desarrollo, instalación, mantenimiento y laboratorio | Acceso `10.195.6.105/20` informado por el usuario como operativo; no se comprobó en esta ejecución ni es una dirección universal. |
| Conexión inversa PYP | Soporte técnico autenticado y restringido | Requisito futuro; no implementado ni configurado aquí. No publica automáticamente las interfaces web. |

El objetivo por instalación es `http://192.168.5.169:8000/` para consulta y `https://192.168.5.169:8443/` para administración, mediante bind específico y certificados con SAN adecuado. Las unidades versionadas conservan localhost; las direcciones son configurables y no se ha aplicado ningún drop-in. El dashboard utiliza archivos locales. La falta de Internet no impide por sí misma consultar datos ya proyectados mientras el proyector local continúe actualizando la proyección; esta caduca a los 180 segundos si el proyector deja de renovarla. No hay históricos completos ni liquidación definitiva. Una interrupción de Internet puede impedir nuevas recepciones TTN: no implica consumo cero.

La identidad comercial autorizada se administra localmente por PYP de forma separada de la configuración técnica y de la proyección, según `fase02e2_administracion.md`; la edición sigue requiriendo autenticación y HTTPS locales.

La validación final en PC no configuró el AP, el módem ni las rutas. La confianza del certificado administrativo en Chrome y el comportamiento de las direcciones LAN se verificarán en el entorno de laboratorio autorizado.

La preparación aislada de proveedores TTN, AWS y ChirpStack y el contrato propuesto se describen en `arquitectura_multiproveedor_lorawan.md`; ninguna integración nueva está conectada al receptor operativo.

Los puertos 8000 y 8443 no deben publicarse en la red celular. La falta de IP pública no es una barrera de seguridad suficiente. Diseñar reglas de firewall por interfaz y direcciones permitidas, sin reenvío AP-celular ni NAT compartido por defecto; verificar también IPv6 y rutas al instalar. No se han aplicado reglas de firewall, rutas ni cambios de red. MQTT y el gateway deben poder operar con la conexión celular sin depender del AP. El dashboard local no debe depender de que el módem esté conectado.

Un bind a la IP específica puede fallar mientras la dirección todavía no esté configurada; los servicios propuestos emplean reinicio con retardo. En laboratorio comprobar el comportamiento de recuperación al aparecer la IP y que el arranque no dependa de la red celular. No se han modificado NetworkManager, ModemManager, hostapd, DHCP ni los servicios LoRaWAN.

## Fase futura: conectividad SIM7600G y Access Point

Quedan para autorización posterior: identificación del dongle, modo USB y controladores; APN, registro celular, rutas, DNS y reconexión; pruebas MQTT TLS y LoRaWAN hacia TTN; configuración de AP, DHCP e IP; firewall y pruebas de ausencia de exposición web por 4G; conexión inversa restringida; pérdida, recuperación y arranque automático. Jaime Pedraza conectará el hardware cuando corresponda. No se ejecutaron estos pasos.
