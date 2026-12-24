import sys, pathlib
from playwright.sync_api import sync_playwright
D = pathlib.Path(__file__).parent.resolve()
K = "file:///home/claude/perfectionish-content/stickers/"
F = f"file://{D}/node_modules/@fontsource/"
HEAD = f"""<style>
@font-face{{font-family:'DM Serif Display';src:url('{F}dm-serif-display/files/dm-serif-display-latin-400-normal.woff2')}}
@font-face{{font-family:'DM Serif Display';font-style:italic;src:url('{F}dm-serif-display/files/dm-serif-display-latin-400-italic.woff2')}}
@font-face{{font-family:Inter;font-weight:500;src:url('{F}inter/files/inter-latin-500-normal.woff2')}}
@font-face{{font-family:Inter;font-weight:600;src:url('{F}inter/files/inter-latin-600-normal.woff2')}}
html,body{{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden}}
.a{{position:absolute}} .s{{position:absolute;display:block}}
.dm{{font-family:'DM Serif Display';line-height:1.08}} .in{{font-family:Inter}}
em{{font-style:italic}}
</style>"""
SIG_E = f"file://{D}/sig-espresso.svg"; SIG_B = f"file://{D}/sig-bone.svg"
ESP="#2F2218"; BONE="#EEE6DD"; COG="#8B5A3C"; LCOG="#BC8763"; OLIVE="#5C6247"; OX="#6B3A3A"

def st(name, x, y, w, rot=0, extra=""):
    return f'<img class="s" src="{K}{name}.png" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);{extra}">'

L = {}
# Beat 1: hook on espresso card held by kraft washi, kraft label "Jan 1"
L["b1"] = f"""
<div class="a" style="left:110px;top:640px;width:800px;height:420px;background:{ESP};transform:rotate(-1.5deg);box-shadow:0 18px 40px rgba(0,0,0,.35)">
 <div class="dm" style="position:absolute;left:60px;top:95px;width:690px;color:{BONE};font-size:104px">They call us <em style="color:{LCOG}">go-getters.</em></div>
</div>
{st('washi-kraft-stripe',600,600,330,12)}
<div class="a" style="left:120px;top:520px;width:300px;height:192px;transform:rotate(-6deg)">
 <img src="{K}paper-kraft-label.png" style="width:300px;height:auto;position:absolute">
 <div class="in" style="position:absolute;width:300px;top:62px;text-align:center;font-weight:600;font-size:50px;color:{ESP};letter-spacing:1px">Jan 1</div>
</div>
"""
L["b1p"] = st('star-sketch-bone',740,1080,170,10)
# Beat 2: the fuel list on a lined note held by cream washi, mug prop
L["b2"] = f"""
<div class="a" style="left:120px;top:400px;width:800px;height:880px;transform:rotate(1.2deg);filter:drop-shadow(0 16px 30px rgba(0,0,0,.35))">
 <div style="position:absolute;left:0;top:0;width:800px;height:880px;overflow:hidden">
  <img src="{K}paper-lined-note.png" style="position:absolute;left:0;top:0;width:800px;height:auto">
 </div>
 <div style="position:absolute;left:30px;top:120px;width:740px;height:730px;background:rgba(253,247,247,0.82)"></div>
 <div class="dm" style="position:absolute;left:70px;top:150px;width:660px;color:{ESP};font-size:80px;line-height:1.12">
  <div style="margin-bottom:40px">Iced coffee.</div>
  <div style="margin-bottom:40px">3 a.m. business ideas.</div>
  <div>A to-do list longer than <em style="color:{OX}">the year.</em></div>
 </div>
</div>
{st('washi-cream-wave',390,345,300,-4)}
{st('mug-coffee',80,1150,250,-6)}
"""
L["b2p"] = st('marker-check-cognac',780,500,130,6) + st('star-scribble-oxblood',820,1150,120,-8)
# Beat 3: sarcastic sign-off + Still Counts. on bone card held by masking tape
L["b3"] = f"""
<div class="a" style="left:110px;top:560px;width:820px;height:640px;background:{BONE};transform:rotate(-1deg);box-shadow:0 18px 40px rgba(0,0,0,.35)">
 <div class="dm" style="position:absolute;left:0;width:820px;top:90px;text-align:center;color:{ESP};font-size:120px">Sure.<br><em style="color:{COG}">Go-getters.</em></div>
 <div class="in" style="position:absolute;left:0;width:820px;top:400px;text-align:center;color:{ESP};font-weight:500;font-size:46px">Fueled by iced coffee.</div>
 <img src="{SIG_E}" style="position:absolute;left:250px;top:465px;width:320px">
</div>
{st('tape-masking',350,520,340,-3)}
"""
L["b3p"] = st('marker-heart-oxblood',790,1130,130,10) + st('star-sketch-espresso',120,1140,120,-12)

# Cover: full-bleed sky frame (added in ffmpeg) + olive card + kraft label held by grid tape
L["cover"] = f"""
<div class="a" style="left:120px;top:620px;width:840px;height:600px;background:{OLIVE};transform:rotate(-1.2deg);box-shadow:0 20px 44px rgba(0,0,0,.4)">
 <div class="dm" style="position:absolute;left:0;width:840px;top:190px;text-align:center;color:{BONE};font-size:118px">They call us<br><em style="color:{BONE}">go-getters.</em></div>
</div>
<div class="a" style="left:360px;top:545px;width:360px;transform:rotate(-3deg)">
 <img src="{K}paper-kraft-label.png" style="width:360px;height:auto;display:block">
 <div class="in" style="position:absolute;width:360px;top:92px;text-align:center;font-weight:600;font-size:38px;color:{ESP}">New Year’s Day</div>
</div>
{st('tape-grid',672,588,190,-8)}
{st('star-sketch-bone',800,1150,150,12)}
"""
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1920})
    for k in (sys.argv[1:] or L):
        (D/"layers"/f"{k}.html").write_text("<html><head>"+HEAD+"</head><body>"+L[k]+"</body></html>")
        pg.goto(f"file://{D}/layers/{k}.html"); pg.wait_for_timeout(300)
        pg.screenshot(path=str(D/"layers"/f"{k}.png"), omit_background=True)
    b.close()
