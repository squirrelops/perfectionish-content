"""Transparent 1080x1920 overlay: kraft label carrying the traced Still Counts. signature + one small star (kit stickers)."""
import sys, pathlib
from playwright.sync_api import sync_playwright
D = pathlib.Path(__file__).parent.resolve()
K = "file:///home/claude/perfectionish-content/stickers/"
OUT = sys.argv[1]
LX, LY, LW = int(sys.argv[2]) if len(sys.argv)>2 else 110, int(sys.argv[3]) if len(sys.argv)>3 else 1165, 420
html = f"""<html><head><style>html,body{{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden}}
.a{{position:absolute;display:block}}</style></head><body>
<div class="a" style="left:{LX}px;top:{LY}px;width:{LW}px;transform:rotate(-4deg);filter:drop-shadow(0 6px 10px rgba(0,0,0,.35))">
 <img src="{K}paper-kraft-label.png" style="width:{LW}px;display:block">
 <img src="file://{D}/sig-espresso.svg" style="position:absolute;left:{int(LW*0.17)}px;top:{int(LW*0.115)}px;width:{int(LW*0.66)}px">
</div>
<img class="a" src="{K}star-sketch-bone.png" style="left:{LX+LW-30}px;top:{LY+150}px;width:96px;transform:rotate(14deg);filter:drop-shadow(0 2px 4px rgba(0,0,0,.4))">
</body></html>"""
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1920})
    h=D/"_ov.html"; h.write_text(html); pg.goto(f"file://{h}"); pg.wait_for_timeout(500)
    pg.screenshot(path=OUT, omit_background=True); b.close()
