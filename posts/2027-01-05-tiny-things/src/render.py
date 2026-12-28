import os, sys
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__))
F = f"file://{D}/node_modules/@fontsource/"
ESP,BONE,COG,LCOG,MUSH,OLIVE,OX = "#2F2218","#EEE6DD","#8B5A3C","#BC8763","#B7A89A","#5C6247","#6B3A3A"
CSS = f"""
@font-face{{font-family:'DM Serif Display';src:url('{F}dm-serif-display/files/dm-serif-display-latin-400-normal.woff2')}}
@font-face{{font-family:'DM Serif Display';font-style:italic;src:url('{F}dm-serif-display/files/dm-serif-display-latin-400-italic.woff2')}}
@font-face{{font-family:Inter;font-weight:500;src:url('{F}inter/files/inter-latin-500-normal.woff2')}}
@font-face{{font-family:Inter;font-weight:600;src:url('{F}inter/files/inter-latin-600-normal.woff2')}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative}}
.dm{{font-family:'DM Serif Display';line-height:1.04;letter-spacing:-0.5px}} .in{{font-family:Inter}}
em{{font-style:italic}}
.ph{{position:absolute;background-size:cover;background-position:center}}
"""
P = f"file://{D}/photos/"
SIG_E = f"file://{D}/sig-espresso.svg"; SIG_B = f"file://{D}/sig-bone.svg"

def thing(ground, fg, accent, sub_c, line, sub):
    return f"""<body style="background:{ground}">
<div style="position:absolute;left:90px;right:90px;top:0;bottom:90px;display:flex;flex-direction:column;justify-content:center">
<div class="dm" style="color:{fg};font-size:128px">{line}</div>
<div style="width:120px;height:3px;background:{sub_c};opacity:.7;margin:64px 0 44px"></div>
<div class="dm" style="color:{sub_c};font-size:66px;line-height:1.15;padding-right:40px"><em>{sub}</em></div>
</div></body>"""

S = {}
S[1] = f"""<body style="background:{BONE}">
<div class="dm" style="position:absolute;left:90px;right:80px;top:150px;color:{ESP};font-size:132px">The tiny things holding working moms <em style="color:{COG}">together:</em></div>
<div class="ph" style="left:0;right:0;bottom:0;height:500px;background-image:url('{P}6529921.jpg');background-size:150%;background-position:38% 46%"></div>
</body>"""
S[2] = thing(ESP, BONE, LCOG, LCOG, "Six extra minutes in the parked car.", "Engine off. Nobody needs you&nbsp;yet.")
S[3] = thing(OLIVE, BONE, LCOG, "#E3C9B0", "The drive-thru drink you didn’t&nbsp;need.", "But definitely deserved.")
S[4] = thing(OX, BONE, LCOG, "#D9B49A", "The song you sit through before going&nbsp;in.", "Even the outro. Especially the&nbsp;outro.")
S[5] = f"""<body style="background:{ESP}">
<div class="ph" style="inset:0;background-image:url('{P}34483129.jpg');background-position:60% 70%"></div>
<div style="position:absolute;left:0;right:0;top:0;height:760px;background:linear-gradient(to bottom, rgba(47,34,24,.92) 0%, rgba(47,34,24,.78) 55%, rgba(47,34,24,0) 100%)"></div>
<div class="dm" style="position:absolute;left:90px;right:90px;top:150px;color:{BONE};font-size:132px">One clean counter.</div>
<div class="dm" style="position:absolute;left:90px;right:90px;top:470px;color:#E3C9B0;font-size:62px"><em>Just one. The rest can wait.</em></div>
</body>"""
S[6] = thing(COG, BONE, BONE, BONE, "A “no” you didn’t explain.", "Full sentence. No footnotes.")
S[7] = thing(ESP, BONE, LCOG, LCOG, "The alarm set nine minutes later.", "Not snoozing. Strategy.")
S[8] = thing(MUSH, ESP, OX, OX, "The leftovers nobody else got&nbsp;to.", "Lunch: handled.")
S[9] = f"""<body style="background:{OX}">
<div class="dm" style="position:absolute;left:90px;right:90px;top:190px;color:{BONE};font-size:150px">Tiny wins.</div>
<img src="{SIG_B}" style="position:absolute;left:300px;top:380px;width:640px">
<div style="position:absolute;left:90px;right:90px;top:830px;height:2px;background:rgba(238,230,221,.35)"></div>
<div class="in" style="position:absolute;left:90px;right:110px;top:890px;color:{BONE};font-weight:600;font-size:50px;line-height:1.28">Send this to the friend held together by coffee and one good song.</div>
</body>"""

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1350})
    out = sys.argv[1]
    for n,h in S.items():
        fn=f"{D}/html/s{n:02d}.html"; os.makedirs(f"{D}/html",exist_ok=True)
        open(fn,"w").write(f"<html><head><style>{CSS}</style></head>{h}</html>")
        pg.goto("file://"+fn, wait_until="load")
        pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
        pg.screenshot(path=f"{out}/slide-{n:02d}.png")
    b.close()
