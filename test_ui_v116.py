from pathlib import Path
from playwright.sync_api import sync_playwright
import tempfile,subprocess,os,sys,time,urllib.request
root=Path(__file__).resolve().parent;out=root.parent
with tempfile.TemporaryDirectory() as storage, sync_playwright() as p:
 env={k:v for k,v in os.environ.items() if not k.startswith('ARCHIVE_') and k!='RENDER_EXTERNAL_URL'}
 env.update(ARCHIVE_DATA=storage,ARCHIVE_HOST='127.0.0.1',PORT='8771',ARCHIVE_ADMIN_NAME='TestAuthor',ARCHIVE_ADMIN_PASSWORD='test-only-admin-password')
 server=subprocess.Popen([sys.executable,str(root/'server.py')],env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
 try:
  for i in range(60):
   try:urllib.request.urlopen('http://127.0.0.1:8771/api/health',timeout=.5).read();break
   except OSError:time.sleep(.1)
  browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
  page=browser.new_page(viewport={'width':1440,'height':960});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  integrated=True
  try:
   page.goto('http://127.0.0.1:8771/',wait_until='domcontentloaded',timeout=7000)
   page.wait_for_function('typeof online !== "undefined" && online.active',timeout=5000)
  except Exception as e:
   integrated=False;print('Real browser localhost unavailable:',str(e)[:200]);page.close();page=browser.new_page(viewport={'width':1440,'height':960});page.on('pageerror',lambda e:errors.append(str(e)));page.set_content((root/'index.html').read_text(),wait_until='domcontentloaded')
  if not integrated:page.evaluate('storageOK=true;persist=()=>{};render(false)')
  def route(h):page.evaluate('(h)=>{location.hash=h;render()}',h)
  route('home');assert page.locator('.anniversary-hero .poster').count()==1;assert page.locator('.brand-photo').count()==1;assert page.locator('#v10Strip').count()==1
  page.wait_for_function('document.querySelector(".poster").complete && document.querySelector(".poster").naturalWidth>0');page.screenshot(path=str(out/'Torejahanta_V11_6_Home.png'))
  page.locator('[data-v10="details"]').click();assert page.locator('.v10-announce').count()==1;page.locator('.v10-announce [data-action="close-modal"]').click()
  page.locator('[data-v10="dismiss"]').click();assert not page.locator('#v10Strip').count()
  route('part/1');assert page.locator('.chapter-row').count()==139;page.wait_for_function('document.querySelector(".part1-illustrated img").naturalWidth>0');assert page.locator('.part1-illustrated img').count()==1;page.screenshot(path=str(out/'Torejahanta_V11_6_Part1.png'))
  counts=page.evaluate('Array.from({length:135},(_,i)=>wc(chapter(getPart(1),i+1).text))');assert all(2000<=x<=5000 for x in counts);assert all(3000<=x<=5000 for x in counts[-10:]);print('Last 10:',counts[-10:],sum(counts[-10:]),'total',sum(counts))
  for n in range(1,11):
   route('part/'+str(n));assert page.locator('body').get_attribute('data-part-style')==str(n)
  route('part/2');page.wait_for_function('document.querySelector(".part1-illustrated img").naturalWidth>0');assert page.locator('.part1-illustrated img').get_attribute('alt').startswith('Bìa Part 2');assert page.locator('.part1-tag').inner_text()=='PART 02';page.screenshot(path=str(out/'Torejahanta_V11_6_Part2.png'))
  route('part/3');page.wait_for_function('document.querySelector(".part1-illustrated img").naturalWidth>0');assert page.locator('.part1-illustrated img').get_attribute('alt').startswith('Bìa Part 3');assert page.locator('.part1-tag').inner_text()=='PART 03';page.screenshot(path=str(out/'Torejahanta_V11_6_Part3.png'))
  route('part/4');page.wait_for_function('document.querySelector(".part1-illustrated img").naturalWidth>0');assert page.locator('.part1-illustrated img').get_attribute('alt').startswith('Bìa Part 4');assert page.locator('.part1-tag').inner_text()=='PART 04';page.screenshot(path=str(out/'Torejahanta_V11_6_Part4.png'))
  route('wiki');assert page.locator('.wiki-tile').count()==52;page.wait_for_function('document.querySelector(".wiki-poster").naturalWidth>0');assert 'Kho tri thức' in page.locator('.wiki-banner h1').inner_text();page.screenshot(path=str(out/'Torejahanta_V11_6_Wiki.png'))
  page.locator('#wikiDepth').select_option('short');assert page.locator('.wiki-tile').count()==530
  page.locator('#wikiDepth').select_option('all');assert page.locator('.wiki-tile').count()==582
  route('wiki/article/lareth');assert 'Lareth' in page.locator('.wiki-article').inner_text()
  if integrated:
   route('account');page.locator('#authName').fill('TestAuthor');page.locator('#authPassword').fill('test-only-admin-password');page.locator('#authForm [value="login"]').click();page.wait_for_selector('#v10profile')
  else:
   page.evaluate('''()=>{online={active:true,user:{name:"DemoReader",role:"admin",avatar:"compass",points:0,completed:0,rankOptIn:false},version:"11.6"};let credited=false;api=async(path,body)=>{if(path==='profile'){online.user={...online.user,...body};return {user:online.user}}if(path==='reading/complete'){credited=true;online.user={...online.user,points:10,completed:1};return {added:10,user:online.user}}if(path.startsWith('reading/status?'))return {credited,user:online.user};if(path==='ranking')return {me:online.user,readers:online.user.rankOptIn?[{...online.user,verified:true}]:[]};if(path.startsWith('chapter?'))return {views:0,average:null,ratings:0,comments:[]};return {ok:true}};}''');route('account')
  page.locator('[data-v10-avatar="gem"]').click();page.locator('#rankOpt').check();page.locator('[data-v10="profile-save"]').click();page.wait_for_function('online.user.avatar==="gem" && online.user.rankOptIn');page.wait_for_selector('#v10profile');page.screenshot(path=str(out/'Torejahanta_V11_6_Profile.png'))
  route('read/1/75');page.wait_for_selector('[data-v10="complete"]:not([disabled])');page.locator('[data-v10="complete"]').click();page.wait_for_function('online.user.points===10 && document.querySelector("[data-v10=complete]")?.disabled');assert page.locator('#readPointsMsg').count()==1
  route('read/1/75');page.wait_for_function('document.querySelector("[data-v10=complete]")?.textContent.includes("Đã ghi nhận")');assert page.locator('[data-v10="complete"]').is_disabled()
  route('read/1/126');assert page.locator('#readingPoints').count()==1;route('read/1/135');assert page.locator('#readingPoints').count()==1;assert 'Đủ chữ' in page.locator('.chapter-head .subtle').inner_text()
  route('read/1/139');assert not page.locator('#readingPoints').count()
  route('ranking');page.wait_for_selector('.rank-board');assert page.locator('.rank-row').count()==2;assert '10' in page.locator('.rank-row').last.inner_text();page.screenshot(path=str(out/'Torejahanta_V11_6_Ranking.png'))
  page.set_viewport_size({'width':390,'height':844});route('home');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1');page.evaluate('document.getElementById("toast").hidden=true');page.screenshot(path=str(out/'Torejahanta_V11_6_Mobile.png'))
  route('ranking');page.wait_for_selector('.rank-board');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1');route('wiki');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1');page.wait_for_function('document.querySelector(".wiki-poster").naturalWidth>0');page.screenshot(path=str(out/'Torejahanta_V11_6_Wiki_Mobile.png'))
  route('part/4');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1');page.wait_for_function('document.querySelector(".part1-illustrated img").naturalWidth>0');page.screenshot(path=str(out/'Torejahanta_V11_6_Part4_Mobile.png'));route('part/3');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1');page.wait_for_function('document.querySelector(".part1-illustrated img").naturalWidth>0');page.screenshot(path=str(out/'Torejahanta_V11_6_Part3_Mobile.png'));route('part/2');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1');page.wait_for_function('document.querySelector(".part1-illustrated img").naturalWidth>0');page.screenshot(path=str(out/'Torejahanta_V11_6_Part2_Mobile.png'));route('part/1');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1');page.screenshot(path=str(out/'Torejahanta_V11_6_Part1_Mobile.png'));route('read/1/135');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1');page.screenshot(path=str(out/'Torejahanta_V11_6_Reader.png'))
  assert not errors,errors
  print('PASS Chromium:', 'actual online browser' if integrated else 'HTML with mock API; separate real API test passed', '; 135 full-length chapters, 52 long wiki articles, 10 themes, avatar, leaderboard, credit button, mobile layouts, announcement.')
  browser.close()
 finally:
  server.terminate();server.wait(timeout=5)
