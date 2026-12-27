"""Render clean text overlays (transparent PNG, 1080x1920) for the three rebuilt Reels.
No stickers, no boxes: DM Serif Display on footage with a soft full-width gradient scrim."""
import sys, pathlib
from playwright.sync_api import sync_playwright
W = pathlib.Path(__file__).resolve().parent.parent
F = f"file://{W}/node_modules/@fontsource/"
OUT = W / "layers"; OUT.mkdir(exist_ok=True)
ESP = "#2F2218"; BONE = "#EEE6DD"; COG = "#8B5A3C"; LCOG = "#BC8763"
HEAD = f"""<style>
@font-face{{font-family:'DM Serif Display';src:url('{F}dm-serif-display/files/dm-serif-display-latin-400-normal.woff2')}}
@font-face{{font-family:'DM Serif Display';font-style:italic;src:url('{F}dm-serif-display/files/dm-serif-display-latin-400-italic.woff2')}}
@font-face{{font-family:Inter;font-weight:600;src:url('{F}inter/files/inter-latin-600-normal.woff2')}}
html,body{{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden}}
.dm{{font-family:'DM Serif Display';line-height:1.06;color:{BONE};text-shadow:0 2px 18px rgba(20,12,6,.55),0 1px 3px rgba(20,12,6,.5)}}
em{{font-style:italic;color:{LCOG}}}
.scrim{{position:absolute;left:0;width:1080px}}
</style>"""

def scrim(top, h, a=0.62):
    # soft band: transparent -> espresso -> transparent, full width, no edges
    return (f'<div class="scrim" style="top:{top}px;height:{h}px;background:linear-gradient(180deg,'
            f'rgba(47,34,24,0) 0%,rgba(47,34,24,{a}) 30%,rgba(47,34,24,{a}) 70%,rgba(47,34,24,0) 100%)"></div>')

def txt(html, top, size, align="left", left=90, width=830):
    return (f'<div class="dm" style="position:absolute;left:{left}px;top:{top}px;width:{width}px;'
            f'font-size:{size}px;text-align:{align}">{html}</div>')

L = {}
# Reel 1: already fine (two voices = left / right alignment, no bubbles)
L["r1b1"] = scrim(250, 560) + txt("What if you’re already <em>fine,</em> actually?", 360, 112)
L["r1b2"] = scrim(250, 620) + txt("But the house.<br>The inbox.<br>The 2027 <em>goals.</em>", 350, 104, "right", 110, 820)
L["r1b3"] = scrim(250, 700) + txt("Stuck on the 10%<br>that flopped, you<br>miss the <em>90% that<br>worked.</em>", 360, 100)
# Reel 2: go-getters
L["r2b1"] = scrim(260, 520) + txt("They call us <em>go-getters.</em>", 370, 124)
L["r2b2"] = scrim(250, 760) + txt("Iced coffee.<br>3 a.m. business ideas.<br>A to-do list longer<br>than <em>the year.</em>", 350, 82, "left", 90, 850)
L["r2b3"] = scrim(260, 520) + txt("Sure.<br><em>Go-getters.</em>", 370, 136)
# Reel 3: kind not easy (text low over the yard so the stare stays clear)
L["r3b1"] = scrim(930, 560) + txt("They mistook<br>your kind for <em>a yes.</em>", 1050, 96, "left", 90, 850)
L["r3b2"] = scrim(930, 560) + txt("Kind isn’t the same<br>as <em>easy to move.</em>", 1050, 94, "left", 90, 850)
# Cover text layers (composited onto photo grounds in covers.py)
L["c1"] = txt("What if you’re already <em>fine,</em> actually?", 1040, 116, "left", 100, 820)
L["c2"] = scrim(700, 560, .55) + txt("They call us<br><em>go-getters.</em>", 800, 140, "center", 60, 960)
L["c3"] = scrim(960, 560, .72) + txt("Kind isn’t the same<br>as <em>easy to move.</em>", 1090, 94, "left", 90, 850)

if __name__ == "__main__":
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
        for k in (sys.argv[1:] or L):
            f = OUT / f"{k}.html"
            f.write_text("<html><head>" + HEAD + "</head><body>" + L[k] + "</body></html>")
            pg.goto(f"file://{f}"); pg.wait_for_timeout(250)
            pg.screenshot(path=str(OUT / f"{k}.png"), omit_background=True)
        b.close()
