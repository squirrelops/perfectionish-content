"""Clean text overlays (transparent 1080x1920 PNG) for the daughter kickback Reel.
No stickers, no boxes: DM Serif Display on footage with a soft full-width espresso scrim."""
import sys, pathlib
from playwright.sync_api import sync_playwright
W = pathlib.Path(__file__).resolve().parent.parent
F = "file:///tmp/claude-0/-home-claude-perfectionish-content/f0d08882-430d-5922-a3fa-bc4ea103ceb7/scratchpad/dw/node_modules/@fontsource/"
OUT = W / "layers"; OUT.mkdir(exist_ok=True)
BONE = "#EEE6DD"; LCOG = "#BC8763"
HEAD = f"""<style>
@font-face{{font-family:'DM Serif Display';src:url('{F}dm-serif-display/files/dm-serif-display-latin-400-normal.woff2')}}
@font-face{{font-family:'DM Serif Display';font-style:italic;src:url('{F}dm-serif-display/files/dm-serif-display-latin-400-italic.woff2')}}
html,body{{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden}}
.dm{{font-family:'DM Serif Display';line-height:1.08;color:{BONE};text-shadow:0 2px 18px rgba(20,12,6,.55),0 1px 3px rgba(20,12,6,.5)}}
em{{font-style:italic;color:{LCOG}}}
.b em{{color:{BONE}}}
.scrim{{position:absolute;left:0;width:1080px}}
</style>"""

def scrim(top, h, a=0.62):
    return (f'<div class="scrim" style="top:{top}px;height:{h}px;background:linear-gradient(180deg,'
            f'rgba(47,34,24,0) 0%,rgba(47,34,24,{a}) 28%,rgba(47,34,24,{a}) 72%,rgba(47,34,24,0) 100%)"></div>')

def txt(html, top, size, align="left", left=90, width=830, cls="dm"):
    return (f'<div class="{cls}" style="position:absolute;left:{left}px;top:{top}px;width:{width}px;'
            f'font-size:{size}px;text-align:{align}">{html}</div>')

L = {}
L["b1"] = scrim(230, 760, .66) + txt("Nobody warns you about the daughter <em>kickback.</em>", 350, 112)
L["b2"] = scrim(230, 700) + txt("You gave her the eye roll.<br>She hands it back.<br><em>With interest.</em>", 350, 96)
L["b3"] = scrim(200, 700, .8) + txt("Raising a mini you is <em>karma with lip&nbsp;gloss.</em>", 350, 112)
L["b4"] = scrim(230, 600) + txt("Send this to the mom raising <em>a&nbsp;mini her.</em>", 350, 108)
# cover text (on Cognac ground; italic turn in Warm Bone for contrast)
L["c"] = txt("Nobody warns you about the daughter <em>kickback.</em>", 860, 120, "left", 100, 860, "dm b")

if __name__ == "__main__":
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
        for k in (sys.argv[1:] or L):
            f = OUT / f"{k}.html"
            f.write_text("<html><head>" + HEAD + "</head><body>" + L[k] + "</body></html>")
            pg.goto(f"file://{f}"); pg.wait_for_timeout(300)
            pg.screenshot(path=str(OUT / f"{k}.png"), omit_background=True)
        b.close()
