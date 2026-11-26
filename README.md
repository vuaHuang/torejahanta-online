# Torejāhantā no Nikki — Chronicle Archive V7.0

## Đọc ngay (không cần máy chủ)
Mở `index.html` bằng Chrome/Edge. HTML nhúng truyện và Wiki, font hệ thống Unicode hỗ trợ tiếng Việt, giao diện desktop/mobile và thanh điều hướng nhanh ở dưới màn hình nhỏ. Tủ sách, bản thảo, thiết lập lưu trong trình duyệt nếu được phép. Dùng Cài đặt → Xuất/Nhập dữ liệu để chuyển từ V5 sang V6. Bản biên tập riêng có thể đè lên bản chính thức trên thiết bị; hãy sao lưu rồi khôi phục chương nếu muốn đọc bản xuất bản.

## Chạy thử Online Edition trên Windows
1. Giải nén toàn bộ ZIP, cài Python 3.10+ nếu chưa có.
2. Mở `START_WINDOWS.bat` (hoặc chạy `python run_local.py` trong thư mục).
3. Lần đầu tạo bí danh và mật khẩu quản trị (12–128 ký tự; nhập mật khẩu không hiện ra màn hình). Không có mật khẩu mặc định.
4. Truy cập http://127.0.0.1:8000/ . Mở Tài khoản để đăng nhập. Chọn Trang quản trị để đăng chương, duyệt/ẩn bình luận. Đọc ở thiết bị khác sau khi triển khai server, dùng Tài khoản → Lưu lên/Tải từ tài khoản để đồng bộ thủ công. Ctrl+C để dừng server.

`server.py` sử dụng SQLite, Python standard library; không cần pip/API key. CSDL tại `data/archive.sqlite3`, hoặc đặt `ARCHIVE_DATA` tới thư mục lưu trữ riêng. Tài khoản dùng bí danh, không yêu cầu email/điện thoại. Mật khẩu băm PBKDF2 SHA-256 với salt; session cookie HttpOnly/SameSite=Strict, phân quyền trên server; bình luận chờ duyệt mặc định, chặn email và liên kết phổ biến, giới hạn kích thước và tần suất ghi. Admin cần kiểm tra nội dung và không công khai thông tin cá nhân. Đánh giá một lần mỗi tài khoản/chương (có thể thay đổi). Lượt mở chương tính xấp xỉ theo phiên trình duyệt, không phải độc giả duy nhất và không chống gian lận hoàn chỉnh. Đồng bộ lưu/tải có xác nhận, không tự động đồng bộ thời gian thực; không đưa bản thảo riêng lên server. Chương admin đăng lưu riêng trong SQLite, không tự sửa story.json hay bản HTML offline. Không có nhắn tin riêng. Xóa tài khoản độc giả cũng xóa bình luận, đánh giá và tiến độ server của tài khoản đó.

## Chia sẻ cho người khác
- Chỉ đọc: đưa `index.html` lên dịch vụ hosting tĩnh (ví dụ Netlify Drop), độc giả nhận link đọc. Tài khoản/bình luận/quản trị trực tuyến không hoạt động trên hosting tĩnh nếu không có backend.
- Online đầy đủ: mã nguồn là bản máy chủ thử nghiệm, chưa triển khai công khai. Trước khi đưa lên Internet, cần host chạy Python với dung lượng SQLite bền vững, HTTPS/reverse proxy, rà soát bảo mật, sao lưu và người kiểm duyệt. Không mở trực tiếp cổng máy chủ thử nghiệm ra Internet. Thiết lập `ARCHIVE_ORIGIN=https://ten-mien-thuc-te`, `ARCHIVE_SECURE_COOKIE=1`, `ARCHIVE_HOST` theo cấu hình proxy, `PORT`, `ARCHIVE_DATA` ngoài web root. Khởi tạo quản trị qua secret môi trường `ARCHIVE_ADMIN_NAME` và `ARCHIVE_ADMIN_PASSWORD`, không lưu vào mã nguồn; khi cần đặt lại mật khẩu đặt `ARCHIVE_RESET_ADMIN=1` chỉ trong lần khởi động đó, sau đó bỏ biến. Giới hạn IP ở ứng dụng không thay thế bảo vệ tại proxy. Dùng backup SQLite nhất quán (SQLite backup API hoặc dừng server trước khi sao lưu). Chưa có quy trình khôi phục mật khẩu độc giả bằng email, chưa kiểm thử tải lớn và chưa kiểm toán bảo mật. PWA gồm manifest, icon và service worker; cần HTTPS/localhost, chưa kiểm thử cài đặt thật hoặc đọc offline sau khi cài. Service worker chỉ cache bản HTML nền, không cache API riêng tư; chương mới đăng server cần mạng.

## Nội dung V7.0
10 Part, 1.508 mục chương; 139 mục Part 1. Part 1 có 40 chương văn xuôi đạt 2.000–5.000 chữ theo bộ đếm khoảng trắng (122.602 chữ), còn 99 đề cương. Chương 31–40 bổ sung 23.362 chữ, mở arc Bóng đen của TTO; giữ nguyên 30 chương trước. Part 1 có 96 hồ sơ nhân vật, toàn series 270 hồ sơ theo Part, 454 bài Wiki. Thêm Aster, Aurelia Gallery, ánh vọng ma lực và 20 nhân vật bổ sung. Mốc kết thúc concept không đổi.

## Nâng cấp từ V6 trên Render
Xem `UPDATE_V7.md` để cập nhật repository cũ mà không đổi service/domain. V7 dùng `RENDER_EXTERNAL_URL` khi `ARCHIVE_ORIGIN` không được đặt; biến explicit vẫn được ưu tiên cho domain tùy chỉnh. Cookie Secure mặc định bật trên Render. `/api/health` kiểm tra version và khả năng mở CSDL; không xác nhận có dữ liệu V6. Giữ nguyên schema, khóa localStorage, các endpoint cũ và đường dẫn DB. PWA đổi cache shell sang V7. **Render Free mất dữ liệu SQLite qua restart/spin-down/redeploy; chỉ ổ đĩa bền vững và backup mới giúp bảo toàn dữ liệu.**

### Sao lưu SQLite
Trên máy có quyền truy cập DB (Windows hoặc Render Shell nếu có), chạy `python backup_db.py /duong-dan-rieng/archive-backup.sqlite3` với cùng `ARCHIVE_DATA` như server. Chọn đường dẫn riêng tư, không ghi đè. Script dùng SQLite Backup API và kiểm tra integrity. Nếu V6 chưa có script, có thể dùng SQLite backup API trên máy chủ có quyền Shell trước redeploy; không triển khai trước chỉ để thêm script nếu DB đang nằm trên filesystem tạm. Không tải backup lên GitHub hoặc chia sẻ. Render Free không có shell và không có persistent disk; bản V7 không thể phục hồi dữ liệu đã mất.


## Mã nguồn
`story.json`, `chapter_001.txt` … `chapter_040.txt`, `part1_plan.txt`: dữ liệu và văn xuôi. `index.template.html`, `wiki_data.py`, `wiki_ui.js`, `wiki.css`, `online_ui.js`, `online.css`, `build.py`: dựng HTML. Chạy `python build.py` sau khi chỉnh dữ liệu. `server.py`, `run_local.py`, `START_WINDOWS.bat`: máy chủ và chạy thử. `manifest.webmanifest`, `sw.js`, `icon-*.png`: PWA. `write_novel.py`: tùy chọn sinh bản thảo với Ollama đã cài, cần duyệt lại. `test_v7.py`: kiểm thử API cục bộ và UI bằng Chromium/Playwright (cần cài nếu chạy lại). Dùng update_v7.py để tái tích hợp chương 31–40; không chạy các script update phiên bản cũ lên dữ liệu V7.

## Kiểm thử
Xem TEST_REPORT.txt kèm theo bản bàn giao. V7 là mã nguồn thử nghiệm; chưa triển khai vào service Render thực tế của bạn, chưa kiểm toán bảo mật hoặc cài PWA trên điện thoại thật.
