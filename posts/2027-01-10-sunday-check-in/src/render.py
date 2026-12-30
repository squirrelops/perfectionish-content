# Sunday check-in carousel (2027-01-10). Template family: "Check-in Card".
# Every slide carries the series label (SUNDAY CHECK-IN) and a question counter;
# flat slides end in faint ruled "answer lines", photo slides set the question
# on a Warm Bone card over the photo. Run from a folder that holds
# node_modules/@fontsource (dm-serif-display, inter), photos/, sig-bone.svg.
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
.lab{{position:absolute;top:84px;font-family:Inter;font-weight:600;font-size:30px;letter-spacing:5px}}
.ph{{position:absolute;background-size:cover;background-position:center}}
"""
P = f"file://{D}/photos/"
SIG_B = f"file://{D}/sig-bone.svg"

def labels(c, n):
    return (f'<div class="lab" style="left:90px;color:{c}">SUNDAY CHECK-IN</div>'
            f'<div class="lab" style="right:90px;color:{c}">{n} / 5</div>')

def lines(c):
    return "".join(f'<div style="position:absolute;left:90px;right:90px;top:{1040+i*92}px;height:2px;background:{c};opacity:.28"></div>' for i in range(3))

def card(ground, fg, sub_c, n, q, sub):
    return f"""<body style="background:{ground}">{labels(sub_c, n)}
<div style="position:absolute;left:90px;right:90px;top:250px">
<div class="dm" style="color:{fg};font-size:112px">{q}</div>
<div class="dm" style="color:{sub_c};font-size:58px;line-height:1.18;margin-top:52px"><em>{sub}</em></div>
</div>{lines(fg)}</body>"""

def photo(img, pos, n, q, sub, size=96):
    return f"""<body style="background:{ESP}">
<div class="ph" style="inset:0;background-image:url('{P}{img}');background-position:{pos}"></div>
<div style="position:absolute;left:0;right:0;top:0;height:220px;background:linear-gradient(to bottom,rgba(47,34,24,.55),rgba(47,34,24,0))"></div>
{labels(BONE, n)}
<div style="position:absolute;left:70px;right:70px;bottom:70px;background:{BONE};padding:64px 70px 70px">
<div class="dm" style="color:{ESP};font-size:{size}px">{q}</div>
<div class="dm" style="color:{COG};font-size:54px;line-height:1.18;margin-top:36px"><em>{sub}</em></div>
</div></body>"""

S = {}
S[1] = f"""<body style="background:{COG}">
<div class="lab" style="left:90px;color:{BONE}">SUNDAY CHECK-IN</div>
<div class="lab" style="right:90px;color:{BONE}">WEEK 01</div>
<div style="position:absolute;left:90px;right:80px;top:0;bottom:120px;display:flex;flex-direction:column;justify-content:center">
<div class="dm" style="color:{BONE};font-size:136px">Sunday check&#8209;in for recovering <em>perfectionists.</em></div>
<div style="width:120px;height:3px;background:{BONE};opacity:.6;margin:70px 0 46px"></div>
<div class="in" style="color:{BONE};font-weight:500;font-size:48px;line-height:1.3">Five questions. No gold stars required.</div>
</div></body>"""
S[2] = card(BONE, ESP, COG, 1, "What got the good enough version this&nbsp;week?", "And was it actually fine?")
S[3] = photo("32-sunset.jpg", "50% 22%", 2, "What did you finish that nobody clapped&nbsp;for?", "Consider this your applause.")
S[4] = card(OLIVE, BONE, "#E3C9B0", 3, "What can wait until next&nbsp;week?", "Without anything actually catching&nbsp;fire.")
S[5] = card(OX, BONE, "#D9B49A", 4, "Where did you say yes when you meant&nbsp;no?", "No judgment. Just notes for next&nbsp;time.")
S[6] = photo("22-horse.jpg", "50% 100%", 5, "What’s one thing that counts this week, even half&nbsp;done?", "Half done is still done-ish.", size=80)
S[7] = f"""<body style="background:{ESP}">
<div class="lab" style="left:90px;color:{LCOG}">SUNDAY CHECK-IN</div>
<div class="dm" style="position:absolute;left:90px;right:90px;top:230px;color:{BONE};font-size:130px">Save this for Sunday night.</div>
<div class="dm" style="position:absolute;left:90px;right:90px;top:560px;color:{LCOG};font-size:66px"><em>Same questions, new week.</em></div>
<img src="{SIG_B}" style="position:absolute;left:330px;top:800px;width:610px">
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
