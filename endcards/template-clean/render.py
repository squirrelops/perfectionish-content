"""Render the CLEAN perfectionish monthly end card (2026-12-27: no stickers, no sticky note, no seasonal cutout).

Writes <out>/<prefix>-endcard-carousel.png (1080x1350), <prefix>-endcard-reel.png (1080x1920, content inside
Instagram's safe zone x 60-940, y 270-1440) and <prefix>-endcard-reel.mp4 (2 s, H.264 veryfast, 30 fps, silent AAC).
--guide writes a Reel frame with the safe-zone box for checking (keep it out of the repo).
--lines "" drops the month lines.

  npm i @fontsource/dm-serif-display @fontsource/inter   (in a scratch folder)
  python3 render.py --fonts /scratch/node_modules --out ../2027-01 --prefix 2027-01 --month "This January" \
    --lines "line 1|line 2|line 3" --promise "..." --guide /scratch/2027-01-guide.png
"""
import argparse, asyncio, json, os, subprocess
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
V = {
 'carousel': dict(H=1350, PX=110, PY=135, PW=520, MX=690, MY=330, MW=300, ML='17px', MF='30px',
                  BX=90, BR=90, BT0=905, H1='96px', PR='36px', G1='22px', G2='34px', BT='22px'),
 'reel': dict(H=1920, PX=130, PY=360, PW=440, MX=640, MY=540, MW=280, ML='15px', MF='26px',
              BX=130, BR=150, BT0=1000, H1='80px', PR='30px', G1='18px', G2='26px', BT='20px'),
}
def font_css(nm):
    f = lambda p: 'file://' + os.path.join(nm, '@fontsource', p)
    return (f"@font-face{{font-family:DMS;src:url({f('dm-serif-display/files/dm-serif-display-latin-400-normal.woff2')})}}"
            f"@font-face{{font-family:DMS;font-style:italic;src:url({f('dm-serif-display/files/dm-serif-display-latin-400-italic.woff2')})}}"
            f"@font-face{{font-family:Inter;font-weight:400;src:url({f('inter/files/inter-latin-400-normal.woff2')})}}"
            f"@font-face{{font-family:Inter;font-weight:600;src:url({f('inter/files/inter-latin-600-normal.woff2')})}}")
async def render(a):
    os.makedirs(a.out, exist_ok=True)
    lines = [l for l in a.lines.split('|') if l.strip()]
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for k, v in V.items():
            pg = await b.new_page(viewport={'width': 1080, 'height': v['H']})
            await pg.goto('file://' + os.path.join(HERE, 'card.html'))
            await pg.add_style_tag(content=font_css(os.path.abspath(a.fonts)))
            css = ';'.join(f'--{n}:{(str(x) + "px") if isinstance(x, int) else x}' for n, x in v.items())
            await pg.evaluate("(c)=>document.documentElement.setAttribute('style',c)", css)
            await pg.evaluate("""(d)=>{
              const mo=document.querySelector('.mo'); if(!d.lines.length){mo.remove();}
              else{document.getElementById('month').textContent=d.month;
                const l=document.getElementById('lines');
                d.lines.forEach(t=>{const s=document.createElement('span');s.className='ln';s.textContent=t;l.appendChild(s)});}
              document.getElementById('promise').textContent=d.promise;}""",
                dict(month=a.month, lines=lines, promise=a.promise))
            await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(500)
            bb = await pg.evaluate("[...document.querySelectorAll('.pol,.tape,.mo,h1,.pr,.btn')].map(e=>{const r=e.getBoundingClientRect();return [e.className||e.tagName,Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]})")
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
    ap.add_argument('--fonts', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--prefix', required=True); ap.add_argument('--month', default='')
    ap.add_argument('--lines', default=''); ap.add_argument('--promise', required=True)
    ap.add_argument('--guide')
    asyncio.run(render(ap.parse_args()))
