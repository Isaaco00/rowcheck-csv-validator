from playwright.sync_api import sync_playwright
from pathlib import Path
import os, json, sys, tempfile
base=Path(__file__).resolve().parent
spec=json.loads((base/'test-case.json').read_text())
with sync_playwright() as p, tempfile.TemporaryDirectory() as tmp:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME','/tmp/chromium'),args=['--no-sandbox'])
 for w,h in [(390,844),(768,1024),(1440,960),(1600,1200)]:
  t=b.new_page(viewport=dict(width=w,height=h),reduced_motion='reduce')
  t.set_default_timeout(3500)
  errs=[];t.on('pageerror',lambda e:errs.append(str(e)))
  t.goto((base/'workbench.html').as_uri())
  result=t.locator('#result')
  def check(s):
   assert s.lower() in result.inner_text().lower(),(s,result.inner_text()[:250],t.locator('#error').inner_text())
   assert t.evaluate('document.documentElement.scrollWidth<=innerWidth')
  check(spec['expected'])
  t.keyboard.press("Tab");assert t.evaluate("document.activeElement.matches(':focus-visible')")
  t.screenshot(path=base/(str(w)+'.jpg'),quality=86,full_page=w!=1600)
  first=t.locator('#'+spec['id'])
  with t.expect_download() as d:t.locator('#save').click()
  d.value.save_as(tmp+'/state.json')
  first.fill('');assert t.locator('#error').inner_text()
  first.fill(spec['change']);check(spec['after'])
  t.locator('#load').set_input_files(tmp+'/state.json')
  t.wait_for_function("document.querySelector('#notice').innerText==='Project opened.'")
  check(spec['expected'])
  if w==1440:
   btn=result.locator('button').first
   with t.expect_download() as d:btn.click()
   assert d.value.path().stat().st_size>10
   print('Export',d.value.suggested_filename,d.value.path().stat().st_size,'bytes')
   assert len(t.pdf(format='A4'))>1000
  assert not errs,errs
  print(w,'PASS example, focus, page width, required field, changed result, project round trip')
  t.close()
 print('Chromium',b.version)
 b.close()
