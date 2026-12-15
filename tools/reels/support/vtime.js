// Virtual clock for frame-by-frame reel recording (recreated 15 Dec 2026; the original lived only in /tmp).
// Injected with context.add_init_script(); the recorder calls __vt.advance(ms) in every frame before each screenshot,
// so timers, requestAnimationFrame, performance.now(), Date.now() and CSS/Web animations all move in fixed steps.
(()=>{ if (window.__vt) return;
 let now = 0; const perfBase = performance.now(), dateBase = Date.now();
 const timers = new Map(); let tid = 1; const rafs = new Map(); let rid = 1;
 window.setTimeout = (fn, ms = 0, ...a) => { const id = tid++; timers.set(id, { t: now + Math.max(0, +ms || 0), fn, a, iv: 0 }); return id; };
 window.setInterval = (fn, ms = 0, ...a) => { const id = tid++; ms = Math.max(1, +ms || 0); timers.set(id, { t: now + ms, fn, a, iv: ms }); return id; };
 window.clearTimeout = window.clearInterval = id => timers.delete(id);
 window.requestAnimationFrame = fn => { const id = rid++; rafs.set(id, fn); return id; };
 window.cancelAnimationFrame = id => rafs.delete(id);
 performance.now = () => perfBase + now;
 const RealDate = Date;
 class VDate extends RealDate { constructor(...a){ if (a.length) super(...a); else super(dateBase + now); } static now(){ return dateBase + now; } }
 window.Date = VDate;
 function run(fn, a){ try { typeof fn === "function" ? fn(...a) : eval(fn); } catch (e) { console.error(e); } }
 window.__vt = {
  now: () => now,
  advance(ms){
   const end = now + ms;
   for (;;) {            // fire due timers in time order
    let next = null;
    for (const [id, t] of timers) if (t.t <= end && (!next || t.t < next[1].t)) next = [id, t];
    if (!next) break;
    const [id, t] = next; now = Math.max(now, t.t);
    if (t.iv) t.t += t.iv; else timers.delete(id);
    run(t.fn, t.a);
   }
   now = end;
   const list = [...rafs.values()]; rafs.clear();
   for (const fn of list) run(fn, [performance.now()]);
   try { for (const an of document.getAnimations()) { if (an.playState !== "finished") { an.pause(); an.currentTime = (an.currentTime || 0) + ms; } } } catch (e) {}
  }
 };
})();
