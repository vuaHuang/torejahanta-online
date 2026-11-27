# Torejāhantā no Nikki — Chronicle Archive V11.6

Bản Big Update kỷ niệm 37 năm: logo và bìa trang chủ dùng poster người sáng tác cung cấp; thanh thông báo có thể đóng; avatar thợ săn; điểm kiên trì và bảng điểm độc giả tự nguyện. Giữ 10 chủ đề Part, font tiếng Việt, Wiki, bình luận trực tiếp, dấu tích Admin và trang quản trị. Không phục hồi Xưởng viết hoặc Ấn bản.

## Đọc ngay
Mở `index.html` bằng trình duyệt. HTML chứa dữ liệu và ảnh nhúng, không cần API hoặc internet để đọc. Các chức năng online cần server. Tùy chọn đọc và bookmark lưu cục bộ nếu trình duyệt cho phép.

## Chạy server thử nghiệm
Cài Python 3.10+. Mở `START_WINDOWS.bat` hoặc `python run_local.py`. Nếu chưa có Admin, tạo bí danh và mật khẩu riêng. Mở http://127.0.0.1:8000/. Dữ liệu tại `data/archive.sqlite3` hoặc thư mục `ARCHIVE_DATA`. Đăng nhập tại Tài khoản. Mật khẩu băm PBKDF2, cookie HttpOnly/SameSite=Strict, kiểm tra Origin và phân quyền phía server. Trước khi phục vụ cộng đồng cần HTTPS, lưu trữ bền vững, sao lưu, kiểm duyệt và rà soát bảo mật; server hiện là bản thử nghiệm Python HTTP Server.

## Nâng cấp GitHub/Render
Đọc `UPDATE_V11_6.md`. Giữ nguyên DB, cấu hình, Web Service và tên miền hiện tại. V11.6 giữ nguyên schema V11.5, không chủ động xóa dữ liệu. Gói ZIP không chứa tài khoản hay DB thật. Render Free dùng file tạm nên có nguy cơ mất SQLite khi redeploy. Sao lưu trước.

## Nội dung
10 Part, 1.508 mục chương. Part 1 có 135/139 chương đạt 2.000–5.000 chữ; 4 đề cương (136–139). Tổng 393.505 chữ văn xuôi theo khoảng trắng; chương 126–135 gồm 32.989 chữ, mỗi chương 3.000–5.000 chữ. Bìa riêng Part 1 dùng ảnh Setsuna, bìa Part 2 dùng ảnh Raido bìa Part 3 dùng ảnh Taiga và bìa Part 4 dùng ảnh Seijin do người dùng cung cấp, nhúng HTML. Wiki: 582 mục, 52 bài chuyên sâu trên 1.000 chữ và 530 mục tham chiếu ngắn. Nội dung bổ sung biên tập; Part 2–4 có bìa riêng, chưa được viết đầy đủ. Thanh điều hướng điện thoại được sắp thành 6 cột để không xuống hàng.

## Điểm và quyền riêng tư
Người đăng nhập nhấn xác nhận hoàn thành chương văn xuôi tại cuối chương để nhận 10 điểm; một bản ghi duy nhất cho mỗi user/chapter. Không tính đề cương, chỉ mở trang, đọc lại hoặc đánh dấu tiến độ cũ. Điểm do server tính, không nhận điểm tự khai từ client. Không kiểm tra đọc thật sự. Avatar là 10 biểu tượng có sẵn, không upload ảnh cá nhân. BXH tối đa 100 hồ sơ tự nguyện, chỉ hiển thị bí danh/avatar/tổng điểm/số chương; không hiện trạng thái đọc theo thời gian thực. Tắt quyền công khai không mất điểm. Không có streak, hạn chót, phần thưởng theo thời gian. Xóa tài khoản độc giả xóa các bản ghi điểm liên quan.

## Mã nguồn
`story.json`, `chapter_001.txt`…`chapter_135.txt`, `part1_plan.txt`: truyện. `index.template.html`, `build.py`, `wiki_data.py`, `wiki_long/`, `wiki_ui.js`, `wiki.css`, `part_themes.css`, `online_ui.js`, `online.css`: dựng HTML. `anniversary-cover.jpg`, `anniversary-logo.jpg`, `part1-cover.jpg`, `part2-cover.jpg`, `part3-cover.jpg`, `part4-cover.jpg`, `wiki-cover.jpg` là ảnh do người dùng cung cấp được đổi kích thước và nhúng khi build; `icon-*.png` là icon PWA. Chạy `python build.py` khi chỉnh nội dung. `server.py`, `run_local.py`, `START_WINDOWS.bat`: chạy thử. `backup_db.py`: sao lưu. `test_v116.py /path/to/v11_5` kiểm tra migration với thư mục mã nguồn V11.5. `test_ui_v116.py` kiểm tra Chromium với Playwright, cần Chromium ở /usr/bin/chromium hoặc sửa đường dẫn. Xem TEST_REPORT.txt. Các file build không cần chạy khi deploy bản đã dựng sẵn.
