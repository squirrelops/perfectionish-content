import asyncio
from playwright.async_api import async_playwright
V={
 'carousel':dict(H=1350,PX=110,PY=125,PW=520,NX=600,NY=330,NF='25px',BX=90,BR=90,BT0=905,H1='96px',PR='36px',G1='22px',G2='34px',BT='22px'),
 'reel':dict(H=1920,PX=150,PY=355,PW=440,NX=530,NY=560,NF='22px',BX=150,BR=150,BT0=1000,H1='80px',PR='30px',G1='18px',G2='26px',BT='20px'),
}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for k,v in V.items():
      pg=await b.new_page(viewport={'width':1080,'height':v['H']})
      await pg.goto('file:///home/claude/endcard/card.html')
      css=';'.join(f'--{a}:{(str(x)+"px") if isinstance(x,int) else x}' for a,x in v.items())
      await pg.evaluate(f"document.documentElement.setAttribute('style','{css}')")
      await pg.evaluate("document.fonts.ready");await pg.wait_for_timeout(500)
      bb=await pg.evaluate("[...document.querySelectorAll('.pol,.note,.sprig,.tape,h1,.pr,.btn')].map(e=>{const r=e.getBoundingClientRect();return [e.className||e.tagName,Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]})")
      print(k,bb)
      await pg.screenshot(path=f'out-{k}.png')
    await b.close()
asyncio.run(main())
