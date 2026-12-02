import asyncio,json
from pathlib import Path
from playwright.async_api import async_playwright

async def main():
 results=[]
 async with async_playwright() as p:
  browser=await p.chromium.launch(args=['--no-sandbox'])
  for width,height,mobile in [(375,667,True),(390,844,True),(1366,768,False)]:
   context=await browser.new_context(viewport={'width':width,'height':height},is_mobile=mobile,has_touch=mobile,device_scale_factor=1)
   page=await context.new_page(); errors=[]
   page.on('pageerror', lambda e: errors.append(str(e)))
   await page.goto('http://127.0.0.1:8000/',wait_until='networkidle')
   await page.evaluate('document.fonts.ready')
   layout=await page.evaluate('''() => {
     const cards=[...document.querySelectorAll('.projects article')].map(e=>{let r=e.getBoundingClientRect();return {x:r.x,y:r.y,width:r.width}});
     const fields=[...document.querySelectorAll('input, textarea')];
     return {viewport:innerWidth,scrollWidth:document.documentElement.scrollWidth,cards,
       fieldsInside:fields.every(e=>{let r=e.getBoundingClientRect();return r.x>=0 && r.right<=innerWidth}),
       font:getComputedStyle(document.body).fontFamily,
       googleFontLoaded:document.fonts.check('16px "DM Sans"'),
       imagesLoaded:[...document.images].every(i=>i.complete&&i.naturalWidth>0)};
   }''')
   assert layout['scrollWidth']==width,layout
   assert layout['fieldsInside'] and layout['imagesLoaded'],layout
   c=layout['cards']
   assert (c[0]['y']<c[1]['y']<c[2]['y']) if mobile else (abs(c[0]['y']-c[2]['y'])<1)
   await page.locator('nav a[href="#projects"]').click()
   assert await page.evaluate('location.hash')=='#projects'
   await page.locator('#name').fill('Test Visitor')
   await page.locator('#email').fill('visitor@example.com')
   await page.locator('#message').fill('I have an idea for a browser game.')
   await page.locator('button[type="submit"]').click()
   assert 'demo' in await page.locator('#form-status').inner_text()
   await page.locator('#contact-form').evaluate('f=>f.reset()')
   await page.locator('#form-status').evaluate('e=>e.textContent=""')
   await page.evaluate('window.scrollTo(0,0)')
   await page.screenshot(path=f'checks/portfolio-{width}x{height}.png',full_page=True,animations='disabled')
   layout['javascriptErrors']=errors;assert not errors
   results.append(layout)
   await context.close()
  await browser.close()
 Path('checks/results.json').write_text(json.dumps(results,indent=2))
 print(json.dumps(results,indent=2))
asyncio.run(main())
