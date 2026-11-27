"""Same-origin community server, Python 3.10+, standard library only.
Use behind a trusted HTTPS reverse proxy for public hosting. See README.
"""
import os, json, sqlite3, secrets, hashlib, hmac, time, re, threading
from pathlib import Path
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from http.cookies import SimpleCookie
from urllib.parse import urlsplit,parse_qs
from contextlib import closing
ROOT=Path(__file__).resolve().parent
DATA=Path(os.getenv('ARCHIVE_DATA',str(ROOT/'data'))); DATA.mkdir(parents=True,exist_ok=True)
DB=DATA/'archive.sqlite3'
VERSION='11.3'
RENDER_URL=os.getenv('RENDER_EXTERNAL_URL','').strip().rstrip('/')
SECURE=os.getenv('ARCHIVE_SECURE_COOKIE','1' if RENDER_URL else '0')=='1'
def configured_origin(value):
    value=value.strip().rstrip('/')
    if not value:return ''
    u=urlsplit(value)
    if u.scheme not in ('http','https') or not u.hostname or u.username or u.password or u.path or u.query or u.fragment:
        raise ValueError('ARCHIVE_ORIGIN phải là origin đầy đủ, không có đường dẫn hoặc #. Ví dụ https://ten-mien.onrender.com')
    if SECURE and u.scheme!='https':raise ValueError('HTTPS bắt buộc khi bật cookie Secure.')
    return value
ORIGIN=configured_origin(os.getenv('ARCHIVE_ORIGIN','')) or configured_origin(RENDER_URL)

STORY=json.loads((ROOT/'story.json').read_text(encoding='utf-8'))
PARTS={p['id']:p['total'] for p in STORY}
READABLE={f"{p['id']}/{n}" for p in STORY for n,ch in p.get('chapters',{}).items() if ch.get('text') and len(ch['text'].split())>=2000}
for p in STORY:
    if len(p.get('opening',{}).get('text','').split())>=2000:READABLE.add(f"{p['id']}/1")
AVATARS={'compass','sun','moon','bolt','leaf','gem','wave','star','book','cloud'}
def account_public(c,u):
    if not u:return None
    profile=c.execute('SELECT avatar,rank_opt_in FROM users WHERE id=?',(u['id'],)).fetchone()
    count=c.execute('SELECT COUNT(*) FROM reading_credits WHERE user_id=?',(u['id'],)).fetchone()[0]
    return {'name':u['name'],'role':u['role'],'avatar':profile['avatar'],'rankOptIn':bool(profile['rank_opt_in']),'points':10*count,'completed':count}

TTL=7*86400; MAX_BODY=240000; ITER=600000

def db():
    c=sqlite3.connect(DB,timeout=10); c.row_factory=sqlite3.Row;c.execute('PRAGMA foreign_keys=ON');return c

def pw_hash(password,salt): return hashlib.pbkdf2_hmac('sha256',password.encode(),bytes.fromhex(salt),ITER).hex()
def digest(token): return hashlib.sha256(token.encode()).hexdigest()
def valid_key(k):
    if not isinstance(k,str) or not re.fullmatch(r'\d{1,2}/\d{1,3}',k): return False
    a,b=map(int,k.split('/'));return k==f'{a}/{b}' and a in PARTS and 1<=b<=PARTS[a]
def valid_name(s): return isinstance(s,str) and bool(re.fullmatch(r'[A-Za-z0-9_]{3,24}',s))
def valid_password(s): return isinstance(s,str) and 12<=len(s)<=128

def init():
    with closing(db()) as c,c:
        c.executescript('''PRAGMA journal_mode=WAL;
        CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY,name TEXT UNIQUE COLLATE NOCASE,salt TEXT NOT NULL,hash TEXT NOT NULL,role TEXT NOT NULL DEFAULT 'reader',progress TEXT NOT NULL DEFAULT '{}');
        CREATE TABLE IF NOT EXISTS sessions(token TEXT PRIMARY KEY,user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,expires INTEGER NOT NULL);
        CREATE TABLE IF NOT EXISTS comments(id INTEGER PRIMARY KEY,chapter TEXT NOT NULL,user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,body TEXT NOT NULL,status TEXT NOT NULL DEFAULT 'pending',created INTEGER NOT NULL);
        CREATE TABLE IF NOT EXISTS ratings(chapter TEXT,user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,score INTEGER CHECK(score BETWEEN 1 AND 5),PRIMARY KEY(chapter,user_id));
        CREATE TABLE IF NOT EXISTS views(chapter TEXT PRIMARY KEY,count INTEGER NOT NULL DEFAULT 0);
        CREATE TABLE IF NOT EXISTS publications(chapter TEXT PRIMARY KEY,title TEXT NOT NULL,text TEXT NOT NULL,updated INTEGER NOT NULL);
        CREATE TABLE IF NOT EXISTS comment_reports(comment_id INTEGER REFERENCES comments(id) ON DELETE CASCADE,user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,created INTEGER NOT NULL,PRIMARY KEY(comment_id,user_id));
        CREATE INDEX IF NOT EXISTS comments_lookup ON comments(chapter,status);
        CREATE TABLE IF NOT EXISTS reading_credits(user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE, chapter TEXT NOT NULL, PRIMARY KEY(user_id,chapter));
        ''')
        cols={row['name'] for row in c.execute('PRAGMA table_info(users)')}
        if 'avatar' not in cols:c.execute("ALTER TABLE users ADD COLUMN avatar TEXT NOT NULL DEFAULT 'compass'")
        if 'rank_opt_in' not in cols:c.execute('ALTER TABLE users ADD COLUMN rank_opt_in INTEGER NOT NULL DEFAULT 0')
        c.execute('DELETE FROM sessions WHERE expires<?',(int(time.time()),))
        name=os.getenv('ARCHIVE_ADMIN_NAME','author'); password=os.getenv('ARCHIVE_ADMIN_PASSWORD')
        if password:
            if not valid_name(name) or not valid_password(password):raise ValueError('Admin: tên 3–24 ký tự, mật khẩu 12–128 ký tự.')
            existing=c.execute('SELECT id,role FROM users WHERE name=?',(name,)).fetchone()
            if existing and existing['role']!='admin':raise ValueError('Tên admin trùng tài khoản độc giả. Chọn tên khác.')
            if not existing:
                salt=secrets.token_hex(16);c.execute('INSERT INTO users(name,salt,hash,role) VALUES(?,?,?,?)',(name,salt,pw_hash(password,salt),'admin'))
            elif os.getenv('ARCHIVE_RESET_ADMIN')=='1':
                salt=secrets.token_hex(16);c.execute('UPDATE users SET salt=?,hash=? WHERE id=?',(salt,pw_hash(password,salt),existing['id']));c.execute('DELETE FROM sessions WHERE user_id=?',(existing['id'],))

LIMITS={}; LOCK=threading.Lock()
def rate(ip,action,n,period):
    now=time.monotonic();k=(ip,action)
    with LOCK:
        if len(LIMITS)>5000:
            for a in list(LIMITS):
                if not LIMITS[a] or now-LIMITS[a][-1]>3600:del LIMITS[a]
            if len(LIMITS)>10000:return False
        recent=[x for x in LIMITS.get(k,[]) if now-x<period]
        if len(recent)>=n:return False
        recent.append(now);LIMITS[k]=recent;return True

class HTTPError(Exception):
    def __init__(self,code,msg):self.code=code;self.msg=msg

def progress_clean(o):
    if not isinstance(o,dict):raise HTTPError(400,'Tiến độ không hợp lệ.')
    out={}
    for name in ('read','saved'):
        a=o.get(name,{})
        if not isinstance(a,dict):raise HTTPError(400,'Tiến độ không hợp lệ.')
        out[name]={k:True for k,v in a.items() if valid_key(k) and v is True}
    last=o.get('last');out['last']=None
    if isinstance(last,dict) and valid_key(f"{last.get('p')}/{last.get('c')}"):out['last']={'p':last['p'],'c':last['c']}
    out['theme']=o.get('theme') if o.get('theme') in ('dark','light','sepia') else 'dark'
    out['readerFont']=o.get('readerFont') if o.get('readerFont') in ('sans','serif','system') else 'sans'
    for k,lo,hi,default in [('font',16,28,20),('line',1.5,2.3,1.95)]:
        x=o.get(k);out[k]=max(lo,min(hi,x)) if isinstance(x,(int,float)) and not isinstance(x,bool) else default
    return out

class Handler(BaseHTTPRequestHandler):
    server_version='ChronicleArchive/11.3'
    def setup(self):super().setup();self.connection.settimeout(15)
    def headers_common(self):
        self.send_header('X-Content-Type-Options','nosniff');self.send_header('Referrer-Policy','no-referrer');self.send_header('X-Frame-Options','DENY');self.send_header('Permissions-Policy','camera=(), microphone=(), geolocation=()')
        self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self'; connect-src 'self'; object-src 'none'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'; worker-src 'self'")
        if SECURE:self.send_header('Strict-Transport-Security','max-age=31536000')
    def send_bytes(self,b,typ,status=200,cookie=None,cache='no-store'):
        self.send_response(status);self.headers_common();self.send_header('Content-Type',typ);self.send_header('Content-Length',str(len(b)));self.send_header('Cache-Control',cache)
        if cookie:self.send_header('Set-Cookie',cookie)
        self.end_headers();self.wfile.write(b)
    def reply(self,o,status=200,cookie=None):self.send_bytes(json.dumps(o,ensure_ascii=False,allow_nan=False).encode(),'application/json; charset=utf-8',status,cookie)
    def token(self):
        try:
            c=SimpleCookie(self.headers.get('Cookie',''));return c['archive_session'].value if 'archive_session' in c else ''
        except Exception:return ''
    def user(self,c):
        tok=self.token()
        if not tok or len(tok)>128:return None
        return c.execute('SELECT u.id,u.name,u.role,u.progress FROM users u JOIN sessions s ON s.user_id=u.id WHERE s.token=? AND s.expires>?',(digest(tok),int(time.time()))).fetchone()
    def require(self,u,admin=False):
        if not u:raise HTTPError(401,'Vui lòng đăng nhập.')
        if admin and u['role']!='admin':raise HTTPError(403,'Chỉ quản trị viên được thực hiện.')
        return u['id']
    def cookie(self,t='',age=0):return f'archive_session={t}; Path=/; HttpOnly; SameSite=Strict; Max-Age={age}'+('; Secure' if SECURE else '')
    def limit(self,a,n,period):
        if not rate(self.client_address[0],a,n,period):raise HTTPError(429,'Thao tác quá nhanh. Hãy thử lại sau.')
    def do_GET(self):self.dispatch(False)
    def do_POST(self):self.dispatch(True)
    def dispatch(self,post):
        try:
            path=urlsplit(self.path).path
            if not path.startswith('/api/'):
                if post:raise HTTPError(405,'Phương thức không được hỗ trợ.')
                files={'/':('index.html','text/html; charset=utf-8'),'/index.html':('index.html','text/html; charset=utf-8'),'/manifest.webmanifest':('manifest.webmanifest','application/manifest+json'),'/sw.js':('sw.js','application/javascript; charset=utf-8'),'/icon.svg':('icon.svg','image/svg+xml'),'/icon-192.png':('icon-192.png','image/png'),'/icon-512.png':('icon-512.png','image/png')}
                if path not in files:raise HTTPError(404,'Không tìm thấy.')
                fn,typ=files[path];self.send_bytes((ROOT/fn).read_bytes(),typ);return
            data={}
            if post:
                origin=self.headers.get('Origin');host=self.headers.get('Host','');expected=ORIGIN or ('https://' if SECURE else 'http://')+host
                if self.headers.get('X-Archive-Request')!='1' or (origin and origin!=expected) or self.headers.get('Sec-Fetch-Site')=='cross-site':raise HTTPError(403,'Yêu cầu không cùng nguồn. Mở website bằng đúng tên miền HTTPS; quản trị viên kiểm tra ARCHIVE_ORIGIN trong Render.')
                if self.headers.get('Content-Type','').split(';')[0].strip()!='application/json':raise HTTPError(415,'Yêu cầu JSON.')
                try:
                    length=int(self.headers.get('Content-Length','0'))
                    if not 0<length<=MAX_BODY:raise HTTPError(413,'Dữ liệu vượt giới hạn.')
                    data=json.loads(self.rfile.read(length),parse_constant=lambda s: (_ for _ in ()).throw(ValueError(s)))
                except (ValueError,UnicodeError):raise HTTPError(400,'JSON không hợp lệ.')
                if not isinstance(data,dict):raise HTTPError(400,'Yêu cầu đối tượng JSON.')
            with closing(db()) as c,c:
                u=self.user(c);now=int(time.time());k=data.get('chapter') if post else parse_qs(urlsplit(self.path).query).get('chapter',[''])[0]
                if not post:
                    if path=='/api/health':result={'ok':True,'version':VERSION,'database':'ready','originConfigured':bool(ORIGIN),'secureCookie':SECURE}
                    elif path=='/api/me':result={'user':account_public(c,u),'online':True}
                    elif path=='/api/publications':result={'chapters':{r['chapter']:{'title':r['title'],'text':r['text'],'status':'prose'} for r in c.execute('SELECT * FROM publications')}}
                    elif path=='/api/chapter':
                        if not valid_key(k):raise HTTPError(400,'Chương không hợp lệ.')
                        v=c.execute('SELECT count FROM views WHERE chapter=?',(k,)).fetchone();r=c.execute('SELECT AVG(score) a,COUNT(*) n FROM ratings WHERE chapter=?',(k,)).fetchone()
                        comments=[dict(x) for x in c.execute("SELECT comments.id,name,body,created,comments.user_id,users.role AS author_role,users.avatar AS avatar FROM comments JOIN users ON users.id=comments.user_id WHERE chapter=? AND status='approved' ORDER BY comments.id DESC LIMIT 100",(k,))]
                        for comment in comments:
                            comment['verified']=comment.pop('author_role')=='admin'
                            comment['mine']=bool(u and comment.pop('user_id')==u['id']) if u else False
                            comment.pop('user_id',None)
                        own=c.execute('SELECT score FROM ratings WHERE chapter=? AND user_id=?',(k,u['id'])).fetchone() if u else None
                        result={'views':v[0] if v else 0,'average':round(r['a'],1) if r['a'] is not None else None,'ratings':r['n'],'own':own[0] if own else None,'comments':comments}
                    elif path=='/api/ranking':
                        rows=c.execute('SELECT u.name,u.avatar,u.role,COUNT(r.chapter) AS completed FROM users u LEFT JOIN reading_credits r ON r.user_id=u.id WHERE u.rank_opt_in=1 GROUP BY u.id ORDER BY completed DESC,u.name COLLATE NOCASE LIMIT 100').fetchall()
                        result={'readers':[{'name':x['name'],'avatar':x['avatar'],'verified':x['role']=='admin','completed':x['completed'],'points':x['completed']*10} for x in rows],'me':account_public(c,u)}
                    elif path=='/api/reading/status':
                        self.require(u)
                        if not valid_key(k):raise HTTPError(400,'Chương không hợp lệ.')
                        result={'credited':bool(c.execute('SELECT 1 FROM reading_credits WHERE user_id=? AND chapter=?',(u['id'],k)).fetchone()),'user':account_public(c,u)}
                    elif path=='/api/progress':self.require(u);result={'progress':json.loads(u['progress'])}
                    elif path=='/api/admin/comments':self.require(u,True);result={'comments':[dict(x) for x in c.execute("SELECT comments.id,chapter,name,body,status,created,(users.role='admin') AS verified,(SELECT COUNT(*) FROM comment_reports WHERE comment_id=comments.id) AS reports FROM comments JOIN users ON users.id=comments.user_id WHERE status IN ('pending','approved') ORDER BY reports DESC, CASE status WHEN 'pending' THEN 0 ELSE 1 END, comments.id DESC LIMIT 200")]}
                    else:raise HTTPError(404,'Không tìm thấy API.')
                    self.reply(result);return
                if path in ('/api/register','/api/login'):
                    self.limit(path,8 if path.endswith('login') else 4,900);name=data.get('name');pw=data.get('password')
                    if not valid_name(name) or not valid_password(pw):raise HTTPError(400,'Tên 3–24 ký tự chữ/số/_; mật khẩu 12–128 ký tự.')
                    if path.endswith('register'):
                        if c.execute('SELECT 1 FROM users WHERE name=?',(name,)).fetchone():raise HTTPError(409,'Tên tài khoản không khả dụng.')
                        salt=secrets.token_hex(16);c.execute('INSERT INTO users(name,salt,hash) VALUES(?,?,?)',(name,salt,pw_hash(pw,salt)))
                    account=c.execute('SELECT * FROM users WHERE name=?',(name,)).fetchone()
                    check=pw_hash(pw,account['salt'] if account else '0'*32)
                    if not account or not hmac.compare_digest(check,account['hash']):raise HTTPError(401,'Tên hoặc mật khẩu không đúng.')
                    tok=secrets.token_urlsafe(32);c.execute('DELETE FROM sessions WHERE expires<? OR token=?',(now,digest(self.token())));c.execute('INSERT INTO sessions VALUES(?,?,?)',(digest(tok),account['id'],now+TTL));c.commit();self.reply({'user':account_public(c,account)},cookie=self.cookie(tok,TTL));return
                if path=='/api/logout':c.execute('DELETE FROM sessions WHERE token=?',(digest(self.token()),));c.commit();self.reply({'ok':True},cookie=self.cookie());return
                if path=='/api/view':
                    self.limit('view',180,60)
                    if not valid_key(k):raise HTTPError(400,'Chương không hợp lệ.')
                    c.execute('INSERT INTO views(chapter,count) VALUES(?,1) ON CONFLICT(chapter) DO UPDATE SET count=count+1',(k,));result={'ok':True}
                elif path=='/api/profile':
                    uid=self.require(u);self.limit('profile',30,60)
                    avatar=data.get('avatar');opt=data.get('rankOptIn')
                    if not isinstance(avatar,str) or avatar not in AVATARS or type(opt) is not bool:raise HTTPError(400,'Cấu hình hồ sơ không hợp lệ.')
                    c.execute('UPDATE users SET avatar=?,rank_opt_in=? WHERE id=?',(avatar,int(opt),uid));result={'user':account_public(c,u)}
                elif path=='/api/reading/complete':
                    uid=self.require(u);self.limit('reading-complete',30,60)
                    if not valid_key(k):raise HTTPError(400,'Chương không hợp lệ.')
                    pub=c.execute('SELECT text FROM publications WHERE chapter=?',(k,)).fetchone()
                    if not (k in READABLE or (pub and len(pub['text'].split())>=2000)):raise HTTPError(400,'Chỉ chương đã có văn xuôi hoàn chỉnh mới được tính điểm.')
                    added=c.execute('INSERT OR IGNORE INTO reading_credits(user_id,chapter) VALUES(?,?)',(uid,k)).rowcount
                    result={'added':10 if added else 0,'credited':True,'user':account_public(c,u)}
                elif path=='/api/rate':
                    uid=self.require(u);self.limit('rating',30,60);score=data.get('score')
                    if not valid_key(k) or type(score) is not int or score not in range(1,6):raise HTTPError(400,'Đánh giá không hợp lệ.')
                    c.execute('INSERT INTO ratings VALUES(?,?,?) ON CONFLICT(chapter,user_id) DO UPDATE SET score=excluded.score',(k,uid,score));result={'ok':True}
                elif path=='/api/comment':
                    uid=self.require(u);self.limit('comment',5,60);body=data.get('body')
                    if not rate(str(uid),'comment-user',5,60):raise HTTPError(429,'Bạn đang gửi quá nhanh.')
                    if not valid_key(k) or not isinstance(body,str) or not 1<=len(body.strip())<=1000:raise HTTPError(400,'Bình luận từ 1 đến 1.000 ký tự.')
                    if re.search(r'https?://|www\.|\b[^\s@]+@[^\s@]+\.[^\s@]+\b',body,re.I):raise HTTPError(400,'Không đăng liên kết hoặc email trong bình luận.')
                    if re.search(r'(?<!\w)(?:\+?\d[ .()\-]*){8,}(?!\w)|(?:telegram|discord|zalo|whatsapp)\s*[:@]',body,re.I):raise HTTPError(400,'Không đăng thông tin liên hệ hoặc số điện thoại.')
                    if c.execute('SELECT 1 FROM comments WHERE user_id=? AND chapter=? AND body=? AND created>?',(uid,k,body.strip(),now-120)).fetchone():raise HTTPError(409,'Bình luận trùng lặp.')
                    c.execute('INSERT INTO comments(chapter,user_id,body,status,created) VALUES(?,?,?,?,?)',(k,uid,body.strip(),'approved',now));result={'ok':True,'pending':False}
                elif path=='/api/comment/report':
                    uid=self.require(u);self.limit('report',12,60);cid=data.get('id')
                    if type(cid) is not int or not c.execute("SELECT 1 FROM comments WHERE id=? AND status='approved' AND user_id<>?",(cid,uid)).fetchone():raise HTTPError(404,'Không tìm thấy bình luận có thể báo cáo.')
                    c.execute('INSERT OR IGNORE INTO comment_reports VALUES(?,?,?)',(cid,uid,now));result={'ok':True}
                elif path=='/api/comment/delete':
                    uid=self.require(u);cid=data.get('id')
                    if type(cid) is not int:raise HTTPError(400,'Bình luận không hợp lệ.')
                    if not c.execute('DELETE FROM comments WHERE id=? AND user_id=?',(cid,uid)).rowcount:raise HTTPError(404,'Không tìm thấy bình luận của bạn.')
                    result={'ok':True}
                elif path=='/api/progress':
                    uid=self.require(u);self.limit('progress',30,60);clean=progress_clean(data.get('progress'));c.execute('UPDATE users SET progress=? WHERE id=?',(json.dumps(clean),uid));result={'ok':True}
                elif path=='/api/admin/moderate':
                    self.require(u,True);cid=data.get('id');action=data.get('action')
                    if type(cid) is not int or action not in ('approved','rejected'):raise HTTPError(400,'Yêu cầu duyệt không hợp lệ.')
                    c.execute('UPDATE comments SET status=? WHERE id=?',(action,cid));result={'ok':True}
                elif path=='/api/admin/publish':
                    self.require(u,True);title=data.get('title');body=data.get('text')
                    if not valid_key(k) or not isinstance(title,str) or not 1<=len(title.strip())<=200 or not isinstance(body,str) or not 2000<=len(body.split())<=5000:raise HTTPError(400,'Chương cần tên và 2.000–5.000 chữ.')
                    c.execute('INSERT INTO publications VALUES(?,?,?,?) ON CONFLICT(chapter) DO UPDATE SET title=excluded.title,text=excluded.text,updated=excluded.updated',(k,title.strip(),body.strip(),now));result={'ok':True}
                elif path=='/api/admin/unpublish':
                    self.require(u,True)
                    if not valid_key(k):raise HTTPError(400,'Chương không hợp lệ.')
                    c.execute('DELETE FROM publications WHERE chapter=?',(k,));result={'ok':True}
                elif path=='/api/account/delete':
                    uid=self.require(u);pw=data.get('password');self.limit('delete',3,600)
                    if u['role']=='admin':raise HTTPError(403,'Không xóa quản trị viên qua giao diện.')
                    row=c.execute('SELECT salt,hash FROM users WHERE id=?',(uid,)).fetchone()
                    if not valid_password(pw) or not hmac.compare_digest(pw_hash(pw,row['salt']),row['hash']):raise HTTPError(401,'Mật khẩu không đúng.')
                    c.execute('DELETE FROM users WHERE id=?',(uid,));c.commit();self.reply({'ok':True},cookie=self.cookie());return
                else:raise HTTPError(404,'Không tìm thấy API.')
                c.commit();self.reply(result)
        except HTTPError as e:self.reply({'error':e.msg},e.code)
        except (BrokenPipeError,ConnectionResetError):pass
        except Exception as e:
            print('Server error:',type(e).__name__,flush=True)
            try:self.reply({'error':'Máy chủ gặp lỗi. Thử lại sau.'},500)
            except OSError:pass
    def log_message(self,fmt,*args):pass # no request-body or credential logs

if __name__=='__main__':
    init();host=os.getenv('ARCHIVE_HOST','0.0.0.0' if RENDER_URL else '127.0.0.1');port=int(os.getenv('PORT','8000'))
    print(f'Chronicle Archive V{VERSION}: http://{host}:{port}',flush=True)
    print(f'Origin: {ORIGIN or "local Host"}; secure cookie: {SECURE}; SQLite: {DB}',flush=True)
    if RENDER_URL:print('Render: confirm that ARCHIVE_DATA is on a persistent disk. Free files can be lost on redeploy.',flush=True)
    ThreadingHTTPServer((host,port),Handler).serve_forever()
