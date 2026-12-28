"""Clean text overlays (transparent 1080x1920) for the Disney wife text Reel. No stickers."""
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
.dm{{font-family:'DM Serif Display';line-height:1.08;color:{BONE};text-shadow:0 2px 18px rgba(20,12,6,.6),0 1px 3px rgba(20,12,6,.55)}}
em{{font-style:italic;color:{LCOG}}}
.scrim{{position:absolute;left:0;width:1080px}}
</style>"""
def scrim(top,h,a=0.62,col="47,34,24"):
    return (f'<div class="scrim" style="top:{top}px;height:{h}px;background:linear-gradient(180deg,'
            f'rgba({col},0) 0%,rgba({col},{a}) 28%,rgba({col},{a}) 72%,rgba({col},0) 100%)"></div>')
def txt(html,top,size,align="left",left=90,width=830):
    return (f'<div class="dm" style="position:absolute;left:{left}px;top:{top}px;width:{width}px;'
            f'font-size:{size}px;text-align:{align}">{html}</div>')
L={}
L["b1"]=scrim(780,680,.66)+txt("Somebody has<br>to be the<br><em>Disney wife.</em>",900,112,"left",80,860)
L["b2"]=scrim(230,820,.66)+txt("Rope drop plan.<br>Snack strategy.<br>Matching ears.<br>A spreadsheet<br><em>nobody asked for.</em>",330,96,"left",80,860)
L["b3"]=scrim(820,700,.55)+txt("Is it relaxing? No.<br>Will the magic happen<br>on schedule?<br><em>Absolutely.</em>",920,86,"left",80,860)
L["b4"]=scrim(230,620,.66)+txt("Send this to your<br>fellow <em>Disney wife.</em>",380,100,"left",80,860)
# cover text (on Oxblood ground, composited in covers step)
L["c1"]=txt("Somebody has<br>to be the<br><em>Disney wife.</em>",0,132,"left",90,880)
if __name__=="__main__":
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1920})
        for k in (sys.argv[1:] or L):
            f=OUT/f"{k}.html"; f.write_text("<html><head>"+HEAD+"</head><body>"+L[k]+"</body></html>")
            pg.goto(f"file://{f}"); pg.wait_for_timeout(300)
            pg.screenshot(path=str(OUT/f"{k}.png"),omit_background=True)
        b.close()
