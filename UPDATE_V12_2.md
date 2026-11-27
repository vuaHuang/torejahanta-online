# Chronicle Archive V12.2 — Winter Edition

## Nội dung
- Part 1 giữ nguyên 139 chương; Part 2 hoàn thành 46/189 chương, 147.974 chữ theo bộ đếm của website.
- Thêm 10 chương 37–46, tổng 31.148 chữ, mỗi chương 3.000–5.000 chữ.
- Bìa Ayakashi Koyomi (Part 10) được nhúng trong HTML; giữ nguyên chín bìa trước.
- Winter Edition thay màu Noel bằng xanh băng, trắng tuyết và tím cực quang, nền động, tùy chọn tắt hiệu ứng và chủ đề. Thông báo tự hiện theo phiên nếu sessionStorage hoạt động.
- Wiki 640 mục, 65 bài trên 1.000 chữ; còn 575 mục tham chiếu ngắn.

## Nâng cấp V12.1 trên GitHub / Render
1. Trước khi deploy, sao lưu SQLite và dữ liệu lưu cục bộ nếu cần. Giữ nguyên ARCHIVE_DATA. Nếu dùng Render Free với bộ nhớ tạm, việc redeploy có thể xóa dữ liệu tài khoản; không redeploy nếu cần giữ dữ liệu mà chưa có bản sao an toàn. Không tải DB hoặc mật khẩu lên GitHub.
2. Giải nén gói UPDATE_ONLY, tải toàn bộ file vào đúng vị trí trong repository V12.1; không tạo thư mục lồng V12.2. Giữ đúng thư mục wiki_long/. Không xóa file cũ cần thiết.
3. Commit: Upgrade Chronicle Archive V12.2 Winter Edition.
4. Render: giữ nguyên Web Service, repository, branch, root directory, biến môi trường, Start Command `python server.py`, Build Command `python --version`, Health Check Path `/api/health`. Nếu đã dùng cấu hình khác đang hoạt động, không tự thay đổi. Origin phải là `https://torejahanta-online.onrender.com` (không có dấu / cuối) nếu đó là tên miền đang dùng; giữ cookie HTTPS và cấu hình bảo mật cũ.
5. Manual Deploy → Deploy latest commit nếu chưa tự động. Sau khi báo Live, xem https://torejahanta-online.onrender.com/api/health; trường version dự kiến là 12.2. Mở website, Ctrl+F5, kiểm tra chương 37–46, bìa Part 10, tài khoản cũ và tùy chọn hiệu ứng.
6. Nếu gặp lỗi, xem Logs, kiểm tra commit đang chạy, Root Directory, ARCHIVE_DATA và bản sao lưu. Không reset admin, không xóa SQLite để xử lý lỗi Origin. Nếu bản chương đã được đăng qua Admin, bản đó có thể ưu tiên hơn nội dung đóng gói.

## Kiểm thử
Đã kiểm tra riêng UI bằng Chromium và API trên SQLite tạm, gồm độ dài chương, ảnh bìa, popup, tắt hiệu ứng, giảm chuyển động, màn hình 390px, giữ tài khoản, avatar, điểm, bình luận, quyền quản trị, chặn điểm trùng. Chưa deploy trực tiếp lên Render hoặc kiểm thử tích hợp online đầy đủ; chưa xác nhận tùy chọn qua reload và PWA trên thiết bị thật. Server là bản thử nghiệm, cần rà soát bảo mật và kiểm duyệt trước khi mở rộng cộng đồng.
