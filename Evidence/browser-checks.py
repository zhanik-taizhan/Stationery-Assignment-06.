from playwright.sync_api import sync_playwright
from pathlib import Path
import time,json
p=Path(__file__).resolve().parents[1]; start=time.perf_counter(); result=[]
with sync_playwright() as pw:
 t=time.perf_counter(); browser=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']); setup=time.perf_counter()-t
 page=browser.new_page(viewport={'width':1000,'height':900});
 for ver in ('Initial','Final'):
  page=browser.new_page(viewport={'width':1000,'height':900}); page.set_default_timeout(5000); page.set_content((p/ver/'index.html').read_text().replace('<script src="rules.js"></script>', '<script>'+ (p/ver/'rules.js').read_text()+'</script>').replace('<script src="app.js"></script>', '<script>'+ (p/ver/'app.js').read_text()+'</script>')); page.select_option('#item','NOTEBOOK'); page.fill('#qty','5'); page.click('button'); observed=page.locator('#result').inner_text(); result.append([ver,'exact stock',observed]);page.screenshot(path=str(p/'Evidence'/f'{ver.lower()}-browser.png'),full_page=True)
 page.fill('#qty','1.5');page.click('button');assert 'INVALID_QUANTITY' in page.locator('#result').inner_text();result.append(['Final','fractional','INVALID_QUANTITY'])
 page.fill('#qty','');page.click('button');assert 'INVALID_QUANTITY' in page.locator('#result').inner_text();result.append(['Final','blank','INVALID_QUANTITY'])
 page.evaluate("document.querySelector('#item').add(new Option('test','<b>test</b>'));document.querySelector('#item').value='<b>test</b>'")
 page.fill('#qty','1');page.click('button');assert 'INVALID_ITEM' in page.locator('#result').inner_text();assert page.locator('#result b').count()==0;result.append(['Final','harmless markup','INVALID_ITEM; no HTML element'])
 page.evaluate('() => { Inventory.check = () => { throw Error("test failure") }; }'); page.click('button');assert '[ERROR]' in page.locator('#result').inner_text(); result.append(['Final','forced core exception','ERROR feedback'])
 page=browser.new_page(viewport={'width':390,'height':844});page.set_content((p/'Final'/'index.html').read_text().replace('<script src="rules.js"></script>', '<script>'+ (p/'Final'/'rules.js').read_text()+'</script>').replace('<script src="app.js"></script>', '<script>'+ (p/'Final'/'app.js').read_text()+'</script>'));assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');result.append(['Final','390px viewport','No horizontal overflow']);page.screenshot(path=str(p/'Evidence'/'mobile-browser.png'),full_page=True)
 browser.close()
(p/'Evidence'/'browser-tests.json').write_text(json.dumps({'browser_setup_seconds':round(setup,3),'total_seconds':round(time.perf_counter()-start,3),'checks':result},indent=2))
print(result)
