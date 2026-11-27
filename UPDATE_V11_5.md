# Cập nhật Chronicle Archive V11.4 → V11.5

## Nội dung
- 10 chương mới của Part 1, chương 116–125, tổng 31.257 đơn vị đếm theo khoảng trắng. Mỗi chương 3.000–5.000; 125/139 chương hoàn chỉnh, tổng 360.516 chữ; còn 14 đề cương. Các chương 1–115 giữ nguyên.
- Bìa Kumon Taiga cho Part 3 (trang chủ, thư viện, trang chi tiết), ảnh nhúng HTML, giữ nguyên bìa Part 1/2, bìa Wiki và bìa kỷ niệm. Part 3 vẫn có 120 mục chương theo concept, chưa được viết đầy đủ.
- 10 hồ sơ nhân vật mới (189 ở Part 1, 363 theo Part toàn series), 3 mục Wiki về Arnel, Orel và Vua Lục địa Đen; 2 bài mở rộng trên 1.000 chữ: Kumon Taiga và Arnel. Wiki có 572 mục, 50 bài dài, 522 mục tham chiếu ngắn chưa đạt 1.000 chữ. Bổ sung diễn biến cho Haruka, Genba, Hajime, Ryuga và các mục liên quan.
- Thông báo V11.5, cập nhật bộ nhớ đệm PWA; giữ nguyên schema SQLite và chức năng tài khoản.

## Sao lưu trước khi cập nhật
Sao lưu SQLite và mọi dữ liệu đăng riêng của Admin. `backup_db.py` tạo bản sao SQLite nhất quán trong môi trường có quyền truy cập cơ sở dữ liệu. Bản xuất dữ liệu trình duyệt không thay thế SQLite. Render Free có bộ nhớ file tạm: redeploy có thể mất dữ liệu. Nếu dữ liệu quan trọng, chỉ deploy sau khi có bản sao an toàn và phương án lưu trữ bền vững. Không tải DB hoặc bí mật lên GitHub.

## Các bước cập nhật
1. Tải `Torejahanta_V11_5_UPDATE_ONLY.zip`, giải nén. Đây là gói chênh lệch dành cho V11.4. Nếu đang dùng bản cũ hơn, dùng mã nguồn đầy đủ V11.5 và giữ riêng thư mục dữ liệu.
2. Tải file vào đúng thư mục repository GitHub chứa V11.4. Giữ cấu trúc `wiki_long/`, không tạo thêm thư mục dự án lồng nhau, ghi đè các file cũ cùng tên. Không thay cơ sở dữ liệu.
3. Commit `Upgrade Chronicle Archive V11.5`.
4. Render: giữ Web Service, Branch, Root Directory, Build Command (`python --version`), Start Command (`python server.py`), Health Check Path (`/api/health`) và các biến môi trường hiện tại. `ARCHIVE_DATA` không đổi; giữ tài khoản Admin, không đặt lại mật khẩu; `ARCHIVE_ORIGIN` phải trùng URL HTTPS, `ARCHIVE_HOST=0.0.0.0`, `ARCHIVE_SECURE_COOKIE=1` nếu sử dụng HTTPS.
5. Nếu chưa tự triển khai, chọn Manual Deploy → Deploy latest commit. Khi Live, kiểm tra `https://torejahanta-online.onrender.com/api/health` có version `11.5`, sau đó Ctrl+F5. Kiểm tra Part 1 chương 116–125 và bìa Part 3.
6. Đăng nhập tài khoản cũ, kiểm tra điểm, avatar, bình luận và bản đăng riêng. Các chương mới nhận +10 điểm một lần khi xác nhận đã đọc. Nếu chương đã từng được xuất bản riêng qua Admin thì bản đăng đó vẫn được ưu tiên, không tự động xóa.

## Kiểm thử và giới hạn
Build thành công. Kiểm thử API V11.4 → V11.5 trên SQLite thử nghiệm bảo toàn phiên đăng nhập, avatar, điểm, tiến độ, bình luận, đánh giá và bản đăng. Chống cộng trùng, từ chối đề cương và yêu cầu sai Origin, quyền bảng xếp hạng và xóa tài khoản thử nghiệm đều được kiểm tra. Chromium đã kiểm tra 125 chương đạt 2.000–5.000 chữ, 10 chương mới đạt 3.000–5.000, 50 bài Wiki dài, 10 chủ đề Part, ảnh bìa Part 3 và bố cục 390px. Môi trường chặn truy cập localhost qua trình duyệt, nên kiểm tra UI với API mô phỏng và API thực riêng. Chưa triển khai Render thật, chưa kiểm toán bảo mật hoặc thử PWA trên điện thoại thật. Không thể bảo đảm bảo toàn SQLite nếu hosting đã xóa dữ liệu.
