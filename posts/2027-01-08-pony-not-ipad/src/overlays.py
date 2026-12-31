"""Clean text overlays (transparent 1080x1920) for the pony-not-iPad text Reel (Jan 8). No stickers."""
import sys, pathlib
from playwright.sync_api import sync_playwright
W = pathlib.Path(__file__).resolve().parent
F = f"file://{W}/node_modules/@fontsource/"
OUT = W / "layers"; OUT.mkdir(exist_ok=True)
BONE="#EEE6DD"; LCOG="#BC8763"
HEAD = f"""<style>
@font-face{{font-family:'DM Serif Display';src:url('{F}dm-serif-display/files/dm-serif-display-latin-400-normal.woff2')}}
@font-face{{font-family:'DM Serif Display';font-style:italic;src:url('{F}dm-serif-display/files/dm-serif-display-latin-400-italic.woff2')}}
html,body{{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden}}
.dm{{font-family:'DM Serif Display';line-height:1.08;white-space:nowrap;color:{BONE};text-shadow:0 2px 18px rgba(20,12,6,.6),0 1px 3px rgba(20,12,6,.55)}}
em{{font-style:italic;color:{LCOG}}}
.scrim{{position:absolute;left:0;width:1080px}}
</style>"""
def scrim(top,h,a=0.66,col="47,34,24"):
    return (f'<div class="scrim" style="top:{top}px;height:{h}px;background:linear-gradient(180deg,'
            f'rgba({col},0) 0%,rgba({col},{a}) 26%,rgba({col},{a}) 74%,rgba({col},0) 100%)"></div>')
def txt(html,top,size,left=80,width=860):
    return (f'<div class="dm" style="position:absolute;left:{left}px;top:{top}px;width:{width}px;'
            f'font-size:{size}px"><span class="m" style="display:inline-block">{html}</span></div>')
L={}
L["b1"]=scrim(180,600,.80)+txt("Get them a pony,<br><em>not an iPad.</em>",340,110)
L["b2"]=scrim(180,600,.78)+txt("An iPad keeps<br>them <em>quiet.</em>",340,116)
L["b3"]=scrim(180,860,.80)+txt("A pony teaches<br>patience,<br>consequences<br>and how to haul<br><em>a feed bag.</em>",340,100)
L["b4"]=scrim(180,680,.80)+txt("No warranty.<br>Just mud, vet bills<br><em>and character.</em>",340,100)
L["c1"]=txt("Get them<br>a pony,<br><em style=\"color:#EEE6DD\">not an iPad.</em>",0,128,90,880)
if __name__=="__main__":
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1920})
        for k in (sys.argv[1:] or L):
            f=OUT/f"{k}.html"; f.write_text("<html><head>"+HEAD+"</head><body>"+L[k]+"</body></html>")
            pg.goto(f"file://{f}"); pg.wait_for_timeout(400)
            print(k, pg.evaluate("(()=>{const r=document.createRange();r.selectNodeContents(document.querySelector('.m'));const b=[...r.getClientRects()];return [Math.round(Math.min(...b.map(x=>x.left))),Math.round(Math.min(...b.map(x=>x.top))),Math.round(Math.max(...b.map(x=>x.right))),Math.round(Math.max(...b.map(x=>x.bottom)))]})()"))
            pg.screenshot(path=str(OUT/f"{k}.png"),omit_background=True)
        b.close()
