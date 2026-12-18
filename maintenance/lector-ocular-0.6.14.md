# Registre de canvis 0.6.14 · accés amb la mirada i resposta des del principi

Registre pensat per portar els mateixos canvis a LECAA en català (`utacub/lecaa`). Tots els canvis són a `index.html`. El script `maintenance/patch-0.6.14-lector-ocular.py` conté, un per un, els fragments exactes substituïts sobre la versió 0.6.13 (només s'aplica a aquella versió; serveix de referència).

Origen: comentari d'una professional (2026-12-18) sobre infants amb lector ocular: cal poder canviar la posició i la mida de la cel·la de descans, i alguns infants es frustren perquè no poden respondre fins que s'han narrat totes les opcions. Decisions de Marc (2026-12-18): per defecte es pot respondre des del principi amb qualsevol accés, amb una opció per obligar a esperar; la cel·la de descans és activa i només s'ofereix amb accés per mirada.

## 1. Respondre des del principi (`castTrial`)

Abans: `present()` posava `Access.locked=true` i l'escenari es lligava amb `suspend:true` fins al final de l'enunciat i de la lectura de les opcions.

Ara:
- Opció nova `p.pres.waitPresentation` (per defecte `false`). Casella a Presentació: «Obligar a escuchar todo el enunciado y todas las opciones antes de responder». Si és `true`, el comportament és l'anterior.
- Variables noves: `presenting`, `named` (opció que s'està anomenant), `namedCount`, `early`.
- `skip()`: atura la locució (`Voice.stop()`), tanca la presentació (`epoch++`, `busy=false`, `initial=false`) i reprèn l'accés.
- `allowed()` crida `skip()` si hi ha una presentació en curs. Per tant, qualsevol acció de l'alumne (opció, tecla, Repetir, Ayuda…) interromp la locució i s'executa.
- Selecció directa i mirada: l'escenari es lliga sense suspendre. Amb fixació hi ha una pausa inicial igual a «Pausa después de seleccionar» (`Access.settle`) perquè la mirada que ha quedat sobre la resposta anterior no seleccioni res en aparèixer l'ítem.
- Barrit: l'accés continua suspès durant la presentació, però `Access.onEarly=earlyPress`. Un toc mentre s'anomena una opció la selecciona (amb dos polsadors, només el de seleccionar); un toc en qualsevol altre moment salta la locució i comença el barrit.
- Registre de l'ítem: `early:{heard, after}` (opcions escoltades i mil·lisegons des que apareix l'ítem), `waitPresentation`, esdeveniment `early`. En una resposta anticipada `rt` val 0, i així no altera el càlcul del temps d'espera (`waitMs`).
- `CAST_CONDITION` afegeix `'wait'` només quan l'opció és activa, perquè les condicions desades dels perfils existents no canviïn.
- `pauseTrial` posa `presenting=false`; `resumeTrial` suspèn només si cal (`waitAll||Access.isScan()`).

No s'ha canviat: durant les ajudes després d'un error i durant «Repetir», les respostes continuen bloquejades fins que acaba la locució. La pantalla de benvinguda, la pausa i el final també esperen la locució.

## 2. Fixació (`Access`)

- `hoverEl`: element que té la mirada a sobre (`pointerenter`/`pointerleave`).
- `rearm()`: quan es torna a poder seleccionar (`resumePresentation()` i final de `settle()`), si la mirada ja és sobre un element, la fixació hi comença. Abans calia sortir i tornar a entrar. No es crida després de la pausa posterior a una selecció, per no repetir lletres sense voler.
- `startDwell`: només compta el temps passat dins la cel·la. `leaveDwell()` conserva el progrés durant `cfg.dwellGrace` segons (per defecte 0,2; de 0 a 1). Opció a Accés: «Margen al salir de la celda».
- `cfg.dwellCtl`: temps de fixació propi per als botons de control (`.ctl`); 0 = el mateix. Opció a Accés.

## 3. Cel·la de descans activa (només `dwell` i `dwellswitch`)

- Opcions a `p.access`: `restCell` (per defecte `false`), `restPos` (`tl`, `tr`, `l`, `r`, `bl`, `br`), `restSize` (`s`, `m`, `l`). Només es mostren a Accés amb els dos modes de mirada (`gazeMode`).
- `restCell(p)` crea el botó `[data-rest]`; el `mountStage` efectiu (la segona declaració, que reaprofita l'escenari) l'afegeix a `.stage` i hi posa les classes `has-rest-*`, que reserven una franja lateral perquè no tapi res.
- No porta `data-sel`: `Access.bind` la connecta a part i no entra en el recompte d'elements.
- `Access.setRest/toggleRest`, `Access.resting`: en descans no hi ha focus, fixació ni selecció fora de la cel·la. Amb fixació s'activa i es desactiva fixant-hi la mirada; amb mirada i polsador, mirant-la i prement. Funciona també durant una presentació amb espera obligada.
- En descans, les ajudes i repeticions automàtiques s'ajornen (`schedule`). Registre: esdeveniments `rest` i `rest_end`, i `restMs` a l'ítem.
- Sense locució nova: la cel·la no té `data-cue` (no cal cap enregistrament).
- CSS nou al final de l'últim full d'estil: `.rest-cell`, `.stage.has-rest-*`, `body.gaze-resting`.
- Estil (petició de Marc, 2026-12-18): el botó té l'aspecte dels botons de control (`.ctl`). Les franges de color (`.mentor`, `.task-band`, `.controls`) continuen fins a la vora per sota del botó: l'espai es reserva amb `padding` dins de cada franja, no a `.stage`.

## 4. Les opcions no es diuen en enfocar-les (petició de Marc, 2026-12-18)

Abans, amb mirada o barrit, en enfocar una opció de resposta se'n deia la paraula (`data-cue`), cosa que donava la resposta. Ara les opcions porten `data-name` en lloc de `data-cue`: el nom només es fa servir quan el programa anomena totes les opcions («Nombrar imágenes») i en la confirmació després d'encertar. Els botons de control i les tecles de funció conserven la seva pista auditiva.

## 5. Indicador de temps com a capa que creix (petició de Marc, 2026-12-18)

- Substitueix l'anell de fixació. `span.dwell-fill`: capa semitransparent (opacitat 0,38) que creix d'esquerra a dreta amb `clip-path` i es completa quan s'acaba el temps.
- Fixació: `startDwell` actualitza `clip-path` a cada fotograma. Barrit automàtic i barrit d'un polsador amb selecció automàtica: `Access.scanFill(entrada, ms)` anima la capa sobre l'element o el grup enfocat durant el seu temps; `clearScanFill()` la treu en canviar de focus, en seleccionar i en `clear()`.
- Color: `p.access.fillColor`, a triar entre `FILL_COLORS` (ámbar, verde azulado, azul, verde, coral, gris; colors de la paleta de l'aplicació). `Access.setConfig` el posa a la variable CSS `--dwell-fill`. Opció a Accés: «Color del indicador de tiempo» (modes `dwell`, `auto` i `step1`).

## 6. Marc de selecció i capa de temps opcionals (petició de Marc, 2026-12-18)

- `p.access.frame` i `p.access.fill`: `null` = valor per defecte del mode. `Access.showFrame()` = `cfg.frame ?? mode !== "dwell"`; `Access.showFill()` = `cfg.fill ?? mode === "dwell"`. Per defecte, doncs: barrit, només el marc; mirada amb fixació, només la capa; mirada amb polsador, el marc.
- `setFocus` només posa les classes `focused` i `group-focused` si `showFrame()`; `scanFill` i `startDwell` només mostren la capa si `showFill()`.
- A Accés: dues caselles («Mostrar el marco de selección…», «Mostrar el tiempo con una capa semitransparente…»). Es poden activar per separat o juntes; en desactivar l'última, s'activa l'altra perquè sempre quedi un indicador. En canviar de mode d'accés, totes dues tornen al valor per defecte del mode nou. El color només es mostra si la capa és activa.

## Comprovacions (Chromium, amb el perfil d'exploració)

Resposta anticipada correcta i incorrecta amb selecció directa; espera obligada; fixació amb sortida breu i llarga de la cel·la; fixació que comença amb la mirada ja a sobre quan acaba la locució; barrit automàtic i de dos polsadors durant la presentació; pausa durant la presentació; les cinc activitats; cel·la de descans amb fixació i amb polsador; 21 combinacions de posició, mida i activitat a 1024 × 768, 1366 × 768 i 768 × 1024 sense solapaments ni desbordaments. La mirada s'ha simulat amb el ratolí: falta provar-ho amb un lector ocular i amb polsadors reals.

## Per portar-ho a LECAA en català

1. Localitzar els mateixos punts: `ACCESS_DEFAULTS`, `Access` (`wire`, `startDwell`, `press`, `select`, `resumePresentation`), el `mountStage` efectiu, `accessView`, la vista de presentació efectiva i el motor de l'ítem (`present()`, `allowed()`, `schedule()`, `record()`).
2. Traduir els textos visibles (ara en castellà).
3. Recalcular el hash de la CSP del script i actualitzar la versió i la memòria cau.
