# Cập nhật Chronicle Archive V11.3 → V11.4

## Nội dung
- Chương 105–115 của Part 1: 11 chương, 35.131 đơn vị đếm theo khoảng trắng; mỗi chương 3.000–5.000. Tổng Part 1: 115/139 chương, 329.259 chữ.
- Bìa Hikaru Raido dành riêng cho Part 2 (Thư viện, trang chủ, trang Part 2), giữ nguyên bìa Part 1, Wiki và ảnh kỷ niệm trang chủ. Bìa mới không đồng nghĩa Part 2 đã có văn xuôi đầy đủ.
- 10 hồ sơ nhân vật mới, 3 mục Wiki về Venn, hội đồng sáu lục địa và bản đồ Haruka; 3 bài chuyên sâu mới: Đại thảm họa Lục địa Đen, Hikaru Raido, Bản đồ của Haruka. 559 mục, 48 bài dài trên 1.000 chữ; 511 mục tham chiếu ngắn chưa đạt độ dài. Cập nhật hồ sơ Gen, Hiro, Haruka, Excalibur và sửa thông tin trạng thái chương đã cũ.
- Thanh thông báo V11.4, chỉnh thanh điều hướng di động 6 cột, đổi cache PWA. Schema SQLite không thay đổi.

## Trước khi cập nhật
Sao lưu SQLite và mọi dữ liệu đăng riêng của Admin. `backup_db.py` có thể tạo bản sao SQLite nhất quán khi chạy trong môi trường có quyền truy cập cơ sở dữ liệu. Bản xuất dữ liệu trình duyệt không thay thế SQLite. Render Free có hệ thống file tạm: redeploy có thể làm mất dữ liệu. Nếu dữ liệu quan trọng, chỉ deploy sau khi có bản sao an toàn và phương án lưu trữ bền vững. Không tải DB, file môi trường hoặc mật khẩu lên GitHub.

## Các bước
1. Tải `Torejahanta_V11_4_UPDATE_ONLY.zip`, giải nén. Đây là gói chênh lệch cho đúng V11.3; nếu đang dùng bản cũ hơn, dùng mã nguồn đầy đủ, không ghi đè thư mục dữ liệu riêng.
2. Mở repository GitHub hiện tại, tải toàn bộ file đã giải nén vào đúng thư mục chứa V11.3. Giữ cấu trúc `wiki_long/`; ghi đè đúng các file cũ, không tạo thêm thư mục dự án lồng nhau.
3. Commit: `Upgrade Chronicle Archive V11.4`.
4. Giữ nguyên Web Service, Branch, Root Directory, Build Command (`python --version`), Start Command (`python server.py`), Health Check Path (`/api/health`) và `ARCHIVE_DATA`, `ARCHIVE_ADMIN_NAME`, `ARCHIVE_ADMIN_PASSWORD`. Giữ `ARCHIVE_ORIGIN` trùng URL HTTPS của website, `ARCHIVE_HOST=0.0.0.0`, `ARCHIVE_SECURE_COOKIE=1` cho hosting HTTPS. Không đặt lại tài khoản quản trị.
5. Nếu chưa tự động triển khai, chọn Manual Deploy → Deploy latest commit trên Render. Kiểm tra `/api/health` có version `11.4`. Mở website, Ctrl+F5; kiểm tra Thư viện → Part 2 và chương 105–115.
6. Kiểm tra tài khoản, điểm, bình luận và bản đăng cũ. Mỗi chương mới nhận +10 điểm một lần khi tự xác nhận. Nếu từng đăng riêng các chương qua Admin, bản đăng đó vẫn được ưu tiên hơn bản tích hợp; không tự xóa bản đăng.

## Kiểm thử và giới hạn
API thử nghiệm V11.3 → V11.4 giữ nguyên tài khoản, phiên đăng nhập, avatar, điểm, bình luận, đánh giá và bản đăng. Kiểm tra chống cộng trùng, đề cương không được nhận điểm, xác thực quyền, Origin, tùy chọn công khai BXH và xóa tài khoản thử nghiệm. Chromium kiểm tra HTML, bìa Part 1/2, Wiki, 10 chủ đề, độ dài chương và bố cục 390px. Trình duyệt môi trường thử nghiệm chặn localhost nên kiểm tra giao diện cộng đồng dùng API mô phỏng; kiểm thử API độc lập chạy trên máy chủ thực cục bộ. Chưa triển khai Render, chưa kiểm toán bảo mật, PWA chưa kiểm tra trên thiết bị thật. Không bảo đảm dữ liệu cũ nếu hosting đã xóa SQLite.
