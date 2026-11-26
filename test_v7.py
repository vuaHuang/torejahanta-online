from pathlib import Path
from playwright.sync_api import sync_playwright
import os,subprocess,tempfile,time,urllib.request,json,http.cookiejar
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as data:
 env={**os.environ,'ARCHIVE_DATA':data,'ARCHIVE_ADMIN_NAME':'testauthor','ARCHIVE_ADMIN_PASSWORD':'test-only-password-789','PORT':'8765','ARCHIVE_HOST':'127.0.0.1'}
 proc=subprocess.Popen(['python',str(root/'server.py')],env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
 url='http://127.0.0.1:8765/'
 try:
  for _ in range(35):
   try:urllib.request.urlopen(url+'api/me',timeout=.5).read();break
   except OSError:time.sleep(.15)
  else:raise RuntimeError('Cannot reach local HTTP server')
  def client():
   op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
   def api(path,body=None):
    req=urllib.request.Request(url+'api/'+path,data=json.dumps(body).encode() if body is not None else None,headers={'Content-Type':'application/json','X-Archive-Request':'1','Origin':url.rstrip('/')});return json.load(op.open(req,timeout=8))
   return api
  reader=client();admin=client();guest=client()
  assert guest('health')['version']=='7.0'
  try:
   req=urllib.request.Request(url+'api/register',data=b'{}',headers={'Content-Type':'application/json','X-Archive-Request':'1','Origin':'https://other.example'});urllib.request.urlopen(req,timeout=8);raise AssertionError('Cross-origin accepted')
  except urllib.error.HTTPError as e:assert e.code==403
  assert reader('register',{'name':'ReaderTest','password':'reader-test-password-123'})['user']['role']=='reader'
  assert reader('me')['user']['name']=='ReaderTest'
  reader('progress',{'progress':{'read':{'1/21':True},'saved':{'1/21':True}}});assert reader('progress')['progress']['read']['1/21']
  reader('view',{'chapter':'1/21'});reader('rate',{'chapter':'1/21','score':5});reader('comment',{'chapter':'1/21','body':'Tôi thích chương này.'});assert guest('chapter?chapter=1%2F21')['comments']==[]
  try:reader('admin/comments');raise AssertionError('reader can moderate')
  except urllib.error.HTTPError as e:assert e.code==403
  admin('login',{'name':'testauthor','password':'test-only-password-789'});cid=admin('admin/comments')['comments'][0]['id'];admin('admin/moderate',{'id':cid,'action':'approved'});d=guest('chapter?chapter=1%2F21');assert d['comments'][0]['body']=='Tôi thích chương này.' and d['average']==5 and d['views']==1
  t=json.loads((root/'story.json').read_text())[0]['chapters']['21']['text'];admin('admin/publish',{'chapter':'1/21','title':'Temporary test','text':t});assert guest('publications')['chapters']['1/21']['title']=='Temporary test';admin('admin/unpublish',{'chapter':'1/21'});assert not guest('publications')['chapters'];print('PASS server register/login, permissions, progress, views, rating, moderation, publication',flush=True)
  with sync_playwright() as p:
   browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);page=browser.new_page(viewport={'width':1440,'height':960});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   page.set_content((root/'index.html').read_text(encoding='utf-8'),wait_until='domcontentloaded')
   def route(h):page.evaluate('(h)=>{location.hash=h;render()}',h)
   route('account');assert 'offline' in page.locator('main').inner_text()
   route('part/1');page.wait_for_selector('.chapter-row');assert page.locator('.chapter-row').count()==139
   for n in range(1,41):
    count=page.evaluate(f'wc(chapter(getPart(1),{n}).text)');assert 2000<=count<=5000,(n,count)
   route('wiki');page.wait_for_selector('.wiki-tile');assert page.locator('.wiki-tile').count()==454
   page.locator('#wikiSearch').fill('Thư viện sống');assert page.locator('.wiki-tile').count()>0
   route('read/1/40');page.wait_for_selector('.prose');page.screenshot(path='/mnt/data/Torejahanta_V7_Reader.png')
   page.set_viewport_size({'width':390,'height':844});route('read/1/31');page.wait_for_selector('.prose');assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1');page.screenshot(path='/mnt/data/Torejahanta_V7_Mobile.png')
   route('wiki');assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
   # Preview the authenticated UI without making browser network requests.
   page.set_viewport_size({'width':1440,'height':960});page.evaluate("online={active:true,user:{name:'Author',role:'admin'}}")
   route('admin');page.wait_for_selector('#publishForm');page.locator('#adminChapter').fill('40');page.locator('[data-online=load-chapter]').click();assert len(page.locator('#adminText').input_value())>5000;page.screenshot(path='/mnt/data/Torejahanta_V7_Admin.png')
   assert not errors,errors;print('PASS browser 40 chapters, Wiki, offline account UI, mobile, admin editor preview (mock login)',flush=True);browser.close()
 finally:
  proc.terminate();proc.wait(timeout=5);print(proc.stdout.read())
