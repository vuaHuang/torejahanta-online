# Torejāhantā no Nikki — Chronicle Archive V9.0

## Đọc ngay
Mở `index.html` bằng Chrome/Edge. HTML nhúng toàn bộ dữ liệu truyện và Wiki, dùng font hệ thống hỗ trợ tiếng Việt, 10 chủ đề Part, responsive desktop/mobile. Tủ sách và tùy chọn đọc lưu cục bộ nếu được trình duyệt cho phép. Dùng Cài đặt → Xuất/Nhập dữ liệu để sao lưu tiến độ. Xưởng viết, biên tập riêng, prompt AI, và khối Ấn bản đã được bỏ khỏi giao diện; bản thảo cá nhân cũ không ghi đè truyện nữa, nhưng vẫn được lưu trong JSON sao lưu. Chức năng quản trị đăng chương được giữ riêng.

## Chạy máy chủ thử nghiệm trên Windows
1. Giải nén ZIP. Cài Python 3.10+.
2. Mở `START_WINDOWS.bat` (hoặc chạy `python run_local.py` trong thư mục).
3. Nếu chưa có Admin, tạo bí danh và mật khẩu riêng (12–128 ký tự, không hiện ra khi nhập). Không có mật khẩu mặc định.
4. Truy cập http://127.0.0.1:8000/ . Vào Tài khoản để đăng nhập. Admin có dấu tích xanh, trang quản trị đăng chương và quản lý bình luận. Đồng bộ tiến độ thủ công từ trang Tài khoản. Ctrl+C để dừng máy chủ.

`server.py` dùng SQLite và thư viện chuẩn Python. CSDL tại `data/archive.sqlite3` hoặc thư mục `ARCHIVE_DATA`. Mật khẩu băm PBKDF2 SHA-256 với salt; phiên HttpOnly/SameSite=Strict, phân quyền phía server. Dấu tích Admin do quyền trong DB quyết định, không phải tên hoặc tùy chọn do client gửi. Bình luận đăng trực tiếp, giới hạn tần suất/kích thước, chặn một số thông tin liên hệ/đường dẫn phổ biến, tự xóa, báo cáo, Admin ẩn. Bình luận cũ còn chờ duyệt không tự công khai. Cần tiếp tục kiểm duyệt; không có bộ lọc tự động hoàn hảo. Không thu email/số điện thoại, không có tin nhắn riêng. Đánh giá một lần mỗi tài khoản/chương, có thể thay đổi; lượt mở chỉ là xấp xỉ theo phiên, không phải độc giả duy nhất. Đồng bộ tiến độ thủ công. Các chương Admin đăng lưu trong SQLite và vẫn có thể ghi đè bản nhúng theo chương, không ghi vào file HTML. Xóa tài khoản độc giả cũng xóa dữ liệu liên quan trên server.

## Triển khai và nâng cấp
Xem `UPDATE_V9.md` để cập nhật GitHub/Render. Giữ cấu hình và SQLite V8; V9 không đổi schema. Gói ZIP không mang DB, mật khẩu hoặc tài khoản thực. Máy chủ thử nghiệm cần reverse proxy HTTPS, lưu trữ bền vững, kiểm duyệt, sao lưu và rà soát bảo mật trước khi mở rộng cho cộng đồng. Không mở trực tiếp cổng máy chủ thử nghiệm ra Internet. Render Free/filesystem tạm có thể mất DB khi redeploy; backup bằng `backup_db.py` với cùng ARCHIVE_DATA trên máy có quyền truy cập DB. Bản HTML có thể host tĩnh để đọc nhưng tài khoản/bình luận cần server. PWA có manifest/icon/service worker, yêu cầu HTTPS/localhost, chưa kiểm thử cài đặt thật. Chưa kiểm thử tải lớn hoặc kiểm toán bảo mật.

## Nội dung V9
10 Part, 1.508 mục chương, Part 1 có 139 mục với 60 chương văn xuôi (170.548 chữ tính theo khoảng trắng) và 79 đề cương. 10 chương mới 51–60 có tổng 24.707 chữ, mỗi chương 2.000–5.000. Part 1 có 132 hồ sơ nhân vật, toàn series 306 hồ sơ theo Part. Wiki có 504 mục, 20 bài chuyên sâu >1.000 chữ, 484 hồ sơ ngắn chưa mở rộng đủ; mặc định hiện bài chuyên sâu, có thể đổi bộ lọc. Các chi tiết bổ sung được ghi rõ là phát triển biên tập, không thay đổi kết thúc concept.

## Mã nguồn
`story.json`, `chapter_001.txt`…`chapter_060.txt`, `part1_plan.txt`: truyện. `index.template.html`, `wiki_data.py`, `wiki_ui.js`, `wiki.css`, `wiki_long/`, `part_themes.css`, `online_ui.js`, `online.css`, `build.py`: dựng HTML. Chạy `python build.py` sau khi chỉnh dữ liệu. `server.py`, `run_local.py`, `START_WINDOWS.bat`: server/chạy thử. `manifest.webmanifest`, `sw.js`, `icon-*`: PWA. `test_v9.py`: API và nâng cấp DB, nhận đường dẫn thư mục V8 làm đối số nếu cần. `test_ui_v9.py`: kiểm thử UI với Chromium và Playwright. `update_v9.py` là script tích hợp dữ liệu mới khi dựng V9, không cần chạy khi cài đặt. Không còn `write_novel.py` trong gói V9. Xem `TEST_REPORT.txt` cho kết quả kiểm tra.
