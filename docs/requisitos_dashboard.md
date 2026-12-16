# Requisitos del dashboard futuro

Estos requisitos están aprobados para planificación; el dashboard y su API aún no están implementados.

## Selección y diseño

La futura API devolverá los medidores habilitados según la configuración privada. La interfaz generará dinámicamente una tarjeta por cada medidor habilitado: 0 muestra un mensaje informativo; 1, 2, 3 o 10 muestran respectivamente esa cantidad de tarjetas. No habrá tarjetas codificadas individualmente, dispositivos deshabilitados, posiciones sintéticas ni espacios reservados. CSS Grid responsive ajustará automáticamente la distribución al número de tarjetas y al tamaño de pantalla.

La habilitación administrativa es independiente de la comunicación: un medidor habilitado sin recepción permanece visible con estado sin datos o comunicación atrasada. La ausencia de datos no se presenta como consumo cero.

Mostrar la marca SAMEE-WATER y el logo original de PYP Tecnología Electrónica S.A.S. suministrado por el administrador en `dashboard/img/logo_pyp.png`, localmente y conservando el archivo y sus proporciones. Utilizarlo también en el dashboard individual, inicio de sesión, liquidaciones PDF y reportes. No rediseñarlo ni sustituirlo.

## Contenido por medidor

Nombre configurable del inmueble, identificador, lectura acumulada, consumo diario, mensual y anual, costo del período, minigráfica histórica, última recepción, estado de comunicación, batería, alarmas verificadas y acceso individual. Los valores ausentes o no validados se indicarán explícitamente como tales. El costo se calculará posteriormente en el servidor con tarifas YAML privadas y vigentes; el navegador nunca accederá a dichos archivos. La interfaz respetará las restricciones de permisos y las liquidaciones conservarán su snapshot de tarifas.

## Criterios de aceptación para implementación futura

- Para 0, 1, 2, 5 y 10 habilitados se muestran respectivamente 0, 1, 2, 5 y 10 tarjetas; con 0 se muestra un mensaje informativo.
- Un habilitado sin recepción permanece visible y muestra el estado correspondiente, sin representar datos ausentes como cero.
- Un deshabilitado no aparece; al cambiar la configuración, la lista se actualiza desde la API sin modificar listas manuales.
- Las tarjetas se reorganizan sin huecos reservados en distintas resoluciones y tamaños de pantalla.
- Los campos disponibles, las alarmas verificadas y el acceso individual corresponden al medidor; los datos faltantes se identifican y el costo deriva de tarifas privadas vigentes en el servidor.
- La marca usa únicamente el recurso corporativo original autorizado, servido localmente; los YAML privados no se exponen al navegador.

## Dashboard general: consolidación y escala

Las tarjetas se generan desde los habilitados y permiten acceder al medidor correspondiente. El consumo consolidado muestra también la calidad y cobertura de las mediciones; no se presentan como cero los datos ausentes. El diseño se adapta a escritorio, tablet y celular. Diez medidores es el objetivo inicial, no un límite permanente de arquitectura; una ampliación requiere validación de capacidad.

## Dashboard individual

El encabezado incluirá logo PYP y marca SAMEE-WATER, inmueble y apartamento o unidad, nombre configurable del usuario, identificador interno y serial técnico del medidor, referencia interna de liquidación, fecha de expedición, inicio y fin del período con fecha y hora y número de días liquidados.

Se resaltarán consumo del período en m³ y litros, total COP, lecturas acumuladas anterior y actual, promedio diario, variación porcentual frente a período anterior y calidad y cobertura. Mostrar solo valores sustentados en datos reales; si no existe base válida para una comparación, informar que no está disponible.

La gráfica histórica comparará períodos equivalentes: últimos seis mensuales o tres bimestrales según configuración, resaltando el actual y mostrando m³, aumentos o disminuciones y origen directo, reconstruido o estimado. Los períodos sin datos serán explícitos. Las consultas Desde–Hasta admitirán fecha, hora y minutos y agrupación horaria, diaria, mensual o anual solo cuando resolución y cobertura sean suficientes.

La navegación individual incluirá tres pestañas:

- **Consumo:** lectura acumulada, consumos diario, mensual y anual, histórico, comparaciones y filtros personalizados.
- **Liquidación:** presentación tipo recibo de agua con usuario, período, lecturas, histórico, detalle económico y total, PDF, impresión y consulta de liquidaciones anteriores.
- **Diagnóstico:** última recepción, comunicación, RSSI, SNR, batería disponible, alarmas verificadas, calidad de timestamps, cobertura e intervalo de transmisión. La información técnica y administrativa se restringirá según el perfil.

## Liquidación interna y exportaciones

El documento se identificará como **SAMEE-WATER — Liquidación individual de consumo de agua**. La [referencia funcional EAAB](https://www.acueducto.com.co/wps/portal/EAB2/institucionales/mi-cuenta/facturacion/conozca-la-factura) sirve como inspiración organizativa; no se copiarán marcas, logotipos, códigos de pago ni identificadores fiscales de EAAB. Incluir la leyenda de liquidación interna y de que no es una factura oficial EAAB. La referencia no fue accesible durante esta actualización, por lo que no se atribuyen a la página detalles verificados.

La tabla tendrá concepto, cantidad, unidad, tarifa unitaria y valor total; solo incluirá conceptos habilitados entre consumo y cargo fijo de acueducto, consumo y cargo fijo de alcantarillado, otros cargos autorizados y descuentos o ajustes configurados. Mostrará subtotal, ajustes y total COP. Las tarifas PYP no se asumirán iguales a las oficiales de EAAB.

Las tarifas reales residirán exclusivamente en `/etc/samee-water/tarifas.yml`: solo PYP podrá modificarlas, con acceso de lectura restringido para el servicio y sin exposición directa al navegador. Se preverán tarifas por m³, cargos fijos independientes, otros cargos, vigencias, asignación por medidor y política de redondeo. Distinguir costo preliminar y liquidación definitiva. La definitiva requiere lecturas válidas suficientes y tarifas aplicables; sus tarifas, lecturas y resultados quedarán en una copia inmutable. Los cambios de vigencia durante el período requieren política explícita y datos suficientes; no inventar una distribución del consumo.

Se prevén PDF individual, generación masiva con un PDF por medidor, CSV, Excel, impresión y consulta documental anterior. Los PDF conservarán identidad y valores de la web y serán adecuados para papel carta.

## Pruebas adicionales previstas, no ejecutadas

- Visualizar el logo suministrado sin deformarlo y con recursos locales; comprobar navegación y separación de datos por medidor.
- Calcular diferencias de lecturas y comprobar períodos mensuales, bimestrales y personalizados, filtros y comparaciones equivalentes.
- Verificar falta de datos, cobertura o calidad insuficiente, y bloqueo de emisión definitiva cuando corresponda.
- Verificar cambios de tarifa dentro de un período, vigencias, redondeo, conceptos habilitados y privacidad de tarifas.
- Generar liquidaciones, comprobar inmutabilidad de las cerradas y correspondencia de valores web/PDF.
- Comprobar exportaciones, permisos por perfil, diseño responsive e impresión tamaño carta.
- Verificar que las actualizaciones web no interrumpen el receptor MQTT.
