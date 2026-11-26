"""Create a consistent SQLite backup using its backup API; keep it private."""
import os, sqlite3, argparse
from pathlib import Path
from contextlib import closing
p=argparse.ArgumentParser();p.add_argument('destination');a=p.parse_args()
root=Path(__file__).resolve().parent
src=(Path(os.getenv('ARCHIVE_DATA',str(root/'data')))/'archive.sqlite3').resolve()
out=Path(a.destination).expanduser().resolve()
if not src.is_file():raise SystemExit(f'Không tìm thấy CSDL: {src}. Không tạo bản sao rỗng.')
if out.exists() or out==src.resolve():raise SystemExit('Chọn đường dẫn bản sao mới, không ghi đè.')
out.parent.mkdir(parents=True,exist_ok=True)
with closing(sqlite3.connect(src.as_uri()+'?mode=ro',uri=True,timeout=20)) as c, closing(sqlite3.connect(out)) as d:
    c.backup(d)
    assert d.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
try:out.chmod(0o600)
except OSError:pass
print('Đã sao lưu:',out,'— giữ riêng, không đưa lên GitHub.')
