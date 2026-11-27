# Nâng cấp V11.0 → V11.1

Chương 76–84 đã được mở rộng thành 9 chương văn xuôi, mỗi chương 3.001–5.000 chữ (đếm theo khoảng trắng). Chương 85–90 giữ nguyên bản ngắn. Không có thay đổi schema, tài khoản, điểm đọc, bình luận hoặc chức năng quản trị. Có thêm 8 hồ sơ tham chiếu nhân vật; giữ 35 bài Wiki chuyên sâu.

## Trước khi triển khai
- Sao lưu SQLite và xác minh ổ lưu trữ bền vững. Render Free có thể mất DB khi redeploy. Không đưa DB, mật khẩu hoặc file bí mật lên GitHub.
- Các chương do Admin từng xuất bản được ưu tiên hơn bản tích hợp. Nếu có bản đăng riêng 76–84, sao lưu bản đó rồi dùng chức năng gỡ bản đăng riêng nếu muốn hiển thị nội dung tích hợp mới.

## GitHub và Render
1. Giải nén `Torejahanta_V11_1_UPDATE_ONLY.zip`, tải các file bên trong lên đúng vị trí trong repository đang chạy V11. Giữ cấu trúc `wiki_long/`.
2. Commit `Upgrade Chronicle Archive V11.1`.
3. Giữ Web Service, branch, Root Directory, ARCHIVE_DATA, thông tin Admin và các biến Origin/cookie hiện tại. Start Command vẫn là `python server.py`, Health Check Path `/api/health`.
4. Nếu chưa tự động deploy, chọn Manual Deploy → Deploy latest commit. Khi Live, kiểm tra https://torejahanta-online.onrender.com/api/health (version 11.1, database ready).
5. Mở website và Ctrl+F5. Kiểm tra chương 76–84, đăng nhập tài khoản cũ. Chương mới đủ điều kiện nhận 10 điểm mỗi tài khoản/chương, không cộng trùng. Nếu cache PWA cũ còn hiển thị, tải lại sau khi service worker mới kích hoạt.

## Kiểm thử
Kiểm thử API V11→V11.1 trên SQLite thử nghiệm: giữ tài khoản, phiên đăng nhập, bình luận, điểm, avatar, bản xuất bản; chương 76 nhận điểm một lần và chương 85 bị từ chối. Chromium đã kiểm tra 84 chương đủ độ dài, Wiki, 10 theme, bố cục mobile và chức năng điểm bằng API mô phỏng. Môi trường chặn trình duyệt truy cập localhost, chưa kiểm thử tích hợp trực tiếp trên Render.
