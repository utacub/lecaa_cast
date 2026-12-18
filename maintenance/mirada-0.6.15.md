# Registre de canvis 0.6.15 · ajustos de l'accés amb la mirada

Continuació de `lector-ocular-0.6.14.md`, a partir de les proves de Marc amb la 0.6.14 publicada (2026-12-18). Tots els canvis són a `index.html`; `maintenance/patch-0.6.15-mirada.py` conté els fragments exactes substituïts sobre la 0.6.14.

## 1. Lletres per escriure més grans amb mirada

- `mountStage` posa la classe `gaze-access` a `.stage` quan l'accés és `dwell` o `dwellswitch`.
- Teclat reduït (T11): les tecles passen de 65 × 64 px a un quadrat d'entre 88 i 128 px (`--gk`), calculat perquè càpiguen en una fila segons el nombre de tecles (`--n`, amb `:has(>.key:nth-child(n))`) i limitat al 15 % de l'alçada; si no hi caben, passen a una segona fila.
- Teclat complet de LECAA: amb mirada s'amaga la columna decorativa de l'activitat (`.task-identity`) i les tecles poden arribar a 88 px d'amplada i 80 px d'alçada.
- La cel·la de descans ara només reserva espai a les franges que tapa de debò (dalt: enunciat i activitat; centre: activitat; baix: controls, i també l'activitat si és gran), i així deixa més amplada per al teclat.

## 2. «Pausa después de seleccionar» només per a la mateixa cel·la (mirada)

- `Access.select`: amb `dwell` i `dwellswitch` ja no es bloqueja tot (`locked`). Es desa `lockEl` i `lockElUntil`; `cellLocked(e)` bloqueja només la cel·la acabada de seleccionar a `select`, `startDwell` i al polsador de `dwellswitch`.
- Les altres cel·les es poden seleccionar de seguida. Si la mirada es queda a la mateixa cel·la, quan acaba la pausa la fixació torna a començar (permet repetir una lletra sense sortir-ne).
- Amb barrit i selecció directa no canvia res. El text d'ajuda de l'opció canvia segons l'accés.

## 3. Pista auditiva en enfocar

- `ACCESS_DEFAULTS.cueAudio` passa a `false`.
- La casella «Pista auditiva al enfocar cada elemento» s'ofereix amb tots els accessos que no són selecció directa (abans només amb barrit).
- Quan està activada, torna a dir també el nom de les opcions de resposta en enfocar-les (les opcions tornen a portar `data-cue`, a més de `data-name`). Desactivada, no es diu res fins que se selecciona. Això substitueix el punt 4 del registre 0.6.14.
- Migració única (`Store.data.cueDefault15`): els perfils existents tenien desat el valor antic (`true`) i passen a `false`, amb una entrada a l'historial. Les claus de `state.castSupport[paraula].conditions` es reescriuen perquè no es perdi el nivell de suport desat (la condició inclou `p.access`).

## 4. Cel·la de descans activada per defecte amb mirada

- `ACCESS_DEFAULTS.restCell` passa a `null` (= valor per defecte: es mostra amb `dwell` i `dwellswitch`). `restCell(p)` i la casella d'Accés fan servir `a.restCell ?? true`.
- En triar un accés de mirada al selector, `a.restCell` torna a `null` i, per tant, la cel·la queda activada. L'adult la pot desactivar amb la casella. Amb els altres accessos no es mostra mai.

## Comprovacions (Chromium, mirada simulada amb el ratolí)

Mides de tecla i absència de solapaments a 1280 × 800, 1024 × 768, 1280 × 720 i 820 × 1180, amb teclat reduït i complet; pausa per cel·la amb fixació i amb polsador; pista auditiva activada i desactivada amb barrit i amb mirada; migració d'un perfil antic. Falta provar-ho amb un lector ocular real.
