from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
out=root.parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
    page=browser.new_page(viewport={'width':1440,'height':960});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content((root/'index.html').read_text(encoding='utf-8'),wait_until='domcontentloaded')
    def route(h):page.evaluate('(h)=>{location.hash=h;render()}',h)
    route('home');assert 'Ấn bản' not in page.locator('#app').inner_text();assert not page.locator('a[href="#studio"]').count()
    route('studio');assert 'Không tìm thấy' in page.locator('#app').inner_text()
    route('part/1');assert page.locator('.chapter-row').count()==139
    counts=[page.evaluate(f'wc(chapter(getPart(1),{n}).text)') for n in range(1,61)];assert all(2000<=n<=5000 for n in counts),counts
    print('Ch. 51–60:',counts[50:],'total',sum(counts[50:]),'all',sum(counts))
    for n in range(1,11):
        route('part/'+str(n));assert page.locator('body').get_attribute('data-part-style')==str(n);assert page.locator('.part-ribbon').count()==1
    route('read/1/60');assert page.locator('.prose').count()==1;assert not page.locator('[data-action="edit"],[data-action="writing-prompt"]').count()
    page.evaluate('state.drafts["1/60"]={title:"OLD PERSONAL EDIT",text:"old"};render(false)');assert 'OLD PERSONAL EDIT' not in page.locator('.chapter-head').inner_text()
    page.screenshot(path=str(out/'Torejahanta_V9_Reader.png'))
    route('wiki');assert page.locator('.wiki-tile').count()==20;assert page.locator('#wikiDepth').input_value()=='long'
    page.screenshot(path=str(out/'Torejahanta_V9_Wiki.png'))
    page.locator('#wikiDepth').select_option('short');assert page.locator('.wiki-tile').count()==484
    page.locator('#wikiDepth').select_option('all');assert page.locator('.wiki-tile').count()==504
    page.locator('#wikiReset').click();assert page.locator('.wiki-tile').count()==20
    route('wiki/article/char-1-9');assert 'Akiyama Hajime' in page.locator('.wiki-article').inner_text();assert page.locator('.wiki-section').count()>=6;assert not page.locator('[data-wiki-prompt]').count()
    route('wiki/article/%');assert 'Không tìm thấy' in page.locator('#app').inner_text()
    page.set_viewport_size({'width':390,'height':844});route('read/1/51');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1');page.screenshot(path=str(out/'Torejahanta_V9_Mobile.png'))
    route('wiki');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    page.evaluate('()=>{online={active:true,user:{name:"testauthor",role:"admin"},version:"9.0"};api=async(path,body)=>path.startsWith("chapter?")?{views:1,average:null,ratings:0,own:null,comments:[{id:1,name:"testauthor",body:"Chào các độc giả",mine:true,verified:true},{id:2,name:"Reader",body:"Chương hay",mine:false,verified:false}]}:{ok:true,pending:false};}')
    route('account');assert page.locator('.auth-card h2 .verified-admin').count()==1;assert page.locator('a[href="#admin"]').count()==1;page.screenshot(path=str(out/'Torejahanta_V9_Verified.png'))
    page.set_viewport_size({'width':1440,'height':960});route('read/1/51');page.wait_for_selector('.comments .comment');assert page.locator('.comments .verified-admin').count()==1;assert page.locator('.comments .comment').count()==2
    assert page.locator('.comments .comment').nth(0).locator('.verified-admin').count()==1;assert page.locator('.comments .comment').nth(1).locator('.verified-admin').count()==0
    page.evaluate('document.getElementById("community").scrollIntoView()');page.screenshot(path=str(out/'Torejahanta_V9_Comments.png'))
    page.evaluate('online.user={name:"Reader",role:"reader"};render(false)');route('account');assert page.locator('.auth-card h2 .verified-admin').count()==0
    route('admin');assert 'chỉ dành cho quản trị viên' in page.locator('#app').inner_text()
    assert not errors,errors
    print('PASS Chromium: 60 prose chapters; retired studio, personal editor and old edition banner; Wiki 20 long + 484 short; 10 themes; mobile; mock admin/reader badges and access')
    browser.close()
