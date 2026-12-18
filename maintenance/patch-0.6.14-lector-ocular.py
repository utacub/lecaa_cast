#!/usr/bin/env python3
"""LECAA CAST 0.6.14: answer from the start, dwell fixes and active rest cell. Usage: patch_0614.py index.html"""
import sys
path = sys.argv[1]
s = open(path, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f'{n} matches (expected {count}) for: {old[:90]!r}'
    s = s.replace(old, new)

# ---------- Access layer ----------
rep('''  interval: 2.0, firstExtra: 1.0, cycles: 2, minPress: 0, lockout: 0.3, autoSelect: 2.5,
  key1: " ", key2: "Enter", clickAsSwitch: false, cueAudio: true,
};''', '''  interval: 2.0, firstExtra: 1.0, cycles: 2, minPress: 0, lockout: 0.3, autoSelect: 2.5,
  key1: " ", key2: "Enter", clickAsSwitch: false, cueAudio: true,
  // 0.6.14 gaze access: tolerance when the gaze leaves a cell, own dwell time for the control buttons (0 = same), rest cell.
  dwellGrace: 0.2, dwellCtl: 0, restCell: false, restPos: "br", restSize: "m",
};
const REST_POSITIONS = [["tl", "Arriba a la izquierda"], ["tr", "Arriba a la derecha"], ["l", "Centro a la izquierda"], ["r", "Centro a la derecha"], ["bl", "Abajo a la izquierda"], ["br", "Abajo a la derecha"]];
const REST_SIZES = [["s", "Pequeña"], ["m", "Mediana"], ["l", "Grande"]];
const gazeMode = m => m === "dwell" || m === "dwellswitch";''')
rep('''  keyDownAt: 0, lastPress: 0, dwellT: null, dwellEl: null,
  setConfig(c) { this.cfg = { ...ACCESS_DEFAULTS, ...c }; },''', '''  keyDownAt: 0, lastPress: 0, dwellT: null, dwellEl: null, dwellOut: 0, hoverEl: null, resting: false, onEarly: null, onRest: null,
  setConfig(c) { this.cfg = { ...ACCESS_DEFAULTS, ...c }; this.setRest(false); },''')
rep('''    for (const e of els) this.wire(e);
    this.level = null;''', '''    for (const e of els) this.wire(e);
    root.querySelectorAll("[data-rest]").forEach(e => this.wire(e)); // the rest cell is not a selectable element
    this.level = null;''')
rep('''      if (this.cfg.mode === "dwell") { ev.preventDefault(); return; } // dwell decides
      ev.preventDefault(); this.select(e);
    });
    e.addEventListener("pointerenter", () => {
      if (this.cfg.mode === "dwell" || this.cfg.mode === "dwellswitch") this.setFocus(e);
      if (this.cfg.mode === "dwell") this.startDwell(e);
    });
    e.addEventListener("pointerleave", () => { if (this.dwellEl === e) this.cancelDwell(); });
  },''', '''      if (this.cfg.mode === "dwell") { ev.preventDefault(); return; } // dwell decides
      ev.preventDefault();
      if (e.hasAttribute("data-rest")) { this.toggleRest(); return; }
      if (this.resting) return;
      this.select(e);
    });
    e.addEventListener("pointerenter", () => {
      this.hoverEl = e;
      if (this.resting && !e.hasAttribute("data-rest")) return;
      if (gazeMode(this.cfg.mode)) this.setFocus(e);
      if (this.cfg.mode === "dwell") this.startDwell(e);
    });
    e.addEventListener("pointerleave", () => { if (this.hoverEl === e) this.hoverEl = null; if (this.dwellEl === e) this.leaveDwell(); });
  },
  // When selection becomes possible again, an element that is already under the gaze starts its dwell.
  rearm() {
    const e = this.hoverEl, m = this.cfg.mode;
    if (!e || !gazeMode(m) || !e.isConnected || !this.root || !this.root.contains(e) || e.disabled || e.classList.contains("dim")) return;
    if (this.resting && !e.hasAttribute("data-rest")) return;
    this.setFocus(e); if (m === "dwell" && this.dwellEl !== e) this.startDwell(e);
  },
  // Short time without selections when a new screen appears, then rearm.
  settle(ms) {
    clearTimeout(this.lockTimer);
    if (!(ms > 0)) { this.locked = false; this.rearm(); return; }
    this.locked = true; this.lockTimer = setTimeout(() => { this.locked = false; this.rearm(); }, ms);
  },
  // ---- rest cell (gaze access): dwelling on it pauses gaze selection until it is dwelt on again ----
  setRest(on) {
    this.resting = !!on; this.cancelDwell();
    document.body.classList.toggle("gaze-resting", this.resting);
    document.querySelectorAll("[data-rest]").forEach(c => { c.classList.toggle("on", this.resting); c.setAttribute("aria-pressed", this.resting ? "true" : "false"); const l = c.querySelector(".rest-label"); if (l) l.textContent = this.resting ? "Continuar" : "Descanso"; });
    if (this.resting && this.focusedEl && !this.focusedEl.hasAttribute("data-rest")) { this.focusedEl.classList.remove("focused"); this.focusedEl = null; }
  },
  toggleRest() {
    this.setRest(!this.resting); Tone.play(this.resting ? "pause" : "resume");
    if (this.onRest) this.onRest(this.resting);
  },''')
rep('''    this.focusedEl = null; this.root = null; this.entries = []; this.suspended=false;this.pendingWhich=0;
  },
  resumePresentation() {
    if(!this.suspended)return;
    this.suspended=false;
    if(this.isScan())this.startScan(Math.max((this.cfg.interval||2)*1000,Feedback.gapMs()));
  },
  setFocus(e, isGroup) {
    if(this.suspended)return;''', '''    this.focusedEl = null; this.root = null; this.entries = []; this.suspended=false;this.pendingWhich=0;this.onEarly=null;
  },
  resumePresentation() {
    if(!this.suspended)return;
    this.suspended=false;
    if(this.isScan())this.startScan(Math.max((this.cfg.interval||2)*1000,Feedback.gapMs()));
    this.rearm();
  },
  setFocus(e, isGroup) {
    if(this.suspended&&!(e&&!isGroup&&e.hasAttribute("data-rest")))return;''')
rep('''  startDwell(e) {
    this.cancelDwell(); if (this.locked || this.suspended) return;
    this.dwellEl = e; const t0 = performance.now(), dur = this.cfg.dwell * 1000;
    const ring = h("span", { class: "dwell-ring" }); e.append(ring);
    const step = () => {
      if (this.dwellEl !== e) { ring.remove(); return; }
      const p = Math.min(1, (performance.now() - t0) / dur); ring.style.setProperty("--p", p);
      if (p >= 1) { ring.remove(); this.dwellEl = null; this.select(e); return; }
      this.dwellT = requestAnimationFrame(step);
    };
    this.dwellT = requestAnimationFrame(step);
  },
  cancelDwell() { if (this.dwellT) cancelAnimationFrame(this.dwellT); this.dwellT = null; if (this.dwellEl) this.dwellEl.querySelectorAll(".dwell-ring").forEach(r => r.remove()); this.dwellEl = null; },''', '''  startDwell(e) {
    const rest = e.hasAttribute("data-rest");
    if (this.dwellEl === e) { this.dwellOut = 0; return; } // the gaze came back within the tolerance
    this.cancelDwell(); if (!rest && (this.locked || this.suspended || this.resting)) return;
    this.dwellEl = e; this.dwellOut = 0;
    // Only the time spent inside the cell counts; the control buttons can have their own dwell time.
    const dur = ((e.classList.contains("ctl") && this.cfg.dwellCtl) || this.cfg.dwell) * 1000, grace = (this.cfg.dwellGrace || 0) * 1000;
    let acc = 0, last = performance.now();
    const ring = h("span", { class: "dwell-ring" }); e.append(ring);
    const step = () => {
      if (this.dwellEl !== e) { ring.remove(); return; }
      const now = performance.now();
      if (this.dwellOut) { if (now - this.dwellOut > grace) { this.cancelDwell(); return; } }
      else acc += now - last;
      last = now;
      const p = Math.min(1, acc / dur); ring.style.setProperty("--p", p);
      if (p >= 1) { ring.remove(); this.dwellEl = null; this.dwellT = null; if (rest) this.toggleRest(); else this.select(e); return; }
      this.dwellT = requestAnimationFrame(step);
    };
    this.dwellT = requestAnimationFrame(step);
  },
  // The gaze left the cell: keep the progress for the tolerance time (dwellGrace), then cancel.
  leaveDwell() { if (this.cfg.dwellGrace > 0) this.dwellOut = performance.now(); else this.cancelDwell(); },
  cancelDwell() { if (this.dwellT) cancelAnimationFrame(this.dwellT); this.dwellT = null; if (this.dwellEl) this.dwellEl.querySelectorAll(".dwell-ring").forEach(r => r.remove()); this.dwellEl = null; this.dwellOut = 0; },''')
rep('''    if (now - this.lastPress < this.cfg.lockout * 1000 || this.locked || this.suspended) return;
    this.lastPress = now;
    const m = this.cfg.mode;
    if (m === "dwellswitch") { if (this.focusedEl) this.select(this.focusedEl); return; }''', '''    if (now - this.lastPress < this.cfg.lockout * 1000) return;
    const m = this.cfg.mode;
    // Gaze to focus and switch to select: the switch also turns the rest cell on and off.
    if (m === "dwellswitch" && this.focusedEl && this.focusedEl.hasAttribute("data-rest")) { this.lastPress = now; this.toggleRest(); return; }
    if (this.resting) return;
    // While the task is being presented, a switch press goes to the task (answer the option being named, or skip the narration).
    if (this.suspended && this.onEarly && !this.locked) { this.lastPress = now; this.onEarly(which); return; }
    if (this.locked || this.suspended) return;
    this.lastPress = now;
    if (m === "dwellswitch") { if (this.focusedEl) this.select(this.focusedEl); return; }''')
rep('''  select(e) {
    if (this.locked || this.suspended || !e || e.disabled) return;
    this.stats.sels++;''', '''  select(e) {
    if (this.locked || this.suspended || this.resting || !e || e.disabled) return;
    this.stats.sels++;''')

# ---------- rest cell on the student stage ----------
rep('''function mountStage(nodes) {
  const app = $("#app"); app.replaceChildren();
  const { stage, main } = stageShell();
  main.append(...nodes);''', '''// Rest cell for gaze access (0.6.14). Position and size are chosen by the adult in the Access tab.
function restCell(p) {
  const a = p.access || {};
  if (!a.restCell || !gazeMode(a.mode)) return null;
  const pos = REST_POSITIONS.some(x => x[0] === a.restPos) ? a.restPos : "br", size = REST_SIZES.some(x => x[0] === a.restSize) ? a.restSize : "m";
  return h("button", { class: "rest-cell rest-" + pos + " rest-size-" + size, type: "button", "data-rest": "", "data-pos": pos, "data-size": size, "aria-pressed": "false", "aria-label": "Celda de descanso: pausa o reanuda la selección con la mirada" },
    h("span", { class: "rest-icon rest-icon-off", "aria-hidden": "true" }, icon("pause")), h("span", { class: "rest-icon rest-icon-on", "aria-hidden": "true" }, icon("play")), h("span", { class: "rest-label" }, "Descanso"));
}
function mountStage(nodes) {
  const app = $("#app"); app.replaceChildren();
  const { stage, main } = stageShell();
  main.append(...nodes);''')
# The effective mountStage is the later declaration, which keeps the same stage during the session.
rep(''' Access.locked=false;clearTimeout(Access.lockTimer);Access.stats={sels:0,cycles:0};
 return{stage,main,ctl};''', ''' Access.locked=false;clearTimeout(Access.lockTimer);Access.stats={sels:0,cycles:0};
 Access.setRest(false);stage.querySelector(':scope>[data-rest]')?.remove();stage.classList.remove(...[...stage.classList].filter(c=>c.startsWith('has-rest')));
 const rest=restCell(S.p);if(rest){stage.append(rest);stage.classList.add('has-rest','has-rest-'+rest.dataset.pos,'has-rest-size-'+rest.dataset.size);}
 return{stage,main,ctl};''')

# ---------- Access settings ----------
rep('''  if (m === "dwell") parts.push(field("Tiempo de fijación (segundos)", num(a.dwell, 0.3, 5, 0.1, v => set("dwell", v, "tiempo de fijación")), "Cuánto tiempo debe mirar un elemento para seleccionarlo."));''', '''  if (m === "dwell") parts.push(field("Tiempo de fijación (segundos)", num(a.dwell, 0.3, 5, 0.1, v => set("dwell", v, "tiempo de fijación")), "Cuánto tiempo debe mirar un elemento para seleccionarlo."));
  if (m === "dwell") parts.push(field("Margen al salir de la celda (segundos)", num(a.dwellGrace ?? 0.2, 0, 1, 0.05, v => set("dwellGrace", v, "margen al salir de la celda")), "Si la mirada sale un instante de la celda y vuelve dentro de este tiempo, la fijación continúa donde estaba. 0 = sin margen."));
  if (m === "dwell") parts.push(field("Tiempo de fijación en los botones de control (segundos)", num(a.dwellCtl || 0, 0, 5, 0.1, v => set("dwellCtl", v, "tiempo de fijación en los botones de control")), "Para «Repetir», «Pausa», «Ayuda» y «Terminar». 0 = el mismo tiempo que en las respuestas."));
  if (gazeMode(m)) {
    parts.push(chk("Mostrar una celda de descanso", !!a.restCell, v => { set("restCell", v, "celda de descanso"); rerender(); }));
    parts.push(h("p", { class: "muted", style: "font-size:13px;margin:0" }, m === "dwell" ? "Cuando el alumno fija la mirada en la celda de descanso, la mirada deja de seleccionar y puede mirar la pantalla con calma. Para continuar, vuelve a fijar la mirada en la celda." : "Cuando el alumno mira la celda de descanso y pulsa, la mirada deja de enfocar y el pulsador deja de seleccionar. Para continuar, vuelve a mirar la celda y pulsa."));
    if (a.restCell) {
      parts.push(field("Posición de la celda de descanso", sel(a.restPos || "br", REST_POSITIONS, v => set("restPos", v, "posición de la celda de descanso"))));
      parts.push(field("Tamaño de la celda de descanso", sel(a.restSize || "m", REST_SIZES, v => set("restSize", v, "tamaño de la celda de descanso"))));
    }
  }''')

# ---------- Presentation settings ----------
rep('''chk('Nombrar las cuatro imágenes de T9 antes de responder',s.nameImages!==false,v=>set('nameImages',v)),chk('Reducir transiciones',s.reduceMotion,v=>set('reduceMotion',v)),chk('Mostrar «Acabar»'
''' .rstrip('\n'), '''chk('Nombrar las cuatro imágenes de T9 antes de responder',s.nameImages!==false,v=>set('nameImages',v)),h('div',{class:'stack'},chk('Obligar a escuchar todo el enunciado y todas las opciones antes de responder',s.waitPresentation===true,v=>set('waitPresentation',v)),h('p',{class:'muted',style:'font-size:12px;margin:0'},'Desactivado: el alumno puede responder desde el principio, con cualquier acceso, y la locución se interrumpe al responder. Activado: no se puede seleccionar nada hasta que termina la presentación.')),chk('Reducir transiciones',s.reduceMotion,v=>set('reduceMotion',v)),chk('Mostrar «Acabar»'
'''.rstrip('\n'))
rep('''p.plan.options||4,p.pres.recordedVoice,p.pres.guideEnabled?p.pres.guide:null,!!p.plan.seseo,!!p.plan.distinguishesLLY]);''',
    '''p.plan.options||4,p.pres.recordedVoice,p.pres.guideEnabled?p.pres.guide:null,!!p.plan.seseo,!!p.plan.distinguishesLLY].concat(p.pres.waitPresentation===true?['wait']:[]));''')

# ---------- trial: answer from the start ----------
rep(''' const current=()=>!done&&S===ses&&!ses.ended;
 const live=run=>current()&&!ses.paused&&run===epoch;
 const allowed=()=>current()&&!ses.paused&&!busy&&!Access.suspended;''', ''' const current=()=>!done&&S===ses&&!ses.ended;
 const live=run=>current()&&!ses.paused&&run===epoch;
 // 0.6.14: unless the adult asks to wait, any learner action during the presentation interrupts it and is carried out.
 const waitAll=p.pres.waitPresentation===true,shown=Date.now();
 let presenting=false,named=null,namedCount=0,early=null,restAt=0,restMs=0;
 function skip(){
  if(!presenting)return;
  presenting=false;epoch++;Voice.stop();LetterHighlights.clear();busy=false;interrupted=null;initial=false;
  early={heard:namedCount,after:Date.now()-shown};event('early',early);
  Access.onEarly=null;Access.resumePresentation();
 }
 // Switch press during the presentation: it selects the option being named; otherwise it skips the narration and scanning starts.
 function earlyPress(which){
  if(!presenting||!current()||ses.paused)return;
  const t=named,m=p.access.mode;
  if(t&&!(m==='step2'&&which===1)){Access.stats.sels++;t._act(t);return;}
  skip();clearTimeout(Access.timer);Access.advance(m==='auto');
 }
 const allowed=()=>{if(presenting&&current()&&!ses.paused)skip();return current()&&!ses.paused&&!busy&&!Access.suspended;};''')
rep('''  timer=setTimeout(async()=>{timer=null;if(!current()||TaskSupport.mode(p)==='manual')return;if(ses.paused||busy)return schedule();''',
    '''  timer=setTimeout(async()=>{timer=null;if(!current()||TaskSupport.mode(p)==='manual')return;if(ses.paused||busy||Access.resting)return schedule();''')
rep('''rt:t0?Date.now()-t0:0,listens,''', '''rt:t0?Date.now()-t0:0,early:early||undefined,waitPresentation:waitAll||undefined,restMs:restMs+(restAt?Date.now()-restAt:0)||undefined,listens,''')
rep(''' ses.pauseTrial=()=>{event('pause');stop();epoch++;busy=false;typedReading=false;LetterHighlights.clear();};
 ses.resumeTrial=()=>{event('resume');if(!current())return;if(initial){interrupted=null;Access.suspended=true;present();}else if(interrupted){const action=interrupted;interrupted=null;perform(action).then(restart);}else restart();};
 ses.trialCue=c=>busy||done?Promise.resolve():Voice.say(c,{volume:.7});bindStage(ses.trialCue,{suspend:true});
 async function present(){
  const run=++epoch;busy=true;Access.locked=true;const ok=()=>live(run);
  try{''', ''' ses.pauseTrial=()=>{event('pause');stop();epoch++;busy=false;presenting=false;named=null;typedReading=false;LetterHighlights.clear();};
 ses.resumeTrial=()=>{event('resume');if(!current())return;if(initial){interrupted=null;Access.suspended=waitAll||Access.isScan();present();}else if(interrupted){const action=interrupted;interrupted=null;perform(action).then(restart);}else restart();};
 // With scanning, the presentation itself is the scan until it ends or a switch press interrupts it.
 ses.trialCue=c=>busy||done?Promise.resolve():Voice.say(c,{volume:.7});bindStage(ses.trialCue,{suspend:waitAll||Access.isScan()});
 Access.onRest=on=>{if(!current())return;event(on?'rest':'rest_end');if(on)restAt=Date.now();else if(restAt){restMs+=Date.now()-restAt;restAt=0;}};
 async function present(){
  const run=++epoch;busy=true;named=null;namedCount=0;const ok=()=>live(run);
  if(waitAll){presenting=false;Access.locked=true;}
  else{presenting=true;Access.onEarly=earlyPress;Access.settle(p.access.mode==='dwell'?Math.max(300,(p.access.postSelect||1)*1000):0);if(fkInput)fkInput.focus({preventScroll:true});}
  try{''')
rep('''    for(const t of tiles){if(!ok())return;t.classList.add('hint');try{await Voice.say([t.dataset.cue||t.dataset.v]);}finally{t.classList.remove('hint');}if(!ok())return;if(t!==tiles.at(-1)&&!(await Voice.waitBetween()))return;}
   }
   if(!ok())return;initial=false;t0=Date.now();Access.resumePresentation();if(fkInput)fkInput.focus({preventScroll:true});
  }finally{preview||=Voice.failureCount!==baseFailures;if(run===epoch){busy=false;Access.locked=false;if(ok())schedule();}}''',
    '''    for(const t of tiles){if(!ok())return;t.classList.add('hint');named=t;namedCount++;try{await Voice.say([t.dataset.cue||t.dataset.v]);}finally{t.classList.remove('hint');if(named===t)named=null;}if(!ok())return;if(t!==tiles.at(-1)&&!(await Voice.waitBetween()))return;}
   }
   if(!ok())return;initial=false;presenting=false;Access.onEarly=null;t0=Date.now();if(waitAll)Access.settle(0);Access.resumePresentation();if(fkInput)fkInput.focus({preventScroll:true});
  }finally{preview||=Voice.failureCount!==baseFailures;if(run===epoch){busy=false;if(waitAll)Access.settle(0);if(ok())schedule();}}''')

# ---------- styles ----------
CSS = '''
/* CAST 0.6.14: rest cell for gaze access. */
.rest-cell{--rest:7.5rem;--depth:color-mix(in srgb,var(--ink) 14%,transparent);position:absolute;z-index:6;width:var(--rest);height:var(--rest);display:grid;place-content:center;justify-items:center;gap:6px;padding:8px;border:1px solid var(--line);border-radius:18px;background:var(--surface,#fff);color:var(--ink);font-family:var(--font-learn,inherit);font-size:clamp(.85rem,calc(var(--rest)*.14),1.15rem);font-weight:400;line-height:1.1;cursor:pointer;box-shadow:inset 0 1px 0 #ffffff80,0 4px 0 var(--depth)}
.rest-cell.rest-size-s{--rest:5.5rem}.rest-cell.rest-size-l{--rest:10rem}
.rest-cell .rest-icon{color:var(--accent)}
.rest-cell .svg-icon,.rest-cell .svg-icon svg{display:block;width:calc(var(--rest)*.3);height:calc(var(--rest)*.3)}
.rest-cell .rest-icon-on{display:none}.rest-cell.on .rest-icon-on{display:block}.rest-cell.on .rest-icon-off{display:none}
.rest-cell.on{background:var(--mint,#e3efeb);border-color:var(--accent);box-shadow:inset 0 0 0 2px var(--accent),0 4px 0 var(--depth)}
.rest-cell.rest-tl{top:12px;left:12px}.rest-cell.rest-tr{top:12px;right:12px}
.rest-cell.rest-l{top:50%;left:12px;translate:0 -50%}.rest-cell.rest-r{top:50%;right:12px;translate:0 -50%}
.rest-cell.rest-bl{bottom:16px;left:12px}.rest-cell.rest-br{bottom:16px;right:12px}
/* The coloured bands keep the full width; only their content leaves room for the cell. */
.stage.has-rest{--rest-room:calc(7.5rem + 24px)}.stage.has-rest-size-s{--rest-room:calc(5.5rem + 24px)}.stage.has-rest-size-l{--rest-room:calc(10rem + 24px)}
.stage.has-rest-l .mentor,.stage.has-rest-tl .mentor,.stage.has-rest-bl .mentor,.stage.has-rest-l .task-band,.stage.has-rest-tl .task-band,.stage.has-rest-bl .task-band,.stage.has-rest-l .controls,.stage.has-rest-tl .controls,.stage.has-rest-bl .controls,.stage.has-rest-l:not(.task-banded) .stage-main,.stage.has-rest-tl:not(.task-banded) .stage-main,.stage.has-rest-bl:not(.task-banded) .stage-main{padding-left:var(--rest-room)!important}
.stage.has-rest-r .mentor,.stage.has-rest-tr .mentor,.stage.has-rest-br .mentor,.stage.has-rest-r .task-band,.stage.has-rest-tr .task-band,.stage.has-rest-br .task-band,.stage.has-rest-r .controls,.stage.has-rest-tr .controls,.stage.has-rest-br .controls,.stage.has-rest-r:not(.task-banded) .stage-main,.stage.has-rest-tr:not(.task-banded) .stage-main,.stage.has-rest-br:not(.task-banded) .stage-main{padding-right:var(--rest-room)!important}
body.gaze-resting .stage-main,body.gaze-resting .controls{opacity:.72}
'''
# last style sheet of the page, just before the main script
i = s.rindex('</style>', 0, s.index('<script>'))
s = s[:i] + CSS + s[i:]



# ---------- second round (2026-12-18): no spoken option on focus; time indicator as a growing layer ----------
# The name of an answer option is no longer a focus cue (gaze or scanning); it is only used when the options are named.
rep(""",'data-cue':it.cueOptions?o.cue||o.value:null},o.node);""", """,'data-name':it.cueOptions?o.cue||o.value:null},o.node);""", 2)
rep("""await Voice.say([t.dataset.cue||t.dataset.v]);""", """await Voice.say([t.dataset.name||t.dataset.v]);""")
rep("""  dwellGrace: 0.2, dwellCtl: 0, restCell: false, restPos: "br", restSize: "m",
};""", """  dwellGrace: 0.2, dwellCtl: 0, restCell: false, restPos: "br", restSize: "m", fillColor: "amber",
};
// Colours of the time indicator, taken from the palette of the application.
const FILL_COLORS = [["amber", "Ámbar", "#c47c06"], ["teal", "Verde azulado", "#17676b"], ["blue", "Azul", "#0a6c8f"], ["green", "Verde", "#24674e"], ["coral", "Coral", "#cd6048"], ["slate", "Gris", "#536a6d"]];
const fillColor = k => (FILL_COLORS.find(c => c[0] === k) || FILL_COLORS[0])[2];""")
rep("""  setConfig(c) { this.cfg = { ...ACCESS_DEFAULTS, ...c }; this.setRest(false); },""",
    """  setConfig(c) { this.cfg = { ...ACCESS_DEFAULTS, ...c }; this.setRest(false); document.documentElement.style.setProperty("--dwell-fill", fillColor(this.cfg.fillColor)); },
  // Time indicator while scanning: a layer grows from left to right over the focused element (or group) and is complete when the time ends.
  scanFill(entry, ms) {
    this.clearScanFill(); if (!entry || !(ms > 0)) return;
    const hosts = entry.group ? (entry.box ? [entry.box] : entry.group.map(x => x.box).filter(Boolean)) : [entry];
    for (const host of hosts) {
      const f = h("span", { class: "dwell-fill scan" }); host.classList.add("fill-host"); host.append(f);
      f.animate([{ clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0 0 0)" }], { duration: ms, easing: "linear", fill: "forwards" });
    }
  },
  clearScanFill() { document.querySelectorAll(".dwell-fill.scan").forEach(f => { f.parentElement?.classList.remove("fill-host"); f.remove(); }); },""")
rep("""    this.focusedEl = null; this.root = null; this.entries = []; this.suspended=false;this.pendingWhich=0;this.onEarly=null;""",
    """    this.clearScanFill();
    this.focusedEl = null; this.root = null; this.entries = []; this.suspended=false;this.pendingWhich=0;this.onEarly=null;""")
rep("""    if(this.suspended&&!(e&&!isGroup&&e.hasAttribute("data-rest")))return;""",
    """    if(this.suspended&&!(e&&!isGroup&&e.hasAttribute("data-rest")))return;
    this.clearScanFill();""")
rep("""    const mode=this.cfg.mode;
    if(mode==="auto"||mode==="step1"){""", """    const mode=this.cfg.mode;
    if(mode==="auto"||mode==="step1"){
      this.scanFill(cur,(mode==="auto"?this.cfg.interval:this.cfg.autoSelect)*1000+extra);""")
rep("""    this.stats.sels++;
    this.cancelDwell(); clearTimeout(this.timer);""", """    this.stats.sels++;
    this.cancelDwell(); clearTimeout(this.timer); this.clearScanFill();""")
rep("""    const ring = h("span", { class: "dwell-ring" }); e.append(ring);
    const step = () => {
      if (this.dwellEl !== e) { ring.remove(); return; }
      const now = performance.now();""", """    const ring = h("span", { class: "dwell-fill" }); e.append(ring);
    const step = () => {
      if (this.dwellEl !== e) { ring.remove(); return; }
      const now = performance.now();""")
rep("""      const p = Math.min(1, acc / dur); ring.style.setProperty("--p", p);
      if (p >= 1) { ring.remove(); this.dwellEl = null; this.dwellT = null;""", """      const p = Math.min(1, acc / dur); ring.style.setProperty("--p", p); ring.style.clipPath = "inset(0 " + (100 - p * 100) + "% 0 0)";
      if (p >= 1) { ring.remove(); this.dwellEl = null; this.dwellT = null;""")
rep("""this.dwellEl.querySelectorAll(".dwell-ring").forEach(r => r.remove()); this.dwellEl = null; this.dwellOut = 0; },""",
    """this.dwellEl.querySelectorAll(".dwell-fill").forEach(r => r.remove()); this.dwellEl = null; this.dwellOut = 0; },""")
rep("""  if (gazeMode(m)) {
    parts.push(chk("Mostrar una celda de descanso",""", """  if (m === "dwell" || m === "auto" || m === "step1") {
    const swatch = h("span", { "aria-hidden": "true", style: "display:inline-block;width:72px;height:28px;border-radius:8px;border:1px solid var(--line);background:linear-gradient(90deg," + fillColor(a.fillColor) + "61 60%,#fff 60%)" });
    parts.push(field("Color del indicador de tiempo", h("span", { class: "row", style: "gap:10px;flex-wrap:nowrap" }, sel(a.fillColor || "amber", FILL_COLORS.map(c => [c[0], c[1]]), v => { set("fillColor", v, "color del indicador de tiempo"); rerender(); }), swatch), m === "dwell" ? "Mientras el alumno mira una celda, una capa semitransparente crece de izquierda a derecha y se completa cuando termina el tiempo de fijación." : "Mientras un elemento está enfocado, una capa semitransparente crece de izquierda a derecha y se completa cuando termina su tiempo."));
  }
  if (gazeMode(m)) {
    parts.push(chk("Mostrar una celda de descanso",""")
i = s.rindex('</style>', 0, s.index('<script>'))
s = s[:i] + """.dwell-fill{position:absolute;inset:0;border-radius:inherit;background:var(--dwell-fill,#c47c06);opacity:.38;clip-path:inset(0 100% 0 0);pointer-events:none;z-index:4}
.fill-host{position:relative}
""" + s[i:]


# ---------- third round (2026-12-18): selection frame and time layer are optional, alone or together ----------
# null = default for the access mode: scanning shows the frame only, gaze with dwell shows the layer only.
rep("""restSize: "m", fillColor: "amber",
};""", """restSize: "m", fillColor: "amber", frame: null, fill: null,
};""")
rep("""  clearScanFill() {""", """  showFrame() { return this.cfg.frame ?? this.cfg.mode !== "dwell"; },
  showFill() { return this.cfg.fill ?? this.cfg.mode === "dwell"; },
  clearScanFill() {""")
rep("""    this.clearScanFill(); if (!entry || !(ms > 0)) return;""", """    this.clearScanFill(); if (!entry || !(ms > 0) || !this.showFill()) return;""")
rep("""(e.box ? [e.box] : e.group.map(x => x.box).filter(Boolean)).forEach(b => b.classList.add("group-focused")); if (this.cfg.cueAudio""",
    """if (this.showFrame()) (e.box ? [e.box] : e.group.map(x => x.box).filter(Boolean)).forEach(b => b.classList.add("group-focused")); if (this.cfg.cueAudio""")
rep("""    this.focusedEl = e; e.classList.add("focused");""", """    this.focusedEl = e; if (this.showFrame()) e.classList.add("focused");""")
rep("""    const ring = h("span", { class: "dwell-fill" }); e.append(ring);""", """    const ring = h("span", { class: "dwell-fill", hidden: !this.showFill() }); e.append(ring);""")
rep("""v => { set("mode", v, "mode"); rerender(); })),
  ];""", """v => { set("mode", v, "mode"); a.frame = null; a.fill = null; rerender(); })),
  ];
  // Selection frame and time layer: each can be shown alone or both together; changing the access mode restores its default.
  const timed = m === "dwell" || m === "auto" || m === "step1";
  const frameOn = a.frame ?? m !== "dwell", fillOn = timed && (a.fill ?? m === "dwell");""")
rep("""  if (m === "dwell" || m === "auto" || m === "step1") {
    const swatch""", """  if (m !== "direct") parts.push(chk("Mostrar el marco de selección en el elemento enfocado", frameOn, v => { set("frame", v, "marco de selección"); if (!v && timed && !fillOn) set("fill", true, "capa de tiempo"); rerender(); }));
  if (timed) parts.push(chk("Mostrar el tiempo con una capa semitransparente que crece de izquierda a derecha", fillOn, v => { set("fill", v, "capa de tiempo"); if (!v && !frameOn) set("frame", true, "marco de selección"); rerender(); }));
  if (m !== "direct") parts.push(h("p", { class: "muted", style: "font-size:13px;margin:0" }, "Se pueden mostrar por separado o juntos. Por defecto, el barrido muestra solo el marco y la mirada con tiempo de fijación solo la capa."));
  if (fillOn) {
    const swatch""")
rep(""".dwell-fill{position:absolute;""", """.dwell-fill[hidden]{display:none}
.dwell-fill{position:absolute;""")

open(path, 'w', encoding='utf-8').write(s)
print('patched', len(s))
