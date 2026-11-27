# Cập nhật Chronicle Archive V11.5 → V11.6

Phiên bản này được đánh số 11.6 để phân biệt với bản 11.5 đã phát hành (chương 116–125).

## Nội dung
- 10 chương mới Part 1: chương 126–135, 32.989 đơn vị đếm theo khoảng trắng. Mỗi chương 3.000–5.000; 135/139 chương hoàn chỉnh, tổng 393.505 chữ; còn 4 đề cương (136–139). Giữ nguyên văn xuôi chương 1–125.
- Bìa Seijin cho Part 4 — Nanatsu no Tengoku. Ảnh nhúng vào HTML, hiển thị trang chủ, thư viện, trang chi tiết và offline. Giữ nguyên bìa Part 1–3, Wiki và poster kỷ niệm.
- Thêm 7 hồ sơ nhân vật (196 ở Part 1, 370 hồ sơ theo Part toàn series); ba mục Wiki về cuộc đối đầu cuối cùng, phiên điều trần TTO và nhật ký Yuuto; hai bài chuyên sâu về Seijin và arc Nhật ký khép lại. Tổng Wiki: 582 mục, 52 bài trên 1.000 chữ, 530 mục tham chiếu ngắn chưa đạt 1.000 chữ. Các hồ sơ cũ liên quan đã được cập nhật.
- Thông báo V11.6, bộ nhớ đệm PWA mới. Giữ schema SQLite và chức năng tài khoản.

## Sao lưu trước khi cập nhật
Sao lưu SQLite và mọi dữ liệu đăng riêng của Admin. `backup_db.py` tạo bản sao SQLite nhất quán trong môi trường có quyền truy cập cơ sở dữ liệu. Bản xuất dữ liệu trình duyệt không thay thế SQLite. Nếu dùng Render với lưu trữ tạm thời, redeploy có thể làm mất dữ liệu. Chỉ cập nhật sau khi có bản sao an toàn và phương án lưu trữ bền vững nếu cần bảo toàn tài khoản. Không tải cơ sở dữ liệu, mật khẩu hoặc bí mật lên GitHub.

## Cách cập nhật
1. Tải `Torejahanta_V11_6_UPDATE_ONLY.zip`, giải nén. Đây là gói chênh lệch dành cho V11.5. Nếu đang dùng bản cũ hơn, dùng mã nguồn đầy đủ V11.6 và giữ riêng thư mục dữ liệu.
2. Tải các file vào đúng thư mục repository GitHub chứa V11.5. Giữ cấu trúc `wiki_long/`, không tạo thư mục dự án lồng nhau. Ghi đè file cùng tên, không thay cơ sở dữ liệu.
3. Commit `Upgrade Chronicle Archive V11.6`.
4. Render: giữ nguyên Web Service, Branch, Root Directory, Build Command (`python --version`), Start Command (`python server.py`), Health Check Path (`/api/health`) và biến môi trường hiện có. `ARCHIVE_DATA` giữ nguyên. Giữ tài khoản Admin, không đặt lại mật khẩu. Với HTTPS, `ARCHIVE_ORIGIN` phải trùng URL công khai, `ARCHIVE_HOST=0.0.0.0`, `ARCHIVE_SECURE_COOKIE=1`.
5. Nếu chưa tự triển khai, chọn Manual Deploy → Deploy latest commit. Khi Live, kiểm tra `https://torejahanta-online.onrender.com/api/health` có version `11.6`, sau đó Ctrl+F5. Kiểm tra Part 1 chương 126–135 và bìa Part 4.
6. Đăng nhập tài khoản cũ, kiểm tra điểm, avatar, bình luận, bản đăng riêng. Các chương mới nhận +10 điểm một lần khi xác nhận đã đọc; nếu từng được Admin xuất bản riêng thì bản đăng riêng vẫn ưu tiên. Không tự động xóa dữ liệu người dùng.

## Kiểm thử và giới hạn
Build thành công. Kiểm thử API V11.5 → V11.6 trên SQLite thử nghiệm bảo toàn tài khoản, phiên đăng nhập, avatar, điểm, tiến độ, bình luận, đánh giá và bản đăng. Chống cộng điểm trùng, từ chối đề cương và yêu cầu sai Origin, quyền bảng xếp hạng và xóa tài khoản thử nghiệm đều được kiểm tra. Chromium đã kiểm tra 135 chương đạt 2.000–5.000 chữ, 10 chương mới đạt 3.000–5.000, 52 bài Wiki dài, 10 chủ đề Part, ảnh bìa Part 4 và bố cục 390px. Môi trường chặn localhost từ trình duyệt; do đó UI dùng API mô phỏng, API thực được kiểm thử riêng. Chưa triển khai trực tiếp lên Render, chưa kiểm toán bảo mật hoặc thử PWA trên thiết bị thật. Không thể bảo đảm bảo toàn dữ liệu nếu hosting đã xóa SQLite.
