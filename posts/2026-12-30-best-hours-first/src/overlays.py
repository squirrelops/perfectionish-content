"""Render transparent 1080x1920 overlay PNGs per beat (and the cover overlay) with Playwright."""
import asyncio, sys
from playwright.async_api import async_playwright
B = '/tmp/claude-0/-home-claude-perfectionish-content/05449da1-597c-5074-858b-ef331fd25402/scratchpad/best-hours'
S = 'file:///home/claude/perfectionish-content/stickers/'
F = f'file://{B}/fonts/node_modules/@fontsource'
SIG_E = f'file://{B}/src/sig-espresso.svg'
SIG_B = f'file://{B}/src/sig-bone.svg'
HEAD = f"""<html><head><style>
@font-face{{font-family:'DM Serif Display';src:url({F}/dm-serif-display/files/dm-serif-display-latin-400-normal.woff2)}}
@font-face{{font-family:'DM Serif Display';font-style:italic;src:url({F}/dm-serif-display/files/dm-serif-display-latin-400-italic.woff2)}}
@font-face{{font-family:'Inter';font-weight:600;src:url({F}/inter/files/inter-latin-600-normal.woff2)}}
html,body{{margin:0;width:1080px;height:HHpx;background:transparent;overflow:hidden}}
.a{{position:absolute}}
.serif{{font-family:'DM Serif Display';line-height:1.08;letter-spacing:-0.5px}}
.lab{{font-family:Inter;font-weight:600;letter-spacing:2px;text-transform:uppercase}}
em{{font-style:italic}}
</style></head><body>"""

def img(src, x, y, w, rot=0, z=1, extra=''):
    return f'<img class="a" src="{src}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);z-index:{z};{extra}">'

BEATS = {
# Beat 1: hook on the kraft label, held at the top by masking tape
'b1': img(S+'paper-kraft-label.png', 125, 525, 800, -2, 1)
    + '<div class="a serif" id="t1" style="left:195px;top:640px;width:660px;font-size:88px;color:#2F2218;text-align:center;transform:rotate(-2deg);z-index:3">Trusted with the <span id="bud">budget</span> at work.</div>'
    + img(S+'marker-circle-oxblood.png', 0, 0, 380, -3, 4, 'display:none" id="circ')
    + img(S+'tape-masking.png', 380, 470, 330, 4, 5)
    + img(S+'star-scribble-bone.png', 800, 1040, 120, 12, 2),
# Beat 2: Warm Bone card held by kraft stripe washi; arrow down to the sticky note
'b2': '<div class="a" style="left:110px;top:430px;width:810px;height:430px;background:#EEE6DD;transform:rotate(1.5deg);box-shadow:0 10px 30px rgba(0,0,0,.28);z-index:1"></div>'
    + '<div class="a serif" style="left:160px;top:490px;width:720px;font-size:82px;color:#2F2218;text-align:left;transform:rotate(1.5deg);z-index:3">No idea when the<br>field trip money<br>is due.</div>'
    + img(S+'washi-kraft-stripe.png', 400, 395, 300, -3, 5)
    + img(S+'arrow-swoop-cognac.png', 520, 880, 200, 120, 4),
# Beat 3: Espresso card held by grid tape; coffee mug prop; brush swipe under the turn
'b3': '<div class="a" style="left:90px;top:470px;width:830px;height:400px;background:#2F2218;transform:rotate(-1.5deg);box-shadow:0 10px 30px rgba(0,0,0,.35);z-index:1"></div>'
    + '<div class="a serif" style="left:145px;top:530px;width:740px;font-size:82px;color:#EEE6DD;text-align:left;transform:rotate(-1.5deg);z-index:3">Not disorganized.<br>My best hours just <em style="color:#BC8763">went to work first.</em></div>'
    + img(S+'tape-grid.png', 390, 425, 310, 3, 5)
    + img(S+'star-scribble-bone.png', 790, 770, 110, 10, 4)
    + img(S+'mug-coffee.png', 100, 840, 230, -6, 4),
# Sign-off: torn notebook page held by cream washi; setup line + traced signature
'b4': img(S+'paper-notebook-torn.png', 190, 430, 700, 2, 1)
    + '<div class="a serif" style="left:270px;top:600px;width:580px;font-size:80px;color:#2F2218;text-align:center;transform:rotate(2deg);z-index:3">Field trip money: late.</div>'
    + img(SIG_E, 300, 860, 520, 2, 3)
    + img(S+'washi-cream-wave.png', 420, 385, 260, -5, 5)
    + img(S+'marker-heart-cognac.png', 770, 1150, 140, 14, 4),
# Cover overlay (1080x1920 frame; grid crop is y 240-1680)
'cover': '<div class="a lab" style="left:300px;top:640px;width:480px;padding:14px 0;background:#2F2218;color:#EEE6DD;font-size:26px;text-align:center;transform:rotate(-2deg);z-index:6">for the working moms</div>'
    + img(S+'paper-kraft-label.png', 125, 705, 800, -2, 1)
    + '<div class="a serif" style="left:195px;top:820px;width:660px;font-size:88px;color:#2F2218;text-align:center;transform:rotate(-2deg);z-index:3">Trusted with the <span id="bud">budget</span> at work.</div>'
    + img(S+'marker-circle-oxblood.png', 0, 0, 380, -3, 4, 'display:none" id="circ')
    + img(S+'tape-masking.png', 600, 690, 300, 8, 5)
    + img(S+'arrow-swoop-cognac.png', 140, 1190, 170, 160, 4),
}

CIRCLE_JS = """(()=>{const s=document.getElementById('bud');const c=document.getElementById('circ');if(!s||!c)return null;
const r=s.getBoundingClientRect();const w=r.width*1.24;c.style.width=w+'px';c.style.display='block';
const h=w*346/1121;c.style.left=(r.left+r.width/2-w/2-12)+'px';c.style.top=(r.top+r.height/2-h/2-4)+'px';return [r.left,r.top,r.right,r.bottom]})()"""

async def main(names):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for n in names:
            pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
            html = HEAD.replace('HH', '1920') + BEATS[n] + '</body></html>'
            open(f'{B}/out/{n}.html', 'w').write(html)
            await pg.goto(f'file://{B}/out/{n}.html')
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
            await pg.evaluate(CIRCLE_JS)
            bb = await pg.evaluate("[...document.querySelectorAll('.a')].map(e=>{const r=e.getBoundingClientRect();return [(e.id||e.className||'').slice(0,12),(e.src||'').split('/').pop().slice(0,22),Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]})")
            for x in bb: print(n, x)
            await pg.screenshot(path=f'{B}/out/{n}.png', omit_background=True)
        await b.close()

asyncio.run(main(sys.argv[1:] or list(BEATS)))
