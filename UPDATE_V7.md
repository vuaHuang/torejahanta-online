# Nâng cấp V6 → V7 trên Render, giữ nguyên website

**Đọc trước khi redeploy:** SQLite của phiên bản cũ nằm tại `$ARCHIVE_DATA/archive.sqlite3`, hoặc `data/archive.sqlite3` cạnh `server.py` nếu biến chưa đặt. Chỉ dữ liệu trên Persistent Disk mới được giữ khi Render redeploy/restart. Nếu đang dùng gói Free, dữ liệu SQLite có thể mất khi service ngủ hoặc khởi động lại; gói Free không có Persistent Disk và không có Shell. Đừng redeploy nếu cần giữ dữ liệu mà chưa có bản sao an toàn. Không tải cơ sở dữ liệu, bản sao DB, mật khẩu hoặc token lên GitHub. Nhờ phụ huynh/người giám hộ hỗ trợ nếu cần mua hosting.

1. Mở website V6, Cài đặt → Xuất dữ liệu (lưu thiết lập/tiến độ/bản thảo của trình duyệt). Admin cần sao lưu riêng các chương đã đăng trên server. Có thể đọc từng chương bằng Admin → Nạp bản hiện tại và lưu văn bản ở máy; không nhấn Gỡ nếu chưa sao lưu.
2. Nếu đã có Persistent Disk, kiểm tra Settings → Disks và Environment: `ARCHIVE_DATA` phải đúng đường dẫn đang dùng trên ổ đĩa. Nếu có Shell, sao lưu riêng SQLite nhất quán trước deploy (xem README). Nếu chưa có khả năng sao lưu DB hiện tại, không thể bảo đảm giữ tài khoản; không đổi `ARCHIVE_DATA` hoặc tạo service mới để nâng phiên bản.
3. Mở repository GitHub hiện đang liên kết với Web Service `torejahanta-online`. Ghi lại commit V6 đang chạy để có thể rollback. Giải nén gói UPDATE_ONLY, đưa **các file bên trong** vào cùng thư mục đã chứa `server.py`, `index.html`, `story.json` của V6. Không tải nguyên thư mục V7 lồng vào nếu Root Directory vẫn trỏ thư mục cũ. Giữ `.gitignore`. Commit với mô tả `Upgrade Chronicle Archive V7.0`. Không xóa dữ liệu cũ. Nếu Auto Deploy đang bật, commit có thể tự triển khai — hoàn tất bước sao lưu trước khi commit.
4. Render → Settings: giữ repository, branch và Root Directory cũ. Build Command `python --version` (đã có HTML dựng sẵn; có thể dùng `python build.py` nếu upload đủ mã nguồn). Start Command `python server.py`. Health Check Path `/api/health` (đặt sau khi phiên bản V7 chạy thành công để V6 chưa có endpoint không bị lỗi). `PORT` do Render cấp, không đặt cứng.
5. Render → Environment: giữ nguyên `ARCHIVE_ADMIN_NAME`, `ARCHIVE_ADMIN_PASSWORD` và `ARCHIVE_DATA` của V6; không bật `ARCHIVE_RESET_ADMIN` trừ khi muốn đổi mật khẩu. Đặt `ARCHIVE_ORIGIN=https://torejahanta-online.onrender.com` (đúng domain thật, không có `/`, `/#account` hoặc khoảng trắng). Hoặc bỏ biến này nếu dùng domain onrender.com mặc định, V7 sẽ đọc `RENDER_EXTERNAL_URL`. Đặt `ARCHIVE_SECURE_COOKIE=1` và `ARCHIVE_HOST=0.0.0.0`. Không đưa bí mật vào GitHub. Nếu cấu hình thay đổi, Save, rebuild, and deploy. Nếu đã commit và không tự deploy, Manual Deploy → Deploy latest commit.
6. Khi status Live, kiểm tra `https://torejahanta-online.onrender.com/api/health` phải trả `{"ok":true,"version":"7.0","database":"ready",...}`. Nếu sai phiên bản, kiểm tra commit đang chạy, branch/Root Directory và logs. Endpoint xác nhận DB mở được chứ không xác nhận DB chứa dữ liệu V6.
7. Mở lại `https://torejahanta-online.onrender.com/`, Ctrl+F5 trên Windows. Trên điện thoại đóng/mở tab (hoặc PWA) sau khi online; service worker V7 đổi tên cache, tự dọn cache shell V6. Đừng xóa toàn bộ dữ liệu site nếu chưa xuất bản sao; việc đó có thể xóa tủ sách/bản thảo cục bộ và đăng xuất.
8. Thư viện → Part 1 → chương 31–40. Tài khoản → đăng nhập bằng tài khoản cũ. Nếu không có tài khoản cũ trong DB thì phải khôi phục từ backup đúng; không tạo lại trước khi kiểm tra. Kiểm tra lượt mở, bình luận và bản đã xuất bản. Bản chương Admin đã đăng từ V6 trong SQLite và bản thảo cục bộ có ưu tiên hơn chương nhúng V7; nếu muốn đổi, sao lưu rồi cập nhật từ Admin hoặc khôi phục bản mặc định ở trình đọc. Không tự xóa publications.

## Nếu lỗi
- `Yêu cầu không cùng nguồn`: truy cập domain đúng, kiểm tra ARCHIVE_ORIGIN và redeploy; V7 tự đọc URL Render nếu biến trống. Không tắt kiểm tra Origin hay mở CORS *.
- `/api/health` trả 404: có thể vẫn chạy V6 hoặc hosting tĩnh; xem Logs và commit đã deploy.
- Không tìm thấy server.py / ModuleNotFoundError: kiểm tra Root Directory, file cùng cấp và Build/Start Command.
- Không thấy chương 31–40: kiểm tra version, refresh, xác minh index.html được thay và bản cá nhân / publication không đè nội dung.
- Mất tài khoản: kiểm tra ARCHIVE_DATA có đúng ổ lưu trữ bền vững. Nếu DB cũ mất và không có backup, bản ZIP không thể khôi phục tài khoản đã đăng ký.
- Khi lỗi nghiêm trọng, dùng chức năng rollback về commit V6 trong Render (nếu có). Rollback code không khôi phục DB đã mất. V7 không xóa bảng hay tự đổi mật khẩu.

## Kiểm tra an toàn
Chỉ mở đăng ký/bình luận với người kiểm duyệt; dùng bí danh không chứa thông tin cá nhân; kiểm duyệt bình luận. Backend Python standard library còn là prototype, không bảo đảm chịu tải lớn, chưa kiểm toán bảo mật. Không công bố secret hoặc bản sao DB.

Tài liệu Render: https://render.com/docs/free ; https://render.com/docs/disks ; https://render.com/docs/environment-variables ; https://render.com/docs/deploys
