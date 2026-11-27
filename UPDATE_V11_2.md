# Nâng cấp V11.1 → V11.2

10 chương 85–94 đã đạt 3.001–5.000 chữ (đếm theo khoảng trắng). 94/139 chương Part 1 đã có văn xuôi đạt chuẩn. Bìa Part 1 sử dụng ảnh Setsuna người dùng cung cấp, hiển thị tại thư viện và trang chi tiết Part 1; giữ nguyên poster kỷ niệm trang chủ. 35 bài Wiki chuyên sâu và 543 mục tham chiếu vẫn được giữ. Không thay đổi schema SQLite.

## Trước khi triển khai
- Sao lưu cơ sở dữ liệu SQLite bằng công cụ backup hiện có, xác minh bản sao và lưu trữ bền vững. Render Free có thể mất dữ liệu trên đĩa tạm khi redeploy. Không tải DB hoặc mật khẩu lên GitHub.
- Nếu đã đăng chương 85–94 qua Admin, bản đăng riêng được ưu tiên hơn bản tích hợp. Sao lưu nội dung riêng trước khi dùng chức năng gỡ bản đăng để hiển thị nội dung mới.

## GitHub và Render
1. Giải nén `Torejahanta_V11_2_UPDATE_ONLY.zip`, tải file lên đúng thư mục repository đang chạy V11.1, giữ cấu trúc thư mục.
2. Commit `Upgrade Chronicle Archive V11.2`.
3. Giữ Web Service, branch, Root Directory, ARCHIVE_DATA, biến môi trường và thông tin Admin. Start Command: `python server.py`. Health Check Path: `/api/health`.
4. Nếu chưa tự deploy, chọn Manual Deploy → Deploy latest commit. Khi Live, mở https://torejahanta-online.onrender.com/api/health và kiểm tra version 11.2.
5. Tải lại website (Ctrl+F5), vào Thư viện → Part 1 để xem bìa và đọc chương 85–94. Chương đã đủ độ dài có thể được xác nhận đọc để nhận +10 điểm một lần.
6. Nếu có cache PWA cũ, tải lại sau khi service worker mới kích hoạt.

## Kiểm thử
API V11.1 → V11.2: giữ dữ liệu tài khoản, phiên đăng nhập, bình luận, điểm, avatar, bản xuất bản; chương 85 được ghi nhận điểm một lần, chương 95 đề cương bị từ chối. Chromium với HTML và API mô phỏng đã kiểm tra 94 chương đủ độ dài, ảnh bìa, 35 bài Wiki dài, 10 chủ đề Part và bố cục điện thoại 390px. Truy cập localhost bằng trình duyệt bị chặn; chưa thử tích hợp trên Render thực tế hoặc kiểm toán bảo mật toàn diện.
