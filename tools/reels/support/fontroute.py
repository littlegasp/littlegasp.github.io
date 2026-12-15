"""Serves the site's Google Fonts from local @fontsource files during recordings (the cloud sandbox can't reach Google Fonts).
Install the fonts once: see setup.sh. Recreated 15 Dec 2026."""
import os
F="/tmp/claude-0/fonts/node_modules/@fontsource/"
FACES=[("Cormorant Garamond","cormorant-garamond",w,s) for w in (500,600) for s in ("normal","italic")]+\
      [("Figtree","figtree",w,"normal") for w in (400,600,700)]+[("DM Serif Display","dm-serif-display",400,"normal"),("DM Serif Display","dm-serif-display",400,"italic"),("Caprasimo","caprasimo",400,"normal"),("Nanum Pen Script","nanum-pen-script",400,"normal"),("Rozha One","rozha-one",400,"normal"),("Kalam","kalam",400,"normal"),("Caveat","caveat",500,"normal"),("Caveat","caveat",700,"normal")]
CSS="".join(f"@font-face{{font-family:'{n}';font-style:{s};font-weight:{w};font-display:swap;src:url(https://fonts.gstatic.com/x/{d}-latin-{w}-{s}.woff2) format('woff2')}}\n" for n,d,w,s in FACES)
def install(pg):
    pg.route("https://fonts.googleapis.com/**", lambda r: r.fulfill(status=200, content_type="text/css", body=CSS))
    def gs(r):
        name=r.request.url.rsplit("/",1)[1]; d=name.split("-latin-")[0]
        path=F+d+"/files/"+name
        if os.path.exists(path): r.fulfill(status=200, content_type="font/woff2", body=open(path,"rb").read())
        else: r.abort()
    pg.route("https://fonts.gstatic.com/**", gs)
