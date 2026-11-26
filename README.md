# Torejāhantā no Nikki — Chronicle Archive V10.0

Bản Big Update kỷ niệm 37 năm: logo và bìa trang chủ dùng poster người sáng tác cung cấp; thanh thông báo có thể đóng; avatar thợ săn; điểm kiên trì và bảng điểm độc giả tự nguyện. Giữ 10 chủ đề Part, font tiếng Việt, Wiki, bình luận trực tiếp, dấu tích Admin và trang quản trị. Không phục hồi Xưởng viết hoặc Ấn bản.

## Đọc ngay
Mở `index.html` bằng trình duyệt. HTML chứa dữ liệu và ảnh nhúng, không cần API hoặc internet để đọc. Các chức năng online cần server. Tùy chọn đọc và bookmark lưu cục bộ nếu trình duyệt cho phép.

## Chạy server thử nghiệm
Cài Python 3.10+. Mở `START_WINDOWS.bat` hoặc `python run_local.py`. Nếu chưa có Admin, tạo bí danh và mật khẩu riêng. Mở http://127.0.0.1:8000/. Dữ liệu tại `data/archive.sqlite3` hoặc thư mục `ARCHIVE_DATA`. Đăng nhập tại Tài khoản. Mật khẩu băm PBKDF2, cookie HttpOnly/SameSite=Strict, kiểm tra Origin và phân quyền phía server. Trước khi phục vụ cộng đồng cần HTTPS, lưu trữ bền vững, sao lưu, kiểm duyệt và rà soát bảo mật; server hiện là bản thử nghiệm Python HTTP Server.

## Nâng cấp GitHub/Render
Đọc `UPDATE_V10.md`. Giữ nguyên DB, cấu hình, Web Service và tên miền hiện tại. V10 thêm hai cột và một bảng mới không xóa dữ liệu V9. Gói ZIP không chứa tài khoản hay DB thật. Render Free dùng file tạm nên có nguy cơ mất SQLite khi redeploy. Sao lưu trước.

## Nội dung
10 Part, 1.508 mục chương. Part 1 có 70/139 chương văn xuôi, tổng 193.546 chữ (đếm theo khoảng trắng của UI). Chương 61–70: 22.998 chữ, mỗi chương 2.000–5.000. 69 chương Part 1 còn lại có đề cương. 154 hồ sơ Part 1; toàn series 328 hồ sơ theo Part. Wiki gồm 531 mục, 30 bài dài >1.000 chữ (10 mới); 501 hồ sơ ngắn chưa đạt yêu cầu. Mặc định hiện bài chuyên sâu, có thể lọc hồ sơ ngắn. Các nội dung mới là bổ sung biên tập, không đổi kết thúc concept.

## Điểm và quyền riêng tư
Người đăng nhập nhấn xác nhận hoàn thành chương văn xuôi tại cuối chương để nhận 10 điểm; một bản ghi duy nhất cho mỗi user/chapter. Không tính đề cương, chỉ mở trang, đọc lại hoặc đánh dấu tiến độ cũ. Điểm do server tính, không nhận điểm tự khai từ client. Không kiểm tra đọc thật sự. Avatar là 10 biểu tượng có sẵn, không upload ảnh cá nhân. BXH tối đa 100 hồ sơ tự nguyện, chỉ hiển thị bí danh/avatar/tổng điểm/số chương; không hiện trạng thái đọc theo thời gian thực. Tắt quyền công khai không mất điểm. Không có streak, hạn chót, phần thưởng theo thời gian. Xóa tài khoản độc giả xóa các bản ghi điểm liên quan.

## Mã nguồn
`story.json`, `chapter_001.txt`…`chapter_070.txt`, `part1_plan.txt`: truyện. `index.template.html`, `build.py`, `wiki_data.py`, `wiki_long/`, `wiki_ui.js`, `wiki.css`, `part_themes.css`, `online_ui.js`, `online.css`: dựng HTML. `anniversary-cover.jpg`, `anniversary-logo.jpg` là ảnh do người dùng cung cấp được đổi kích thước và nhúng khi build; `icon-*.png` là icon PWA. Chạy `python build.py` khi chỉnh nội dung. `server.py`, `run_local.py`, `START_WINDOWS.bat`: chạy thử. `backup_db.py`: sao lưu. `test_v10.py /path/to/v9` kiểm tra migration với thư mục mã nguồn V9. `test_ui_v10.py` kiểm tra Chromium với Playwright, cần Chromium ở /usr/bin/chromium hoặc sửa đường dẫn. Xem TEST_REPORT.txt. Các file build không cần chạy khi deploy bản đã dựng sẵn.
