# Nâng cấp V11.2 → V11.3 — Kho tri thức Torejāhantā

## Nội dung
Chương 95–104 đã viết đủ, mỗi chương 3.000–5.000 chữ theo khoảng trắng, tổng 30.507 chữ. Part 1 có 104/139 chương văn xuôi đạt chuẩn và 35 đề cương. Wiki có 546 mục tra cứu, 45 bài trên 1.000 chữ (10 bài mở rộng mới), 501 hồ sơ ngắn chưa đạt yêu cầu độ dài. Bìa Wiki dùng ảnh kỷ niệm do người sáng tác cung cấp; giữ bìa Part 1 và trang chủ. Không thay đổi schema SQLite.

## Trước khi cập nhật
- Sao lưu cơ sở dữ liệu bằng `backup_db.py` trên máy chủ có quyền truy cập dữ liệu, kiểm tra bản sao và lưu trữ bền vững. Render Free có thể mất SQLite trên đĩa tạm khi redeploy. Xuất dữ liệu trình duyệt không thay thế bản sao DB. Không tải DB hoặc bí mật lên GitHub.
- Nếu từng đăng chương 95–104 qua Admin, bản đăng riêng được ưu tiên. Sao lưu bản riêng trước khi cân nhắc gỡ để hiển thị nội dung mới.

## Cập nhật GitHub và Render
1. Giải nén `Torejahanta_V11_3_UPDATE_ONLY.zip` và tải file vào đúng thư mục repository đang chạy V11.2. Giữ cấu trúc `wiki_long/`; gói đã có index.html dựng sẵn.
2. Commit `Upgrade Chronicle Archive V11.3`.
3. Giữ Web Service, branch, Root Directory, ARCHIVE_DATA, biến môi trường và thông tin Admin. Start Command: `python server.py`. Health Check Path: `/api/health`.
4. Nếu Render chưa tự triển khai, chọn Manual Deploy → Deploy latest commit. Khi Live, mở https://torejahanta-online.onrender.com/api/health và kiểm tra version 11.3.
5. Mở website, nhấn Ctrl+F5. Vào Wiki để xem bìa mới; vào Thư viện → Part 1 để đọc 95–104. Nếu cache PWA cũ, tải lại sau khi service worker mới được kích hoạt. Chương hoàn chỉnh đủ điều kiện xác nhận đọc +10 điểm một lần.

## Kiểm thử
Kiểm tra API V11.2 → V11.3 thành công trên DB thử nghiệm: tài khoản, phiên đăng nhập, bình luận, điểm, avatar, bản đăng riêng; chương 95 được tính điểm một lần, đề cương 105 bị từ chối. Chromium nạp HTML với API mô phỏng kiểm tra 104 chương, 45 Wiki dài, ảnh Wiki, ảnh Part 1, 10 chủ đề và bố cục 390px. Truy cập localhost bằng trình duyệt bị chặn; chưa triển khai lên Render thật, chưa kiểm thử tải lớn hoặc kiểm toán bảo mật toàn diện.
