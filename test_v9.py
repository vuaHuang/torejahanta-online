from pathlib import Path
import os, subprocess, tempfile, time, urllib.request, urllib.error, http.cookiejar, json, sqlite3, sys
from contextlib import contextmanager
root=Path(__file__).resolve().parent
old=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root.parent/'torejahanta-v8'
base='http://127.0.0.1:8769/'
@contextmanager
def run(folder,env):
    p=subprocess.Popen([sys.executable,str(folder/'server.py')],env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    try:
        for _ in range(70):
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
    reader,admin,other=client(),client(),client()
    with run(old,env):
        assert api('health')['version']=='8.0'
        api('register',{'name':'ReaderV8','password':'test-only-reader-password','role':'admin','verified':True},reader)
        api('login',{'name':'testauthor','password':'test-only-admin-password'},admin)
        api('progress',{'progress':{'read':{'1/50':True},'saved':{'1/50':True}}},reader)
        api('comment',{'chapter':'1/50','body':'Bình luận của quản trị viên.'},admin)
        api('comment',{'chapter':'1/50','body':'Bình luận độc giả.'},reader)
        api('rate',{'chapter':'1/50','score':5},reader);api('view',{'chapter':'1/50'},reader)
        prose=json.loads((old/'story.json').read_text())[0]['chapters']['50']['text']
        api('admin/publish',{'chapter':'1/50','title':'Old publication','text':prose},admin)
    with run(root,env):
        assert api('health')['version']=='9.0'
        assert api('me',op=reader)['user']['role']=='reader'
        assert api('me',op=admin)['user']['role']=='admin'
        assert api('progress',op=reader)['progress']['saved']['1/50']
        d=api('chapter?chapter=1%2F50');assert d['average']==5 and d['views']==1 and len(d['comments'])==2
        assert {x['name']:x['verified'] for x in d['comments']}=={'testauthor':True,'ReaderV8':False}
        assert all('user_id' not in x and 'author_role' not in x for x in d['comments'])
        assert api('publications')['chapters']['1/50']['title']=='Old publication'
        assert api('comment',{'chapter':'1/51','body':'Bình luận mới.','verified':True,'role':'admin'},reader)['pending'] is False
        c=api('chapter?chapter=1%2F51',op=reader)['comments'][0];assert c['mine'] and c['verified'] is False
        api('comment',{'chapter':'1/51','body':'Chào các độc giả.'},admin)
        assert api('chapter?chapter=1%2F51')['comments'][0]['verified'] is True
        assert api('admin/comments',op=admin)['comments'][0]['verified']==1
        reject('admin/moderate',{'id':c['id'],'action':'rejected'},403,op=reader)
        reject('comment',{'chapter':'1/51','body':'guest'},401)
        reject('login',{},403,origin='https://invalid.example')
        api('register',{'name':'AnotherReader','password':'test-only-other-password'},other)
        api('comment/report',{'id':c['id']},other);api('comment/report',{'id':c['id']},other)
        assert next(x for x in api('admin/comments',op=admin)['comments'] if x['id']==c['id'])['reports']==1
        api('admin/moderate',{'id':c['id'],'action':'rejected'},admin)
        assert len(api('chapter?chapter=1%2F51')['comments'])==1
        api('comment/delete',{'id':c['id']},reader)
    with sqlite3.connect(Path(data)/'archive.sqlite3') as c:assert c.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
    print('PASS V8->V9 migration, sessions, progress, publication, existing/new admin badges, reader cannot spoof, direct comments, report/hide/delete, origin rejection, SQLite integrity')
