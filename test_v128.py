from pathlib import Path
import os, subprocess, tempfile, time, urllib.request, urllib.error, http.cookiejar, json, sqlite3, sys
from contextlib import contextmanager
root=Path(__file__).resolve().parent
old=Path(sys.argv[1]).resolve()
base='http://127.0.0.1:8769/'
@contextmanager
def run(folder,env):
    p=subprocess.Popen([sys.executable,str(folder/'server.py')],env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    try:
        for _ in range(80):
            if p.poll() is not None:raise RuntimeError(p.stdout.read())
            try:urllib.request.urlopen(base+'api/health',timeout=.5).read();break
            except OSError:time.sleep(.1)
        else:raise RuntimeError('Server unavailable')
        yield
    finally:
        p.terminate();p.wait(timeout=5);print(p.stdout.read().strip())
def client():return urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
def api(path,body=None,op=None,origin=base.rstrip('/')):
    req=urllib.request.Request(base+'api/'+path,data=json.dumps(body).encode() if body is not None else None,headers={'Content-Type':'application/json','X-Archive-Request':'1','Origin':origin})
    return json.load((op.open if op else urllib.request.urlopen)(req,timeout=8))
def reject(path,body,code,**kw):
    try:api(path,body,**kw);raise AssertionError('Unexpected success '+path)
    except urllib.error.HTTPError as e:assert e.code==code,(path,e.code,code)
with tempfile.TemporaryDirectory() as data:
    env={k:v for k,v in os.environ.items() if not k.startswith('ARCHIVE_') and k!='RENDER_EXTERNAL_URL'}
    env.update(ARCHIVE_DATA=data,ARCHIVE_HOST='127.0.0.1',PORT='8769',ARCHIVE_ADMIN_NAME='testauthor',ARCHIVE_ADMIN_PASSWORD='test-only-admin-password')
    reader=client();admin=client()
    with run(old,env):
        assert api('register',{'name':'TestReader','password':'test-only-reader-password'},reader)['user']['role']=='reader'
        assert api('login',{'name':'testauthor','password':'test-only-admin-password'},admin)['user']['role']=='admin'
        api('comment',{'chapter':'1/1','body':'Test comment before migration.'},reader)
        api('rate',{'chapter':'1/1','score':4},reader)
        api('progress',{'progress':{'read':{'1/1':True},'saved':{'1/1':True}}},reader)
        api('profile',{'avatar':'gem','rankOptIn':True},reader)
        assert api('reading/complete',{'chapter':'1/61'},reader)['added']==10
        chapter_text=json.loads((root/'story.json').read_text())[0]['chapters']['61']['text']
        api('admin/publish',{'chapter':'1/71','title':'Test publication','text':chapter_text},admin)
    with run(root,env):
        assert api('health')['version']=='12.8'
        u=api('me',op=reader)['user'];assert u['name']=='TestReader' and u['points']==10 and u['rankOptIn'] and u['avatar']=='gem'
        assert api('me',op=admin)['user']['role']=='admin'
        assert api('progress',op=reader)['progress']['read']['1/1']
        assert '1/71' in api('publications')['chapters']
        assert api('chapter?chapter=1/1',op=reader)['comments'][0]['body']=='Test comment before migration.'
        assert api('ranking')['readers'][0]['points']==10
        reject('reading/complete',{'chapter':'1/61'},401)
        reject('reading/complete',{'chapter':'2/107'},400,op=reader)
        assert api('reading/status?chapter=1/139',op=reader)['credited'] is False
        assert api('reading/status?chapter=2/6',op=reader)['credited'] is False
        assert api('reading/status?chapter=2/97',op=reader)['credited'] is False
        for n in range(126,136):
            assert api('reading/status?chapter=1/'+str(n),op=reader)['credited'] is False
        assert api('reading/complete',{'chapter':'1/126'},reader)['added']==10
        assert api('reading/complete',{'chapter':'1/126'},reader)['added']==0
        reject('profile',{'avatar':'<script>','rankOptIn':True},400,op=reader)
        reject('profile',{'avatar':'gem','rankOptIn':True},403,op=reader,origin='https://other.invalid')
        assert api('profile',{'avatar':'gem','rankOptIn':True},reader)['user']['avatar']=='gem'
        a=api('reading/complete',{'chapter':'1/61','points':999999},reader);assert a['added']==0 and a['user']['points']==20
        a=api('reading/complete',{'chapter':'1/61'},reader);assert a['added']==0 and a['user']['points']==20
        assert api('reading/status?chapter=1/61',op=reader)['credited']
        a=api('reading/complete',{'chapter':'1/75'},reader);assert a['user']['points']==30
        a=api('reading/complete',{'chapter':'1/71'},reader);assert a['user']['points']==40
        ranked=api('ranking')['readers'];assert len(ranked)==1 and ranked[0]['points']==40 and ranked[0]['avatar']=='gem' and not ranked[0]['verified']
        assert set(ranked[0])=={'name','avatar','points','completed','verified'}
        assert api('chapter?chapter=1/1')['comments'][0]['avatar']=='gem'
        api('profile',{'avatar':'moon','rankOptIn':False},reader);assert api('ranking')['readers']==[] and api('me',op=reader)['user']['points']==40
        api('progress',{'progress':{'read':{'1/139':True},'saved':{}}},reader);assert api('me',op=reader)['user']['points']==40
        assert api('reading/complete',{'chapter':'1/139'},reader)['added']==10
        assert api('reading/complete',{'chapter':'2/6'},reader)['added']==10
        assert api('reading/complete',{'chapter':'2/6'},reader)['added']==0
        assert api('reading/complete',{'chapter':'2/7'},reader)['added']==10
        assert api('reading/complete',{'chapter':'2/16'},reader)['added']==10
        assert api('reading/complete',{'chapter':'2/16'},reader)['added']==0
        assert api('reading/complete',{'chapter':'2/17'},reader)['added']==10
        assert api('reading/complete',{'chapter':'2/26'},reader)['added']==10
        assert api('reading/complete',{'chapter':'2/26'},reader)['added']==0
        assert api('reading/complete',{'chapter':'2/36'},reader)['added']==10
        assert api('reading/complete',{'chapter':'2/106'},reader)['added']==10
        assert api('reading/complete',{'chapter':'2/106'},reader)['added']==0
        api('account/delete',{'password':'test-only-reader-password'},reader);assert api('me',op=reader)['user'] is None
        with sqlite3.connect(Path(data)/'archive.sqlite3') as c:assert c.execute('SELECT COUNT(*) FROM reading_credits').fetchone()[0]==0
print('PASS: V12.7 -> V12.8 existing accounts/sessions/comments/ratings/progress/publications; avatar validation; opt-in ranking; no duplicate credits; reject outline and anonymous; cross-origin rejected; account deletion cascades.')
