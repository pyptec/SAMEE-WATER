# Requisitos del dashboard futuro

Estos requisitos están aprobados para planificación; el dashboard y su API aún no están implementados.

## Selección y diseño

La futura API devolverá los medidores habilitados según la configuración privada. La interfaz generará dinámicamente una tarjeta por cada medidor habilitado: 0 muestra un mensaje informativo; 1, 2, 3 o 10 muestran respectivamente esa cantidad de tarjetas. No habrá tarjetas codificadas individualmente, dispositivos deshabilitados, posiciones sintéticas ni espacios reservados. CSS Grid responsive ajustará automáticamente la distribución al número de tarjetas y al tamaño de pantalla.

La habilitación administrativa es independiente de la comunicación: un medidor habilitado sin recepción permanece visible con estado sin datos o comunicación atrasada. La ausencia de datos no se presenta como consumo cero.

Mostrar la marca SAMEE-WATER y el logo original autorizado de PYP Tecnología Electrónica S.A.S., almacenado localmente. No crear ni rediseñar el logo; si no está disponible, solicitar el recurso original al administrador antes de incorporarlo.

## Contenido por medidor

Nombre configurable del inmueble, identificador, lectura acumulada, consumo diario, mensual y anual, costo del período, minigráfica histórica, última recepción, estado de comunicación, batería, alarmas verificadas y acceso individual. Los valores ausentes o no validados se indicarán explícitamente como tales. El costo se calculará posteriormente en el servidor con tarifas YAML privadas y vigentes; el navegador nunca accederá a dichos archivos. La interfaz respetará las restricciones de permisos y las liquidaciones conservarán su snapshot de tarifas.

## Criterios de aceptación para implementación futura

- Para 0, 1, 2, 5 y 10 habilitados se muestran respectivamente 0, 1, 2, 5 y 10 tarjetas; con 0 se muestra un mensaje informativo.
- Un habilitado sin recepción permanece visible y muestra el estado correspondiente, sin representar datos ausentes como cero.
- Un deshabilitado no aparece; al cambiar la configuración, la lista se actualiza desde la API sin modificar listas manuales.
- Las tarjetas se reorganizan sin huecos reservados en distintas resoluciones y tamaños de pantalla.
- Los campos disponibles, las alarmas verificadas y el acceso individual corresponden al medidor; los datos faltantes se identifican y el costo deriva de tarifas privadas vigentes en el servidor.
- La marca usa únicamente el recurso corporativo original autorizado, servido localmente; los YAML privados no se exponen al navegador.
