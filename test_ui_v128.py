from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent;out=root.parent
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 page=browser.new_page(viewport={'width':1440,'height':960});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content((root/'index.html').read_text(),wait_until='domcontentloaded');page.evaluate('storageOK=true;persist=()=>{}')
 assert page.locator('#modal').is_visible();assert 'Chào mùa đông' in page.locator('#modalContent').inner_text();assert page.locator('#christmasSnow .snowflake').count()==36;assert page.locator('body').get_attribute('data-christmas')=='on';page.screenshot(path=str(out/'Torejahanta_V12_8_Winter.png'))
 page.locator('#modalContent button[data-action="close-modal"]').last.click();assert not page.locator('#modal').is_visible()
 assert page.locator('#v10Strip').is_visible();assert '12.8' in page.locator('#v10Strip').inner_text();assert '97–106' in page.locator('#v10Strip').inner_text();assert page.locator('.latest-release a[href="#read/2/97"]').count()>0;assert page.locator('.latest-release').is_visible();assert page.locator('.latest-release a[href="#read/2/106"]').count()>0;page.screenshot(path=str(out/'Torejahanta_V12_8_Home.png'))
 def route(h):page.evaluate('(h)=>{location.hash=h;render()}',h)
 route('part/1');assert page.locator('.chapter-row').count()==139;assert 'Hoàn thành Part 1' in page.locator('.detailhero').inner_text();counts=page.evaluate('Array.from({length:139},(_,i)=>wc(chapter(getPart(1),i+1).text))');assert all(2000<=x<=5000 for x in counts);print('Part1',sum(counts))
 route('part/2');assert page.locator('.chapter-row').count()==189;counts2=page.evaluate('Array.from({length:106},(_,i)=>wc(chapter(getPart(2),i+1).text))');assert all(3000<=x<=5000 for x in counts2);assert page.evaluate('!chapter(getPart(2),107).text');print('Part2',sum(counts2),counts2[-10:]);
 route('read/2/104');assert 'Tia sét chạy giữa hai mái vòm' in page.locator('.chapter-head h1').inner_text();page.screenshot(path=str(out/'Torejahanta_V12_8_Reader.png'))
 route('part/10');page.wait_for_function('document.querySelector(".part1-illustrated img").naturalWidth>0');assert page.locator('.part1-tag').inner_text()=='PART 10';page.screenshot(path=str(out/'Torejahanta_V12_8_Part10.png'))
 route('wiki');count=page.evaluate('wikiEntries.filter(e=>wikiWordCount(e)>1000).length');assert count==82;print('Wiki',count);print(page.evaluate("wikiEntries.filter(e=>['char-2-2','char-2-3','char-2-4','char-2-21','shorai-tai','arc-2-4','jinsoku-raijin','ashel','kajuran-floating-city'].includes(e.id)).map(e=>[e.title,wikiWordCount(e)])"));page.screenshot(path=str(out/'Torejahanta_V12_8_Wiki.png'))
 page.locator('#settingsOpen').click();page.select_option('#snowSelect','off');assert page.locator('body').get_attribute('data-snow')=='off';page.select_option('#christmasSelect','off');assert page.locator('body').get_attribute('data-christmas')=='off';page.select_option('#christmasSelect','on');page.select_option('#snowSelect','on');page.locator('#modalContent button[data-action="close-modal"]').click()
 page.set_viewport_size({'width':390,'height':844});route('part/10');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1');page.wait_for_function('document.querySelector(".part1-illustrated img").naturalWidth>0');page.screenshot(path=str(out/'Torejahanta_V12_8_Part10_Mobile.png'))
 route('home');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1');page.screenshot(path=str(out/'Torejahanta_V12_8_Mobile.png'))
 page.emulate_media(reduced_motion='reduce');assert page.locator('#christmasSnow').evaluate('(e)=>getComputedStyle(e).display')=='none';assert not errors,errors;browser.close();print('PASS UI: modal, snow controls, reduced motion, cover, chapter counts, Wiki and mobile.')
