"""Integration regression: temporary V6 database -> V7; Render URL fallback without real external service."""
import os, sys, subprocess, tempfile, time, json, urllib.request, urllib.error, http.cookiejar, sqlite3
from pathlib import Path
from contextlib import contextmanager
root=Path(__file__).resolve().parent
old=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root.parent/'torejahanta-v6'
base='http://127.0.0.1:8766/'
@contextmanager
def run(folder, env):
    p=subprocess.Popen([sys.executable,str(folder/'server.py')],env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    try:
        for _ in range(60):
            if p.poll() is not None:raise RuntimeError(p.stdout.read())
            try:urllib.request.urlopen(base+'api/me',timeout=.4).read();break
            except OSError:time.sleep(.1)
        else:raise RuntimeError('Server not ready')
        yield
    finally:
        p.terminate();p.wait(timeout=5);print(p.stdout.read().strip())

def api(path,body=None,op=None,origin=base.rstrip('/'),headers=None):
    h={'Content-Type':'application/json','X-Archive-Request':'1','Origin':origin}
    h.update(headers or {})
    req=urllib.request.Request(base+'api/'+path,data=json.dumps(body).encode() if body is not None else None,headers=h)
    with (op.open if op else urllib.request.urlopen)(req,timeout=8) as r:return json.load(r),dict(r.headers)

def client():return urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))

def reject(path,body,code,**kw):
    try:api(path,body,**kw);raise AssertionError('unexpected success')
    except urllib.error.HTTPError as e:assert e.code==code,(e.code,code)

with tempfile.TemporaryDirectory() as tmp:
    env={k:v for k,v in os.environ.items() if not k.startswith('ARCHIVE_') and k!='RENDER_EXTERNAL_URL'}
    env.update(ARCHIVE_DATA=tmp,ARCHIVE_HOST='127.0.0.1',PORT='8766',ARCHIVE_ADMIN_NAME='testadmin',ARCHIVE_ADMIN_PASSWORD='example-testing-admin-pass')
    reader=client();admin=client()
    with run(old,env):
        api('register',{'name':'ReaderV6','password':'example-testing-reader-pass'},op=reader)
        api('progress',{'progress':{'read':{'1/30':True},'saved':{'1/20':True}}},op=reader)
        api('comment',{'chapter':'1/30','body':'Chương hay.'},op=reader)
        api('rate',{'chapter':'1/30','score':4},op=reader)
        api('view',{'chapter':'1/30'},op=reader)
        api('login',{'name':'testadmin','password':'example-testing-admin-pass'},op=admin)
        cid=api('admin/comments',op=admin)[0]['comments'][0]['id'];api('admin/moderate',{'id':cid,'action':'approved'},op=admin)
        prose=json.loads((old/'story.json').read_text(encoding='utf-8'))[0]['chapters']['30']['text']
        api('admin/publish',{'chapter':'1/30','title':'V6 preserved test','text':prose},op=admin)
    # Test backup BEFORE upgrade, consistent and private.
    backup=Path(tmp)/'v6-backup.sqlite3';subprocess.run([sys.executable,str(root/'backup_db.py'),str(backup)],env=env,check=True)
    with sqlite3.connect(backup) as c:assert c.execute('SELECT COUNT(*) FROM users').fetchone()[0]==2
    with run(root,env):
        assert api('health')[0]['version']=='7.0'
        assert api('me',op=reader)[0]['user']['name']=='ReaderV6'
        assert api('progress',op=reader)[0]['progress']['read']['1/30']
        assert api('progress',op=reader)[0]['progress']['saved']['1/20']
        ch=api('chapter?chapter=1%2F30')[0];assert ch['comments'][0]['body']=='Chương hay.' and ch['average']==4 and ch['views']==1
        assert api('publications')[0]['chapters']['1/30']['title']=='V6 preserved test'
        assert api('me',op=admin)[0]['user']['role']=='admin'
        assert api('login',{'name':'ReaderV6','password':'example-testing-reader-pass'})[0]['user']['name']=='ReaderV6'
    # Simulate the public Render Origin over the local HTTP socket; no real TLS or host access.
    env['RENDER_EXTERNAL_URL']='https://example.onrender.com'
    with run(root,env):
        h=api('health')[0];assert h['originConfigured'] and h['secureCookie']
        d,headers=api('register',{'name':'ProxyTest','password':'example-proxy-password'},origin='https://example.onrender.com')
        assert d['user']['role']=='reader' and 'Secure' in headers['Set-Cookie']
        reject('login',{},403,origin='https://other.example')
        reject('login',{},403,origin='https://example.onrender.com',headers={'Sec-Fetch-Site':'cross-site'})
        reject('login',{},403,origin='https://example.onrender.com',headers={'X-Archive-Request':'0'})
    env['ARCHIVE_ORIGIN']=' https://custom.example/ '
    with run(root,env):
        d,_=api('login',{'name':'ReaderV6','password':'example-testing-reader-pass'},origin='https://custom.example');assert d['user']['name']=='ReaderV6'
        reject('login',{},403,origin='https://example.onrender.com')
print('PASS V6->V7 account/password/session/progress/comment/rating/view/publication preservation; consistent backup; Render origin fallback, custom origin override, Secure cookie and rejection tests.')
