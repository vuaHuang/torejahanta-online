from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent;out=root.parent
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 page=browser.new_page(viewport={'width':1440,'height':960});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content((root/'index.html').read_text(),wait_until='domcontentloaded');page.evaluate('storageOK=true;persist=()=>{};render(false)')
 def route(h):page.evaluate('(h)=>{location.hash=h;render()}',h)
 route('home');assert '11.9' in page.locator('#v10Strip').inner_text();page.screenshot(path=str(out/'Torejahanta_V11_9_Home.png'))
 route('part/1');assert page.locator('.chapter-row').count()==139;assert 'Hoàn thành Part 1' in page.locator('.detailhero').inner_text()
 counts=page.evaluate('Array.from({length:139},(_,i)=>wc(chapter(getPart(1),i+1).text))'); assert all(2000<=x<=5000 for x in counts);assert all(3000<=x<=5000 for x in counts[-4:]);print('Part1',sum(counts),counts[-4:]);
 route('read/1/139');assert page.locator('a[href="#read/2/1"]').count()>0;assert 'Nhật ký thợ săn báu vật' in page.locator('.chapter-head h1').inner_text()
 page.screenshot(path=str(out/'Torejahanta_V11_9_Finale.png'))
 route('part/2');assert page.locator('.chapter-row').count()==189;assert '26/189 đủ chữ' in page.locator('.detailhero').inner_text(); counts2=page.evaluate('Array.from({length:26},(_,i)=>wc(chapter(getPart(2),i+1).text))');assert all(3000<=x<=5000 for x in counts2);assert page.evaluate('!chapter(getPart(2),27).text');print('Part2',sum(counts2),counts2)
 route('read/2/26');assert 'Người đứng bên kia bầu trời' in page.locator('.chapter-head h1').inner_text();page.screenshot(path=str(out/'Torejahanta_V11_9_Part2_Reader.png'))
 route('part/7');page.wait_for_function('document.querySelector(".part1-illustrated img").naturalWidth>0');assert page.locator('.part1-tag').inner_text()=='PART 07';page.evaluate('document.querySelector(".part1-illustrated img").decode()');page.wait_for_timeout(300);page.screenshot(path=str(out/'Torejahanta_V11_9_Part7.png'))
 route('wiki');print('Wiki long tiles',page.locator('.wiki-tile').count());assert page.locator('.wiki-tile').count()==58;page.screenshot(path=str(out/'Torejahanta_V11_9_Wiki.png'))
 page.set_viewport_size({'width':390,'height':844});route('part/7');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1');page.wait_for_function('document.querySelector(".part1-illustrated img").naturalWidth>0');page.screenshot(path=str(out/'Torejahanta_V11_9_Part7_Mobile.png'))
 route('read/2/26');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1');assert not errors,errors;browser.close(); print('PASS offline Chromium: chapter lengths, cross-part navigation, new cover, Wiki, mobile layout.')
