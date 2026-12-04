from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as pw:
 b=pw.chromium.launch(args=['--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader'])
 p=b.new_page(viewport={'width':1200,'height':840});p.on('pageerror',lambda err:print(err));p.goto(Path('Preview.html').resolve().as_uri());p.wait_for_timeout(600)
 for label,code in [('Assembly','view(0)'),('Coupling','view(5)'),('Stock',"$('add').checked=false;view(0)"),('Under',"$('add').checked=true;$('bare').checked=true;view(6)"),('Down',"$('bare').checked=false;$('feed').value=50;view(0)"),('Vise',"$('feed').value=0;view(1)"),('Conflict',"$('angle').value=90;view(2)"),('XY',"""$('stage').checked=true;$('xx').value=10;$('gap').value=52;$('feed').value=30;$('angle').value=180;view(1)""")]:
  p.evaluate(code);p.wait_for_timeout(350);print(label,p.locator('#status').inner_text());p.screenshot(path='Review/'+label+'.png')
  if label=='Conflict':assert 'Possible' in p.locator('#status').inner_text()
 p.click('#reset');assert p.input_value('#gap')=='30'
 b.close()
