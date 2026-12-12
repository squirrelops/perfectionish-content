import asyncio,sys
from playwright.async_api import async_playwright
V={
 'carousel':dict(H=1350,BX=54,BY=54,BW=972,BH=1242,PH=330,H1='96px',G1='26px',LN='30px',G2='30px',PR='38px',G3='40px',BT='22px'),
 'reel':dict(H=1920,BX=140,BY=270,BW=800,BH=1170,PH=300,H1='88px',G1='22px',LN='28px',G2='26px',PR='32px',G3='34px',BT='21px'),
}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for k,v in V.items():
      pg=await b.new_page(viewport={'width':1080,'height':v['H']})
      await pg.goto('file:///home/claude/endcard/card.html')
      css=';'.join(f'--{a}:{(str(x)+"px") if isinstance(x,int) else x}' for a,x in v.items())
      await pg.evaluate(f"document.documentElement.setAttribute('style','{css}')")
      await pg.evaluate("document.fonts.ready");await pg.wait_for_timeout(400)
      ov=await pg.evaluate("(()=>{const b=document.querySelector('.box').getBoundingClientRect();return [...document.querySelectorAll('.box > *')].map(e=>{const r=e.getBoundingClientRect();return [e.className||e.tagName,Math.round(r.top),Math.round(r.bottom)]}).concat([['box',Math.round(b.top),Math.round(b.bottom)]])})()")
      print(k,ov)
      await pg.screenshot(path=f'out-{k}.png')
    await b.close()
asyncio.run(main())
