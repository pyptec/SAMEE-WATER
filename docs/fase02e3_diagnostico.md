# 02E.3 — diagnóstico en desarrollo

La proyección procesa hasta 1 MiB de cada captura y tres rotaciones, solo líneas completas y lecturas asociadas por DevEUI e ID interno. El cálculo depende de la ventana disponible, no es un histórico completo. El proyector decodifica de forma acotada el mensaje original privado para batería; la API no recibe ese mensaje, payload, identificador de sesión ni tokens. La proyección conserva su límite de 128 KiB, reemplazo atómico, temporizador de 60 s y caducidad de 180 s. La compatibilidad multiproveedor sigue siendo futura: la extracción actual de batería y la identificación del origen dependen de TTN.

## Batería

Actualización 02E.4: se acepta un número finito entre 0 y 100, o un objeto TTN con `value` y `received_at`. Para el objeto, `reported_at` conserva la cadena original con su precisión; es la fecha del reporte de TTN, no necesariamente la medición física. Un reporte idéntico no renueva la primera observación; una nueva fecha de reporte sí identifica otro reporte aunque el porcentaje sea igual. Un valor numérico o un objeto sin fecha deja `reported_at` desconocido. La primera observación local corresponde a la ventana de capturas disponible y no demuestra el origen físico. El caso suministrado de 96.837944 %, frame 2 y `2026-12-16T23:06:04.529233759Z` se reproduce sintéticamente; no se verificó una captura física original.

## Intervalos y comunicación

Las diferencias usan recepciones de una misma identidad con contador consecutivo y misma sesión; una copia del mismo contador se descarta. Ante cambio de sesión, contador no consecutivo, reinicio ambiguo o contador inválido se interrumpe la secuencia y no se combinan intervalos anteriores. Cuando no hay identificador de sesión se exige al menos contador consecutivo; no puede excluirse un cambio de sesión no registrado. Se muestra el último intervalo y, con al menos tres intervalos continuos, la mediana como representativo. La siguiente fecha es una estimación: con una sola diferencia se marca preliminar, no se presenta como configuración real. Una estimación pasada no implica una nueva recepción.

Por defecto, sin intervalo configurado, la proyección informa «recepción registrada» e «intervalo no confirmado» sin diagnosticar pérdida. Puede establecerse una política **global**, independiente de metadatos comerciales, mediante variables del entorno del proyector (por instalación, no por medidor):

- `SAMEE_DIAG_EXPECTED_SECONDS`: intervalo esperado en segundos, entre 60 y 31536000; ausente significa desconocido. Solo configurarlo con evidencia del administrador.
- `SAMEE_DIAG_LATE_FACTOR`: umbral de atraso, por defecto 1.5.
- `SAMEE_DIAG_MISSING_FACTOR`: umbral de ausencia, por defecto 3, mayor que el anterior y hasta 100.

Con intervalo configurado, la antigüedad inferior al primer umbral indica dentro del intervalo; por encima del primero, atraso; por encima del segundo, sin comunicación según umbral. Las variables inválidas hacen fallar la generación de proyección. Si el reloj local precede a la última recepción no se declara comunicación normal. El estado MQTT no está disponible en esta proyección; su desconexión no se atribuye automáticamente al medidor. No se han ejecutado pruebas de servicio systemd con estas variables.

## Alarmas y tiempos

La interfaz distingue lista no disponible, lista vacía, estado desconocido e interpretaciones; conserva códigos originales. `LEGACY_TTN` y los demás perfiles no validados se presentan como interpretación provisional, sin afirmar condiciones físicas. Las advertencias originales se conservan. Se muestran horas de medidor, TTN, recepción local y gateway, con diferencias originales en segundos y su equivalente aproximado en minutos y segundos. Las horas se visualizan en America/Bogota y las cadenas originales permanecen en la proyección; no se corrigen relojes.

## Pruebas y límites

Las pruebas de `tests/test_phase02e3.py` usan exclusivamente datos sintéticos: batería válida, repetida e inválida; duplicados y sesiones; intervalos y umbrales; diez medidores; secretos y estados de alarmas. La evidencia visual sintética en `docs/evidencias_02e3/diagnostico-sintetico.png` muestra el dashboard público en Chrome headless a 1366 px. No equivale a pruebas de todas las resoluciones ni a una validación del medidor real. Deben ejecutarse pruebas de permisos POSIX, rotación concurrente, recursos y precisión con capturas reales autorizadas en Raspberry; no se ejecutaron aquí. No se modificaron receptor, decodificador, TTN ni capturas.
