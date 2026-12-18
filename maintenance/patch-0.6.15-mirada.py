#!/usr/bin/env python3
"""LECAA CAST 0.6.15 (on top of 0.6.14): larger writing keys with gaze access; pause after selecting only for the same cell. Usage: patch_0615.py index.html"""
import sys
path = sys.argv[1]
s = open(path, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f'{n} matches (expected {count}) for: {old[:90]!r}'
    s = s.replace(old, new)

# ---------- pause after selecting: with gaze access it only blocks the cell that was selected ----------
rep('''    this.locked = true;
    const wait = Math.max(150, this.cfg.postSelect * 1000);
    clearTimeout(this.lockTimer);
    this.lockTimer = setTimeout(() => { this.locked = false; }, this.cfg.mode === "direct" ? Math.min(wait, 400) : wait);''',
'''    const wait = Math.max(150, this.cfg.postSelect * 1000);
    clearTimeout(this.lockTimer);
    if (gazeMode(this.cfg.mode)) {
      // The other cells can be selected at once; if the gaze stays on this one, its dwell starts again when the pause ends.
      this.lockEl = e; this.lockElUntil = performance.now() + wait;
      clearTimeout(this.cellTimer);
      this.cellTimer = setTimeout(() => { if (this.cfg.mode === "dwell" && this.hoverEl === e && this.root && this.root.contains(e) && this.dwellEl !== e) this.startDwell(e); }, wait + 20);
    } else {
      this.locked = true;
      this.lockTimer = setTimeout(() => { this.locked = false; }, this.cfg.mode === "direct" ? Math.min(wait, 400) : wait);
    }''')
rep('''  select(e) {
    if (this.locked || this.suspended || this.resting || !e || e.disabled) return;''',
'''  cellLocked(e) { return this.lockEl === e && performance.now() < this.lockElUntil; },
  select(e) {
    if (this.locked || this.suspended || this.resting || !e || e.disabled || this.cellLocked(e)) return;''')
rep('''    this.cancelDwell(); if (!rest && (this.locked || this.suspended || this.resting)) return;''',
    '''    this.cancelDwell(); if (!rest && (this.locked || this.suspended || this.resting || this.cellLocked(e))) return;''')
rep('''    if (m === "dwellswitch") { if (this.focusedEl) this.select(this.focusedEl); return; }''',
    '''    if (m === "dwellswitch") { if (this.focusedEl && !this.cellLocked(this.focusedEl)) this.select(this.focusedEl); return; }''')
rep('''"Tiempo durante el que no se puede volver a seleccionar nada."''',
    '''gazeMode(m) ? "Tiempo durante el que no se puede volver a seleccionar la misma celda. Las demás celdas se pueden seleccionar enseguida." : "Tiempo durante el que no se puede volver a seleccionar nada."''')

# ---------- focus cue: off by default, offered with scanning and gaze; when on, it also reads the answer options ----------
rep("""clickAsSwitch: false, cueAudio: true,""", """clickAsSwitch: false, cueAudio: false,""")
rep(""",'data-name':it.cueOptions?o.cue||o.value:null},o.node);""", """,'data-name':it.cueOptions?o.cue||o.value:null,'data-cue':it.cueOptions?o.cue||o.value:null},o.node);""", 2)
rep("""    parts.push(chk("Pista auditiva al enfocar cada elemento", a.cueAudio, v => set("cueAudio", v, "pista auditiva")));
  }""", """  }
  if (m !== "direct") {
    parts.push(chk("Pista auditiva al enfocar cada elemento", a.cueAudio, v => set("cueAudio", v, "pista auditiva")));
    parts.push(h("p", { class: "muted", style: "font-size:13px;margin:0" }, "Desactivada: no se dice nada hasta que el alumno selecciona. Activada: al enfocar una opción o un botón, con el barrido o con la mirada, se dice su nombre."));
  }""")
# Profiles created before 0.6.15 stored the old default (on): turn it off once and keep their saved support conditions.
rep("""/* ===== Boot ===== */""", """/* CAST 0.6.15: the focus cue is off unless the adult turns it on. */
const cueOffLoad=Store.load.bind(Store);
Store.load=function(){const result=cueOffLoad();if(this.data&&!this.data.cueDefault15){for(const p of Object.values(this.data.profiles||{})){if(!p.access?.cueAudio)continue;p.access.cueAudio=false;for(const root of Object.values(p.state?.castSupport||{})){for(const key of Object.keys(root.conditions||{})){try{const parts=JSON.parse(key);if(parts[0]?.cueAudio!==true)continue;parts[0].cueAudio=false;const next=JSON.stringify(parts);if(!(next in root.conditions)){root.conditions[next]=root.conditions[key];root.conditions[next].condition=next;}delete root.conditions[key];}catch(e){}}}logChange(p,'CAST 0.6.15: la pista auditiva al enfocar queda desactivada por defecto. Se puede activar en Acceso.','auto');}this.data.cueDefault15=true;this.save();}return result;};

/* ===== Boot ===== */""")

# ---------- rest cell: shown by default with gaze access (null = default); choosing a gaze mode turns it on ----------
rep("""dwellGrace: 0.2, dwellCtl: 0, restCell: false,""", """dwellGrace: 0.2, dwellCtl: 0, restCell: null,""")
rep("""  if (!a.restCell || !gazeMode(a.mode)) return null;""", """  if (!(a.restCell ?? true) || !gazeMode(a.mode)) return null;""")
rep("""v => { set("mode", v, "mode"); a.frame = null; a.fill = null; rerender(); })),""", """v => { set("mode", v, "mode"); a.frame = null; a.fill = null; if (gazeMode(v)) a.restCell = null; rerender(); })),""")
rep("""    parts.push(chk("Mostrar una celda de descanso", !!a.restCell,""", """    parts.push(chk("Mostrar una celda de descanso", a.restCell ?? true,""")
rep("""    if (a.restCell) {
      parts.push(field("Posición de la celda de descanso",""", """    if (a.restCell ?? true) {
      parts.push(field("Posición de la celda de descanso",""")

# ---------- stage class for gaze access ----------
rep(''' Access.setRest(false);stage.querySelector(':scope>[data-rest]')?.remove();''',
    ''' stage.classList.toggle('gaze-access',gazeMode(S.p.access.mode));
 Access.setRest(false);stage.querySelector(':scope>[data-rest]')?.remove();''')

# ---------- styles ----------
# The rest cell only takes room from the bands it actually covers.
a = s.index('.stage.has-rest-l .mentor,.stage.has-rest-tl .mentor'); b = s.index('body.gaze-resting .stage-main', a)
s = s[:a] + '''.stage.has-rest-l .task-band,.stage.has-rest-tl .mentor,.stage.has-rest-tl .task-band,.stage.has-rest-bl .controls,.stage.has-rest-bl.has-rest-size-l .task-band,.stage.has-rest-l:not(.task-banded) .stage-main,.stage.has-rest-tl:not(.task-banded) .stage-main,.stage.has-rest-bl:not(.task-banded) .stage-main{padding-left:var(--rest-room)!important}
.stage.has-rest-r .task-band,.stage.has-rest-tr .mentor,.stage.has-rest-tr .task-band,.stage.has-rest-br .controls,.stage.has-rest-br.has-rest-size-l .task-band,.stage.has-rest-r:not(.task-banded) .stage-main,.stage.has-rest-tr:not(.task-banded) .stage-main,.stage.has-rest-br:not(.task-banded) .stage-main{padding-right:var(--rest-room)!important}
/* CAST 0.6.15: larger writing keys with gaze access. */
.stage.gaze-access .writing-main .kbd:not(.fk-kbd){width:100%}
.stage.gaze-access .writing-main .kbd:not(.fk-kbd) .krow{flex-wrap:wrap;justify-content:center;gap:14px}
.stage.gaze-access .writing-main .kbd:not(.fk-kbd) .krow{--n:4}
.stage.gaze-access .writing-main .krow:has(>.key:nth-child(5)){--n:5}.stage.gaze-access .writing-main .krow:has(>.key:nth-child(6)){--n:6}.stage.gaze-access .writing-main .krow:has(>.key:nth-child(7)){--n:7}.stage.gaze-access .writing-main .krow:has(>.key:nth-child(8)){--n:8}
.stage.gaze-access .writing-main .kbd:not(.fk-kbd) .key{--gk:clamp(min(88px,11.5vh),min(calc((100cqw - (var(--n) - 1)*14px - 8px)/var(--n)),15vh),128px);width:var(--gk);min-width:var(--gk);height:var(--gk);font-size:calc(var(--gk)*.52);padding:0}
.stage.gaze-access .task-band:has(.fk-kbd){grid-template-columns:minmax(0,1fr);padding-left:clamp(14px,3vw,48px)}
.stage.gaze-access .task-band:has(.fk-kbd)>.task-identity{display:none}
@supports (width:1cqw){.stage.gaze-access .fk-kbd{--fk-key:min(88px,calc((100cqw - 90px)/10.75))}}
.stage.gaze-access .writing-main .fk-kbd .key{height:clamp(46px,8.6vh,80px);font-size:clamp(1.4rem,4.6vh,2.5rem)}
''' + s[b:]
open(path, 'w', encoding='utf-8').write(s)
print('patched', len(s))
