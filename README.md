# LECAA CAST

Lectura y escritura en castellano para alumnos que utilizan comunicación aumentativa y alternativa (CAA).

Versión **0.6.15**: publicación web y PWA a partir del HTML autónomo aprobado 0.6.3. Se conservan las actividades, las mecánicas, las ilustraciones, los vídeos, las fuentes y todos los audios incorporados. Voz femenina sintética generada con ElevenLabs.

## Uso e instalación

Abre https://utacub.github.io/lecaa_cast/ en un navegador actualizado. En la pantalla de inicio, el botón «Instalar» (junto a «Qué es LECAA CAST», «Guía y marco teórico» y «Créditos») abre la instalación en Chrome y Edge. En iPhone o iPad, el mismo botón explica los pasos en Safari: Compartir → Añadir a pantalla de inicio. El botón no aparece cuando LECAA CAST ya se ha abierto como aplicación instalada.

La primera descarga incluye el programa completo, unos 96 MB. Antes de instalar, el botón «Instalar» avisa de la mida, del espacio libre que indica el navegador y recomienda usar wifi. Una barra de progreso muestra los megabytes descargados, en la pantalla de inicio y en el diálogo de instalación. Espera al mensaje **«Lista para usar sin conexión: imágenes y audios incluidos»** antes de desconectarte. Las siguientes aperturas pueden funcionar sin conexión. Los navegadores pueden eliminar los datos locales si se borra su almacenamiento o falta espacio; conserva copias de seguridad de los perfiles.

Los perfiles, configuraciones y sesiones se guardan en este navegador y dispositivo. Una instalación desde otro navegador no los transfiere automáticamente. No se envían los datos de los alumnos al repositorio ni a un servidor.

## Licencia

Copyright © UTAC (Unitat de Tècniques Augmentatives de Comunicació).

El código de LECAA CAST es software libre: se distribuye con la licencia **GNU General Public License 3.0 o posterior** (GPL-3.0-or-later), en el archivo [`LICENSE`](LICENSE). Se puede usar, estudiar, modificar y redistribuir; las versiones modificadas que se distribuyan deben publicarse con la misma licencia y con el código fuente, y deben conservar los avisos de autoría.

Los contenidos propios (ilustraciones, animaciones, locuciones, actividades y textos) tienen la licencia **Creative Commons Reconocimiento-NoComercial-CompartirIgual 4.0** (CC BY-NC-SA 4.0), en el archivo [`LICENSE-CONTINGUTS.md`](LICENSE-CONTINGUTS.md). Hay que citar «LECAA CAST, UTAC (Unitat de Tècniques Augmentatives de Comunicació)», no se permite el uso comercial y las adaptaciones deben compartirse con la misma licencia. Quedan fuera los pictogramas ARASAAC (con su propia licencia CC BY-NC-SA 4.0), las tipografías Andika y Manrope (SIL Open Font License 1.1) y los logotipos de la UTAC, de LECAA y de las instituciones.

## Publicación y mantenimiento

GitHub Pages publica la rama `main`, carpeta raíz `/`. No requiere compilación ni servicios externos. `index.html` es autónomo; `pwa.js`, `manifest.webmanifest`, `sw.js` e `icons/` añaden la instalación PWA.

- Identidad, inicio y ámbito: `/lecaa_cast/`.
- Cachés exclusivos con prefijo `lecaa-cast-`.
- Datos de perfiles: `lecaa.cast.v1`; multimedia local: IndexedDB `lecaa-cast-media`.
- Al cambiar `index.html`, `pwa.js`, el manifiesto o los iconos, ejecuta `python3 maintenance/update-sw.py`: escribe el tamaño exacto de `index.html` (para la barra de progreso) y una versión de caché nueva en `sw.js`. Las actualizaciones esperan a que se cierren todas las ventanas de LECAA CAST; no interrumpen sesiones.
- Al modificar un script incrustado, recalcula su hash SHA-256 en la política CSP de `index.html`.
- Conserva los créditos y avisos de terceros incluidos en el programa.

### Reconstrucción del HTML a partir de fragmentos

`index.html` pesa unos 97 MB, por encima de lo que admiten algunas vías de subida. Para publicarlo por partes:

1. Divide el HTML en fragmentos y súbelos a una carpeta `bootstrap/` junto con `bootstrap/parts.json`, de la forma `{"parts": ["part-01", "part-02", …], "bytes": <tamaño total>, "sha256": "<hash del HTML completo>"}`.
2. Al hacer push a `main` con cambios en `bootstrap/**`, o al lanzarlo a mano desde Actions, el flujo `.github/workflows/assemble.yml` une los fragmentos en orden, comprueba el tamaño y el SHA-256, escribe `index.html`, borra `bootstrap/` y hace commit en `main`.
3. Si el tamaño o el hash no coinciden, el flujo falla y no cambia nada.

Por eso `bootstrap/` no aparece en el repositorio: el propio flujo la elimina tras la reconstrucción.

## Validación de esta publicación

Comprobados en Chromium: arranque online, manifiesto e iconos válidos, ausencia de errores de instalabilidad, registro y control del service worker, precarga íntegra, recarga offline, reproducción real offline de la locución «Muy bien, no riman.», conservación de datos y de una caché de otra aplicación, y créditos aprobados. Sin errores de consola ni de JavaScript. Los 2.972 recursos incrustados (2.968 únicos) mantienen exactamente sus datos originales; la lógica de ejercicios de 0.6.3 no se ha modificado.

Estas pruebas de publicación no sustituyen la valoración con dispositivos físicos de acceso ni implican que se haya vuelto a auditar cada actividad o escuchado cada audio. La instalación en iOS debe comprobarse en un dispositivo físico.

## Revisión de ordenadores y tabletas 0.6.5

Se corrigen dos desbordamientos en tabletas: cuatro respuestas con imágenes grandes a 1024 × 768 y el teclado de escritura con palabras largas. El ajuste CSS se limita a anchuras de 701 a 1100 píxeles y alturas de hasta 1100 píxeles. Las hojas de estilo originales, la lógica de los ejercicios y los recursos incorporados se conservan.

Comprobados 495 escenarios de disposición en Chromium 153, Firefox 153 y WebKit 26.5 sobre Linux (11 tamaños × 3 tamaños de imagen × 5 actividades por motor), con palabras largas en escritura y lectura. Las 900 imágenes se descodifican en los tres motores. Se comprueban también los seis accesos con eventos de ratón y teclado en Chromium y Firefox, y las siete vistas de configuración en escritorio y tableta. La PWA actualiza desde 0.6.4 tras cerrar las ventanas, conserva los datos y la caché de otras aplicaciones y vuelve a abrir offline.

Estos resultados no certifican todos los equipos Windows, ChromeOS, macOS, iPadOS, Android y Linux. La emulación no equivale a un dispositivo real. La salida de audio, la instalación y los dispositivos de acceso físicos requieren comprobación en cada plataforma, especialmente Safari en iPadOS y macOS. No se declara validada una plataforma por cambiar el tamaño de ventana o el agente de usuario.

## Cambio 0.6.15

Ajustes del acceso con la mirada tras probar la 0.6.14. Registro detallado en `maintenance/mirada-0.6.15.md`.

- **Letras para escribir más grandes con mirada.** Las teclas del teclado reducido pasan de 65 a entre 88 y 128 píxeles, y el teclado completo de LECAA aprovecha todo el ancho.
- **«Pausa después de seleccionar» solo para la misma celda** con acceso por mirada: las demás celdas se pueden seleccionar enseguida.
- **Pista auditiva al enfocar**: desactivada por defecto y disponible también con mirada. Activada, dice el nombre de las opciones y de los botones al enfocarlos. Los perfiles existentes pasan a tenerla desactivada.
- **Celda de descanso activada por defecto** al elegir un acceso con mirada (y solo entonces). Se puede desactivar en Acceso.

Comprobado en Chromium simulando la mirada con el ratón. Falta comprobarlo con un lector ocular real.

## Cambio 0.6.14

Mejoras para el acceso con lector ocular, a partir de la observación de una profesional. El registro detallado, pensado para llevar los mismos cambios a LECAA en catalán, está en `maintenance/lector-ocular-0.6.14.md`.

- **Responder desde el principio.** Con cualquier acceso, el alumno puede responder mientras suena el enunciado o se nombran las opciones: la locución se interrumpe y la respuesta se confirma enseguida. Con barrido, una pulsación mientras se nombra una opción la selecciona; en otro momento, salta la locución y empieza el barrido. En Presentación, «Obligar a escuchar todo el enunciado y todas las opciones antes de responder» recupera el comportamiento anterior. Cada respuesta anticipada queda registrada (opciones escuchadas y tiempo).
- **Fijación.** Si la mirada ya está sobre un elemento cuando se puede seleccionar, la fijación empieza sin tener que salir y volver a entrar. «Margen al salir de la celda» (0,2 s por defecto) conserva el progreso si la mirada sale un instante. Los botones de control pueden tener su propio tiempo de fijación.
- **Celda de descanso** (solo con acceso por mirada). Al fijar la mirada en ella, la mirada deja de seleccionar hasta que se vuelve a fijar en la celda; con mirada y pulsador, se mira y se pulsa. El adulto elige si se muestra, su posición (seis) y su tamaño (tres) en Acceso. Durante el descanso no se dan ayudas automáticas.
- **Las opciones no se dicen al enfocarlas.** Con mirada o barrido, la palabra de una opción ya no se oye al mirarla o al pasar el barrido: solo cuando el programa nombra las opciones y en la confirmación.
- **Indicador de tiempo.** El anillo de fijación se sustituye por una capa semitransparente que crece de izquierda a derecha sobre la celda y se completa cuando termina el tiempo, también en el barrido automático. El color se elige en Acceso entre seis de la paleta de la aplicación. El marco de selección y la capa son opcionales y se pueden mostrar por separado o juntos: por defecto, el barrido muestra solo el marco y la mirada con tiempo de fijación solo la capa.

Comprobado en Chromium simulando la mirada con el ratón y los pulsadores con el teclado, en las cinco actividades y con tres tamaños de pantalla. Falta comprobarlo con un lector ocular y con pulsadores reales.

## Cambio 0.6.13

- La instalación sigue guardando todo lo necesario para funcionar sin conexión: `index.html` contiene todas las imágenes, audios, vídeos y tipos de letra (no hay ninguna petición a otros servidores; la CSP solo permite `data:` para ellos), y el service worker guarda `index.html`, `pwa.js`, el manifiesto y los iconos de forma atómica: si falta uno, no se instala nada a medias.
- Aviso de tamaño al pulsar «Instalar»: «Ocupa unos 96 MB», qué se guarda, recomendación de usar wifi y el espacio libre que indica el navegador (con un aviso destacado si no basta). En Chrome y Edge, la instalación empieza con el botón «Instalar (unos 96 MB)» del aviso; en Safari y otros navegadores, el aviso precede a los pasos.
- Barra de progreso de la descarga («Descargando para usar sin conexión: 23 de 96 MB (24 %)») en la pantalla de inicio y en el diálogo de instalación. Si la conexión se corta, aparece «Reintentar descarga» y no queda nada a medias.
- Al instalar, se pide al navegador almacenamiento persistente (`navigator.storage.persist()`), para que no borre la aplicación cuando falte espacio. Cada navegador decide si lo concede.
- El código de instalación pasa de un script dentro de `index.html` a `pwa.js`, para que los próximos cambios no obliguen a subir de nuevo los 96 MB. La CSP permite `'self'` para este script.
- `maintenance/update-sw.py` mantiene el tamaño y la versión de la caché.

Comprobado en Chromium con un servidor que comprime con gzip (como GitHub Pages) y otro sin compresión: barra de progreso de 0 a 100 %, corte de la conexión a media descarga con «Reintentar descarga» y descarga completa después, aviso de tamaño con y sin el botón de instalación del navegador, recarga sin conexión. Sin errores de JavaScript ni de CSP. Falta comprobarlo en Safari (iPad, Mac) y en dispositivos reales.

## Cambio 0.6.12

- En el historial de cambios del perfil, la columna de quién hizo el cambio decía «adult» y «alumne»; ahora dice «adulto» y «alumno».
- La copia de seguridad de todos los perfiles se descarga como `LECAA_CAST-todos-los-perfiles-<fecha>.json` (antes `tots-els-perfils`). El nombre del archivo no interviene en la importación, así que las copias anteriores se siguen pudiendo importar.
- Revisión de los textos visibles: no queda otro texto en catalán, salvo los nombres de las instituciones, que se mantienen.

## Cambio 0.6.11

- El diálogo «Zona de adulto» tiene el enlace «He olvidado la contraseña». El perfil de exploración no lo tiene, porque no tiene contraseña. Hasta ahora la contraseña solo se podía cambiar desde dentro (Opciones avanzadas › Datos), y si se olvidaba no había forma de volver a entrar en el perfil.
- El enlace abre el diálogo «Contraseña nueva», que pide resolver una multiplicación de dos cifras (factores de 12 a 99, sin múltiplos de 10 ni de 11). Después hay que escribir y repetir la contraseña nueva, de 4 caracteres como mínimo.
- Si el resultado no es correcto, aparece otra multiplicación, de modo que no se puede acertar probando.
- Al guardar se abre la zona de adulto y el historial de cambios del perfil anota «Contraseña nueva con «He olvidado la contraseña»». La contraseña anterior deja de funcionar.
- «Vuelve» recupera el diálogo de la contraseña y Esc lo cierra. Si se llega desde una sesión, esta sigue en pausa como con el diálogo de la contraseña.
- Es la misma solución que la edición 45.3 de LECAA en catalán.
- En Opciones avanzadas › Datos, el aviso al cambiar la contraseña («Mínimo 4 caracteres y deben coincidir.») y el botón «Márcala como no válida» estaban en catalán; ahora están en castellano.

La contraseña sirve para que el alumno no entre solo en la zona de adulto. No protege los datos frente a un adulto que tenga el dispositivo: los datos están en el navegador y no hay cuentas en línea.

Comprobado en Chromium: enlace y diálogo, acceso con teclado, nueva multiplicación tras un error, contraseña demasiado corta o que no coincide, contraseña guardada y anotada en el historial, la anterior rechazada y la nueva aceptada, «Vuelve» y Esc, perfil de exploración sin enlace, y el diálogo cabe en un iPhone 14 y un iPad Mini emulados. Sin errores de JavaScript ni de CSP. Falta comprobarlo en Safari y en dispositivos reales.

## Cambio 0.6.10

- Las dos opciones de teclado completo aparecen también en la configuración del alumno, pestaña «Plan», junto a «Opciones en Letra y sonido» y «Permitir «Lo que he escrito»»: «Teclado completo en «Letra y sonido»» y «Teclado completo en «Construye la palabra»». Así se pueden activar antes de empezar la sesión.
- La casilla de la configuración y el botón de la actividad cambian la misma opción del perfil (`pres.fullKeyboard.T8` y `pres.fullKeyboard.T11`). El historial de cambios indica si el cambio se hizo desde la configuración (adulto) o desde la actividad.
- Cuando al menos una de las dos opciones está activada, aparece el selector «Teclado en pantalla» (`pres.screenKeyboard`): «Automático según el acceso» (por defecto: teclado del sistema con selección directa y teclado de LECAA con barrido o mirada), «Teclado de LECAA» o «Teclado del sistema operativo».
- Con el teclado de LECAA también se puede escribir con un teclado físico, salvo con las teclas configuradas como pulsadores. Intro sobre una tecla del teclado de LECAA envía la respuesta.

Comprobado en Chromium: activar desde la configuración, empezar la sesión con el teclado completo ya activo, desactivarlo desde la actividad y ver la casilla desmarcada al volver a la configuración; selector oculto con las dos opciones desactivadas; teclado de LECAA con selección directa, combinado con teclado físico; teclado del sistema con barrido; vuelta al modo automático. Sin errores de JavaScript ni de CSP.

## Cambio 0.6.9

- Nuevo botón «Activar teclado completo» en «Letra y sonido» (T8) y «Construye la palabra» (T11), en la columna de botones de la derecha. Al pulsarlo desaparecen las opciones o el teclado reducido y el alumno escribe la respuesta con un teclado completo. El botón queda pulsado, con un interruptor encendido, y pasa a decir «Desactivar teclado completo».
- La opción se guarda en el perfil de cada alumno y por separado para cada actividad (`pres.fullKeyboard.T8` y `pres.fullKeyboard.T11`). Cada cambio queda en el historial de cambios del perfil.
- Con selección directa se escribe con el teclado físico o con el teclado en pantalla del dispositivo: al activar la opción, o al tocar la casilla de respuesta, se abre el teclado del sistema. «Hecho» o la tecla Intro envían la respuesta.
- Con barrido (automático, paso a paso, uno o dos pulsadores) y con lector ocular aparece un teclado QWERTY propio de la aplicación, de una sola pieza. El barrido lo divide en dos bloques que solo se ven al recorrerlos: izquierdo (q w e r t · a s d f g · z x c v) y derecho (y u i o p · h j k l ñ · b n m). Primero se elige el bloque, después la fila y después la tecla. El barrido se marca cambiando el color de fondo de las teclas: amarillo claro para el bloque o la fila, más intenso para la tecla. El barrido admite ahora grupos anidados mediante rutas en `data-group` («fk0/r1»).
- En «Letra y sonido» con teclado completo, una letra con el mismo sonido también cuenta como acierto (por ejemplo, b cuando se busca v); el registro lo marca con `homophone: true`. Cada registro de T8 y T11 indica la forma de respuesta en `input` (`opciones`, `teclado-reducido`, `teclado-completo-dispositivo`, `teclado-completo-app` o `…-por-ayuda`).
- Las ayudas 3 y 4 vuelven a mostrar las opciones o el teclado reducido, como sin teclado completo. «Lo que he escrito» lee las letras que no forman parte del programa sin locución (h, q, w) o con su sonido habitual (k, x), de modo que no invalida la actividad.
- La ayuda 2 de escritura, que resalta la primera letra, ahora se ve: la clase `hint` de las teclas no tenía estilo.
- El botón no tiene locución para el barrido con señal auditiva, porque no hay grabación de «Activar teclado completo».

Comprobado solo en Chromium (escritorio, iPad, iPhone y Pixel emulados), con selección directa, composición de un teclado en pantalla, barrido automático y de dos pulsadores, y lector ocular. Las demás actividades no cambian. En «Letra y sonido» las opciones dejan sitio a la nueva columna de botones; por debajo de 700 px de ancho el botón pasa debajo de las opciones. Falta comprobarlo en dispositivos reales, especialmente Safari en iPad (apertura del teclado del sistema) y con pulsadores físicos. Safari solo abre el teclado del sistema tras un toque, así que previsiblemente se cerrará entre actividades y habrá que volver a tocar la casilla; no se ha podido comprobar.

## Cambio 0.6.8

- Nuevo botón «Instalar» en la pantalla de inicio, después de «Qué es LECAA CAST», «Guía y marco teórico» y «Créditos», con el mismo estilo. Donde el navegador ofrece la instalación directa (Chrome, Edge, Android), abre su diálogo. En iPad, iPhone y otros navegadores sin esa opción abre una ventana con los pasos manuales. Se oculta si LECAA CAST ya funciona como aplicación instalada o al terminar la instalación.
- Se retira el botón «Instalar LECAA CAST» del panel inferior de uso sin conexión, que solo aparecía en Chrome y Edge; el panel conserva el estado de descarga y la ayuda.
- Solo cambia el script PWA y su CSS; se recalculan los hashes CSP y la versión de caché de `sw.js`.

Comprobado en Chromium (escritorio, Pixel 7 e iPad emulado, también con el agente de usuario de Mac que usa iPadOS): botón visible y con el mismo estilo, diálogo de instalación simulado, ventana de pasos en iPad y en navegadores sin instalación directa, botón oculto en modo aplicación de iOS y tras instalar. Sin errores de JavaScript ni de CSP. Falta comprobarlo en un iPad real con Safari.

## Cambio 0.6.7

- Ya no aparece en pantalla el aviso «Vista de revisión · locuciones pendientes. Esta actividad no genera resultados de aprendizaje válidos.». Antes salía cuando una locución no se podía reproducir y no desaparecía hasta volver al inicio, de modo que seguía visible en las actividades siguientes.
- El registro no cambia: la actividad en la que falla una locución sigue guardándose en el perfil como no válida (`audio_pending`), con la locución afectada en sus eventos `audio_clip`.

Comprobado en Chromium con locuciones desaprobadas a propósito en un perfil: no aparece ningún aviso, las actividades afectadas quedan registradas como `audio_pending` y las demás como válidas. Sin errores de JavaScript.
- iPad y iPhone: las locuciones se reproducen con un único elemento de audio reutilizado, que se desbloquea con el primer toque mediante un silencio breve. Antes se creaba un elemento nuevo para cada locución; con la política de iOS, que solo permite reproducir sonido a partir de un toque, las consignas que suenan solas (la presentación de cada actividad, la retroacción, las ayudas automáticas) podían quedar mudas y la actividad se registraba como `audio_pending`.

Pruebas en tabletas emuladas con Chromium (sin dispositivos físicos; WebKit no estaba disponible en el entorno de pruebas): Galaxy Tab S4 con la política de reproducción de Android, sin fallos. iPad (7.ª generación) e iPad Pro 11 con una emulación de la restricción de iOS: antes del cambio, 13 de 14 actividades sin audio; después, 0 de 32. El saludo inicial, que suena antes de cualquier toque, sigue sin poder sonar en iOS. Hay que confirmarlo en un iPad real con Safari.
- Velocidad de las locuciones: la velocidad nunca se aplicaba, porque `load()` devolvía el audio a 1× antes de sonar. Ahora se aplica tras cargar el audio, de modo que «Velocidad de la voz» y las ayudas lentas (70 % en «Escúchala», 60 % en el nivel 2 de escritura, 55 % en el modelo de lectura) suenan como estaban diseñadas. Se limita a entre 0,5× y 4×, el intervalo que admiten los navegadores sin silenciar el audio.

## Correcciones 0.6.6

- La lista de correspondencias del Plan mostraba «gu davant e i» (catalán); ahora dice «gu ante e i».
- En los gráficos de progreso, cada punto mostraba «LECAA CAST · 0.6.5» al pasar el puntero; ahora muestra la sesión y el porcentaje (por ejemplo, «S3: 75%»). El título accesible del gráfico es «Aciertos independientes con la correspondencia nueva, por sesión».

- Se retira código heredado de LECAA en catalán que LECAA CAST nunca ejecutaba: las versiones catalanas de las actividades, de la vista de sonidos y del perfil de ejemplo, las palabras clave y rimas catalanas y el acceso «cast:tap-context». Los nombres de los niveles del corpus pasan al castellano.
- Se actualiza el metadato `lecaa-revision`. El flujo `assemble.yml` se conserva; su mensaje de commit ya no lleva un número de versión fijo.

La lógica de los ejercicios, los audios y las imágenes no cambian. Comprobado en Chromium sin errores de JavaScript.
