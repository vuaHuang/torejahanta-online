# Cập nhật Chronicle Archive V8 → V9 (GitHub / Render)

## 1. Sao lưu trước khi thay đổi
- Ghi lại commit V8 đang hoạt động trên Render để có điểm rollback. Vào Cài đặt → Xuất dữ liệu trên V8 và lưu JSON riêng tư. Bản thảo cá nhân cũ không còn ghi đè truyện ở V9, nhưng vẫn có thể giữ trong bản sao JSON.
- Nếu đã có tài khoản độc giả, bình luận hoặc chương đăng qua Admin, sao lưu **SQLite** riêng. Bản JSON trình duyệt không thay thế DB. Nếu có quyền truy cập máy chủ/Shell, chạy `python backup_db.py /duong-dan-rieng/archive-backup.sqlite3` với `ARCHIVE_DATA` giống server đang chạy. Giữ bản sao ở nơi riêng tư, bền vững; không upload DB, backup, cookie hay mật khẩu lên GitHub.
- Dữ liệu SQLite đặt trên filesystem tạm có thể mất khi restart/redeploy. Nếu chưa sao lưu được và cần giữ dữ liệu cũ, chưa redeploy. Nếu cần thuê lưu trữ bền vững hoặc dịch vụ trả phí, nhờ phụ huynh/người giám hộ hỗ trợ. V9 không phục hồi dữ liệu máy chủ đã mất.

## 2. Upload đúng thư mục GitHub
1. Giải nén `Torejahanta_V9_UPDATE_ONLY.zip`.
2. Mở repository GitHub đang liên kết với Render, cùng thư mục chứa `server.py` và `index.html` V8. Chọn Add file → Upload files, kéo **nội dung** gói cập nhật vào đúng nơi đó. Giữ đường dẫn `wiki_long/`; không tạo một thư mục V9 lồng bên trong. `index.html`, `story.json`, `wiki.json`, `server.py`, `sw.js` phải đồng bộ V9.
3. Tính năng Xưởng viết đã được loại khỏi HTML, định tuyến, trình đọc, Wiki và trình xử lý JavaScript; nếu repository cũ còn `write_novel.py`, có thể xóa file đó (V9 không cần và không phục vụ file này qua web). Không xóa API hay bảng `publications`: đây là nơi lưu chương Admin đã đăng.
4. Commit: `Upgrade Chronicle Archive V9.0`. Nên hoàn tất việc sao lưu trước commit vì Render có thể tự deploy.

## 3. Giữ cấu hình Render
- Dùng Web Service hiện có. Không tạo service hoặc DB mới. Giữ branch, Root Directory và Build Command đang chạy. Cấu hình trước đây: `python --version` cho Build Command, `python server.py` cho Start Command, `/api/health` cho Health Check Path. Render cung cấp PORT; không tự đặt cứng.
- Giữ nguyên `ARCHIVE_DATA`, `ARCHIVE_ADMIN_NAME`, `ARCHIVE_ADMIN_PASSWORD` và các biến đang chạy đúng. Không bật `ARCHIVE_RESET_ADMIN` nếu không định đặt lại mật khẩu. Dấu tích tự dựa trên role admin hiện có, không cần cấu hình riêng, không cần tạo lại tài khoản.
- Nếu dùng tên miền đã cung cấp trong cuộc trò chuyện: `ARCHIVE_ORIGIN=https://torejahanta-online.onrender.com` (không có slash cuối hoặc #account); `ARCHIVE_HOST=0.0.0.0`; `ARCHIVE_SECURE_COOKIE=1` khi phục vụ qua HTTPS. V9 vẫn hỗ trợ RENDER_EXTERNAL_URL nếu không đặt ARCHIVE_ORIGIN.
- Nếu Auto Deploy không bật: Manual Deploy → Deploy latest commit. Kiểm tra Logs đến khi Live.

## 4. Xác nhận sau deploy
Mở `https://torejahanta-online.onrender.com/api/health`. Dự kiến: `ok: true`, `version: "9.0"`, `database: "ready"`, `originConfigured: true`, `secureCookie: true`. Health chỉ chứng minh DB mở được, không xác nhận DB cũ còn nguyên.

Mở lại website, Ctrl+F5 trên desktop; với PWA/điện thoại hãy tải lại khi có mạng. Không xóa toàn bộ dữ liệu trang trước khi sao lưu. Kiểm tra Part 1 chương 51–60, Wiki (mặc định 20 bài >1.000 chữ; bộ lọc hồ sơ ngắn vẫn có), và không còn Xưởng viết/khối Ấn bản. Đăng nhập Admin đã có: dấu tích xanh cạnh bí danh trong trang tài khoản, menu desktop và bình luận công khai. Thử đăng bình luận bằng tài khoản độc giả: xuất hiện ngay, không có dấu tích, có chức năng báo cáo/tự xóa như V8. Tiếp tục kiểm duyệt sau đăng. Tài khoản không thể tự xin dấu tích bằng cách gửi role/verified trong yêu cầu.

## 5. Lỗi thường gặp và rollback
- Yêu cầu không cùng nguồn: kiểm tra ARCHIVE_ORIGIN chính xác; không tắt kiểm tra bảo mật.
- Vẫn thấy V8: kiểm tra commit/branch/Root Directory, xác nhận API health, tải lại trang. Không xóa dữ liệu trình duyệt nếu chưa sao lưu.
- Admin không có dấu tích: kiểm tra đã đăng nhập đúng tài khoản role admin; API health phải báo V9. Không gửi mật khẩu/cookie cho người khác để kiểm tra.
- Không thấy văn xuôi mới: kiểm tra `index.html` V9; các chương Admin từng đăng trên server vẫn ưu tiên hơn bản nhúng. V9 không còn áp dụng bản biên tập riêng của độc giả.
- Không đăng nhập tài khoản cũ: kiểm tra đường dẫn DB, storage và bản sao, không tạo DB mới tùy tiện. Gói mã nguồn không chứa tài khoản của máy chủ đang chạy.
- Nếu deploy lỗi, xem Logs và rollback về commit V8 đã ghi lại. Rollback mã nguồn không tự khôi phục DB đã mất. V9 không cần thêm bảng hoặc đổi schema V8.

## Phạm vi kiểm thử và nội dung
API và migration V8→V9 đã kiểm tra cục bộ trên DB thử nghiệm; Chromium kiểm tra UI riêng với dữ liệu tài khoản mô phỏng. Chưa deploy lên tài khoản Render thực, chưa kiểm tra tích hợp trình duyệt/hosting, PWA thật hoặc tải lớn. Backend thử nghiệm chưa được kiểm toán bảo mật; cần quản trị, kiểm duyệt, sao lưu và rà soát trước khi phục vụ cộng đồng lớn. V9 có 60 chương văn xuôi Part 1; 10 chương mới đều 2.000–5.000 đơn vị đếm khoảng trắng. Wiki có 504 mục, 20 bài >1.000 chữ, 484 hồ sơ ngắn chưa đạt. Không sử dụng nội dung lặp để tăng độ dài.
