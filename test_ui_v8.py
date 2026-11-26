from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
    page=browser.new_page(viewport={'width':1440,'height':960});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content((root/'index.html').read_text(encoding='utf-8'),wait_until='domcontentloaded')
    def route(h):page.evaluate('(h)=>{location.hash=h;render()}',h)
    route('part/1');assert page.locator('.chapter-row').count()==139
    counts=[page.evaluate(f'wc(chapter(getPart(1),{n}).text)') for n in range(1,51)];assert all(2000<=n<=5000 for n in counts),counts
    print('Ch. 41–50:',counts[40:],'total',sum(counts[40:]),'all',sum(counts))
    for n in range(1,11):
        route('part/'+str(n));assert page.locator('body').get_attribute('data-part-style')==str(n);assert page.locator('.part-ribbon').count()==1
    route('part/2');page.screenshot(path='/mnt/data/Torejahanta_V8_Part2.png')
    route('part/4');page.screenshot(path='/mnt/data/Torejahanta_V8_Part4.png')
    route('read/1/50');page.wait_for_selector('.prose');page.screenshot(path='/mnt/data/Torejahanta_V8_Reader.png')
    route('wiki');assert page.locator('.wiki-tile').count()==479
    page.locator('#wikiDepth').select_option('long');assert page.locator('.wiki-tile').count()==10
    page.locator('#wikiDepth').select_option('short');assert page.locator('.wiki-tile').count()==469
    page.locator('#wikiDepth').select_option('long');page.screenshot(path='/mnt/data/Torejahanta_V8_Wiki.png')
    route('wiki/article/char-1-1');assert '1.331' in page.locator('.wiki-article').inner_text()
    route('wiki/article/%');assert 'Không tìm thấy' in page.locator('#app').inner_text()
    page.set_viewport_size({'width':390,'height':844});route('read/1/41');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1');page.screenshot(path='/mnt/data/Torejahanta_V8_Mobile.png')
    route('wiki');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    page.evaluate('state.partTheme=false;render(false)');route('part/8');assert page.locator('.part-ribbon').count()==0;page.evaluate('state.partTheme=true;state.theme="light";theme();render(false)');assert page.locator('.part-ribbon').count()==1
    # Simulated authenticated UI; no external deployment, local API exercised separately.
    page.evaluate('()=>{online={active:true,user:{name:"Reader",role:"reader"},version:"8.0"}; api=async(path,body)=>path.startsWith("chapter?")?{views:1,average:null,ratings:0,own:null,comments:[{id:1,name:"Other",body:"Chương hay",mine:false},{id:2,name:"Reader",body:"Bình luận của tôi",mine:true}]}:{ok:true,pending:false};}')
    route('read/1/41');page.wait_for_selector('#commentForm');assert page.locator('[data-online="report-comment"]').count()==1;assert page.locator('[data-online="delete-comment"]').count()==1
    assert 'Đăng bình luận' in page.locator('#commentForm').inner_text()
    page.locator('#commentText').fill('Thích chương này');page.locator('#commentForm button[type="submit"]').click();page.wait_for_selector('#communityMsg');assert 'Đã đăng' in page.locator('#communityMsg').inner_text()
    assert not errors,errors
    print('PASS browser: 50 chapters; 10 themes; 479 wiki entries, 10 long; mobile; malformed URL; theme switch; comment UI mock API')
    browser.close()
