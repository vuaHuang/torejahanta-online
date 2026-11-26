"""Launch a local preview; prompt for an administrator password without echoing it."""
import os, getpass, webbrowser, threading
from server import init, db, valid_name, valid_password, Handler, ThreadingHTTPServer
from contextlib import closing
init()
with closing(db()) as c:
    exists=c.execute("SELECT 1 FROM users WHERE role='admin'").fetchone()
if not exists:
    name=input('Tên bí danh quản trị [author]: ').strip() or 'author'
    if not valid_name(name):raise SystemExit('Tên phải có 3–24 ký tự chữ, số hoặc _.')
    password=getpass.getpass('Tạo mật khẩu riêng (12–128 ký tự): ')
    if not valid_password(password):raise SystemExit('Mật khẩu không đạt yêu cầu.')
    if password!=getpass.getpass('Nhập lại mật khẩu: '):raise SystemExit('Mật khẩu không khớp.')
    os.environ['ARCHIVE_ADMIN_NAME']=name;os.environ['ARCHIVE_ADMIN_PASSWORD']=password;init();os.environ.pop('ARCHIVE_ADMIN_PASSWORD',None)
port=int(os.getenv('PORT','8000'));url=f'http://127.0.0.1:{port}/'
server=ThreadingHTTPServer(('127.0.0.1',port),Handler)
print(f'Mở trình duyệt: {url}\nCtrl+C để dừng. Chỉ dùng cục bộ.')
threading.Timer(.5,lambda:webbrowser.open(url)).start()
try:server.serve_forever()
except KeyboardInterrupt:pass
finally:server.server_close()
