"""Render the perfectionish monthly end card, template B ("club card").

Writes <out>/<prefix>-endcard-carousel.png (1080x1350), <prefix>-endcard-reel.png (1080x1920, content
inside Instagram's safe zone x 60-940, y 270-1440) and <prefix>-endcard-reel.mp4 (2 s, H.264, 30 fps,
silent AAC track), plus <prefix>-reel-safezone.png (Reel frame with the safe-zone guide, for checking; not committed).

Needs: Playwright chromium, ffmpeg, and fonts installed in a scratch folder:
  npm i @fontsource/dm-serif-display @fontsource/inter   (in FONTS_DIR)

Example (January 2027):
  python3 render.py --fonts /path/to/scratch/node_modules --out ../2027-01/option-b --prefix 2027-01 \
    --month "This January" \
    --lines "No “new year, new me.”|Same me, more rest.|Half the list is a win." \
    --promise "If you’re walking into January tired instead of transformed, follow along."
Stickers default to the kit's glitter snowflakes; pass --f1/--f2/--f3 (paths relative to this folder) to change
the month's seasonal stickers. Keep them from the sticker kit (stickers/index.md), never drawn or AI-generated.
"""
import argparse, asyncio, json, os, subprocess
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
SIZES = {
    # H = frame height; the 1080x1350 composition is placed with translate (KX, KY) and scale KS
    'carousel': dict(H=1350, KX='0px', KY='0px', KS=1),
    'reel': dict(H=1920, KX='60px', KY='290px', KS=880 / 1080),
}

def font_css(nm):
    f = lambda p: 'file://' + os.path.join(nm, '@fontsource', p)
    return (
        f"@font-face{{font-family:DMS;src:url({f('dm-serif-display/files/dm-serif-display-latin-400-normal.woff2')})}}"
        f"@font-face{{font-family:DMS;font-style:italic;src:url({f('dm-serif-display/files/dm-serif-display-latin-400-italic.woff2')})}}"
        f"@font-face{{font-family:Inter;font-weight:400;src:url({f('inter/files/inter-latin-400-normal.woff2')})}}"
        f"@font-face{{font-family:Inter;font-weight:600;src:url({f('inter/files/inter-latin-600-normal.woff2')})}}"
    )

async def render(a):
    os.makedirs(a.out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for k, v in SIZES.items():
            pg = await b.new_page(viewport={'width': 1080, 'height': v['H']})
            await pg.goto('file://' + os.path.join(HERE, 'card.html'))
            await pg.add_style_tag(content=font_css(os.path.abspath(a.fonts)))
            css = ';'.join(f'--{n}:{(str(x) + "px") if n == "H" else x}' for n, x in v.items())
            await pg.evaluate("(c)=>document.documentElement.setAttribute('style',c)", css)
            await pg.evaluate("""(d)=>{
              document.getElementById('month').textContent=d.month;
              const l=document.getElementById('lines');l.innerHTML='';
              d.lines.forEach((t,i)=>{if(i)l.appendChild(document.createElement('br'));l.appendChild(document.createTextNode(t))});
              document.getElementById('promise').textContent=d.promise;
              for(const id of ['f1','f2','f3']) if(d[id]) document.getElementById(id).src=d[id];
            }""", dict(month=a.month, lines=a.lines.split('|'), promise=a.promise, f1=a.f1, f2=a.f2, f3=a.f3))
            await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(600)
            bb = await pg.evaluate("[...document.querySelectorAll('.wm,h1,.card,.tape,.flake,.pr,.btn')].map(e=>{const r=e.getBoundingClientRect();return [e.className||e.tagName,Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]})")
            print(k, json.dumps(bb))
            if k == 'reel':
                bad = [x for x in bb if x[1] < 60 or x[3] > 940 or x[2] < 270 or x[4] > 1440]
                print('reel safe zone:', 'OK' if not bad else f'OUTSIDE {bad}')
            await pg.screenshot(path=os.path.join(a.out, f'{a.prefix}-endcard-{k}.png'))
        await b.close()
    reel = os.path.join(a.out, f'{a.prefix}-endcard-reel.png')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-framerate', '30', '-i', reel,
                    '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-t', '2',
                    '-c:v', 'libx264', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', '30',
                    '-c:a', 'aac', '-shortest', '-movflags', '+faststart',
                    os.path.join(a.out, f'{a.prefix}-endcard-reel.mp4')], check=True)
    if a.guide:
        from PIL import Image, ImageDraw
        im = Image.open(reel).convert('RGB'); d = ImageDraw.Draw(im)
        d.rectangle([60, 270, 940, 1440], outline=(255, 0, 0), width=4)
        im.save(a.guide)

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--fonts', required=True, help='node_modules folder with @fontsource/dm-serif-display and @fontsource/inter')
    ap.add_argument('--out', required=True)
    ap.add_argument('--prefix', required=True, help='YYYY-MM')
    ap.add_argument('--month', required=True)
    ap.add_argument('--lines', required=True, help='three lines separated by |')
    ap.add_argument('--promise', required=True)
    ap.add_argument('--f1'); ap.add_argument('--f2'); ap.add_argument('--f3')
    ap.add_argument('--guide', help='optional path for a Reel frame with the safe-zone guide (keep it out of the repo)')
    asyncio.run(render(ap.parse_args()))
