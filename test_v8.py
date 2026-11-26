from pathlib import Path
import os, subprocess, tempfile, time, urllib.request, urllib.error, http.cookiejar, json, sqlite3, sys
from contextlib import contextmanager
root=Path(__file__).resolve().parent
old=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root.parent/'torejahanta-v7'
base='http://127.0.0.1:8768/'
@contextmanager
def run(folder,env):
    p=subprocess.Popen([sys.executable,str(folder/'server.py')],env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    try:
        for _ in range(60):
            if p.poll() is not None:raise RuntimeError(p.stdout.read())
            try:urllib.request.urlopen(base+'api/health',timeout=.5).read();break
            except OSError:time.sleep(.1)
        else:raise RuntimeError('Server unavailable')
        yield
    finally:
        p.terminate();p.wait(timeout=5);print(p.stdout.read().strip())
def client():
    return urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
def api(path,body=None,op=None,origin=base.rstrip('/')):
    req=urllib.request.Request(base+'api/'+path,data=json.dumps(body).encode() if body is not None else None,headers={'Content-Type':'application/json','X-Archive-Request':'1','Origin':origin})
    return json.load((op.open if op else urllib.request.urlopen)(req,timeout=8))
def reject(path,body,code,**kwargs):
    try:api(path,body,**kwargs);raise AssertionError('Unexpected success '+path)
    except urllib.error.HTTPError as e:assert e.code==code,(path,e.code,code)
with tempfile.TemporaryDirectory() as data:
    env={k:v for k,v in os.environ.items() if not k.startswith('ARCHIVE_') and k!='RENDER_EXTERNAL_URL'}
    env.update(ARCHIVE_DATA=data,ARCHIVE_HOST='127.0.0.1',PORT='8768',ARCHIVE_ADMIN_NAME='testauthor',ARCHIVE_ADMIN_PASSWORD='test-only-admin-password')
    reader,admin,other=client(),client(),client()
    with run(old,env):
        assert api('health')['version']=='7.0'
        api('register',{'name':'ReaderV7','password':'test-only-reader-password'},reader)
        api('login',{'name':'testauthor','password':'test-only-admin-password'},admin)
        api('progress',{'progress':{'read':{'1/40':True},'saved':{'1/40':True}}},reader)
        api('comment',{'chapter':'1/40','body':'Bình luận công khai cũ.'},reader)
        cid=api('admin/comments',op=admin)['comments'][0]['id'];api('admin/moderate',{'id':cid,'action':'approved'},admin)
        api('comment',{'chapter':'1/40','body':'Bình luận chờ duyệt cũ.'},reader)
        api('rate',{'chapter':'1/40','score':5},reader);api('view',{'chapter':'1/40'},reader)
        prose=json.loads((old/'story.json').read_text())[0]['chapters']['40']['text']
        api('admin/publish',{'chapter':'1/40','title':'Old publication','text':prose},admin)
    with run(root,env):
        assert api('health')['version']=='8.0'
        assert api('me',op=reader)['user']['name']=='ReaderV7'
        assert api('progress',op=reader)['progress']['read']['1/40']
        d=api('chapter?chapter=1%2F40');assert len(d['comments'])==1 and d['average']==5 and d['views']==1
        assert api('publications')['chapters']['1/40']['title']=='Old publication'
        assert api('comment',{'chapter':'1/41','body':'Chương mới rất hay.'},reader)['pending'] is False
        comments=api('chapter?chapter=1%2F41')['comments'];assert len(comments)==1 and comments[0]['body']=='Chương mới rất hay.' and 'user_id' not in comments[0]
        cid=comments[0]['id'];assert api('chapter?chapter=1%2F41',op=reader)['comments'][0]['mine']
        reject('comment',{'chapter':'1/41','body':'Chương mới rất hay.'},409,op=reader)
        reject('comment',{'chapter':'1/41','body':'Liên hệ test@example.com'},400,op=reader)
        reject('comment',{'chapter':'1/41','body':'Đọc thêm https://example.com'},400,op=reader)
        reject('comment',{'chapter':'1/41','body':'Số 0912345678'},400,op=reader)
        reject('comment',{'chapter':'1/41','body':'guest'},401)
        reject('admin/moderate',{'id':cid,'action':'rejected'},403,op=reader)
        api('register',{'name':'AnotherReader','password':'test-only-other-password'},other)
        api('comment/report',{'id':cid},other);api('comment/report',{'id':cid},other)
        report=next(x for x in api('admin/comments',op=admin)['comments'] if x['id']==cid);assert report['reports']==1
        reject('comment/delete',{'id':cid},404,op=other)
        api('admin/moderate',{'id':cid,'action':'rejected'},admin);assert not api('chapter?chapter=1%2F41')['comments']
        api('comment/delete',{'id':cid},reader)
        assert api('me',op=admin)['user']['role']=='admin'
        reject('login',{},403,origin='https://invalid.example')
    with sqlite3.connect(Path(data)/'archive.sqlite3') as c:
        assert c.execute('SELECT COUNT(*) FROM comments WHERE status="pending"').fetchone()[0]==1
        assert c.execute('SELECT COUNT(*) FROM comment_reports').fetchone()[0]==0
    print('PASS V7->V8 migration, session, progress, publication, direct comments, reports, duplicate prevention, contact filter, owner deletion, admin hide, existing pending preserved, origin rejection')
