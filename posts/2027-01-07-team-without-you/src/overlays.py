"""Clean text overlays (transparent 1080x1920) for the team-without-you text Reel. No stickers."""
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
L["b1"]=scrim(200,700,.70)+txt("If your team<br>falls apart when<br>you <em>leave...</em>",340,112)
L["b2"]=scrim(200,640,.70)+txt("That's not loyalty.<br><em>That's a gap<br>you built.</em>",340,104)
L["b3"]=scrim(200,860,.72)+txt("Clear owners.<br>Clear standards.<br>Real decisions.<br><em>Coaching,<br>not rescuing.</em>",340,96)
L["b4"]=txt("The goal is a team<br>that doesn't need you<br><em>in the room.</em>",340,86)
L["b5"]=scrim(200,820,.72)+txt("Send this to<br>the manager who<br>never takes<br><em>a day off.</em>",340,100)
L["c1"]=txt("If your team<br>falls apart<br>when you <em>leave...</em>",0,112,90,880)
if __name__=="__main__":
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1920})
        for k in (sys.argv[1:] or L):
            f=OUT/f"{k}.html"; f.write_text("<html><head>"+HEAD+"</head><body>"+L[k]+"</body></html>")
            pg.goto(f"file://{f}"); pg.wait_for_timeout(400)
            print(k, pg.evaluate("(()=>{const r=document.createRange();r.selectNodeContents(document.querySelector('.m'));const b=[...r.getClientRects()];return [Math.round(Math.min(...b.map(x=>x.left))),Math.round(Math.min(...b.map(x=>x.top))),Math.round(Math.max(...b.map(x=>x.right))),Math.round(Math.max(...b.map(x=>x.bottom)))]})()"))
            pg.screenshot(path=str(OUT/f"{k}.png"),omit_background=True)
        b.close()
