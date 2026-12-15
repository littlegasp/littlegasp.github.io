# exec()'d by rec-<design>.py: records a design's homepage showcase run (?autoplay=1) until it posts lg-autoplay-done.
# Recreated 15 Dec 2026. Note: the template posts to location.origin (:8765) but the host is on :8766, so the
# done message may not arrive; the loop then stops at its frame limit and you trim the end in the edit.
rec[0]=False
pg.evaluate("window.__done=0;addEventListener('message',e=>{if(e.data&&e.data.type==='lg-autoplay-done')window.__done=1})")
pg.evaluate(f"document.getElementById('f').src='http://localhost:8765/{AUTOKEY}/?autoplay=1'")
for _ in range(60): step(False); time.sleep(.05)
time.sleep(2)
for _ in range(10): step(False)
rec[0]=True
n=0
while not pg.evaluate("window.__done") and n<30*130: step(); n+=1
W(600)
