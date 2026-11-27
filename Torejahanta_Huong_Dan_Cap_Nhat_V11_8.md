# Torejāhantā no Nikki — Cập nhật V11.8: Echoes of Kajuran

## Nội dung
- Part 1 giữ nguyên 139/139 chương (405.646 chữ theo khoảng trắng; các chương cũ theo chuẩn 2.000–5.000).
- Part 2 hoàn thành 16/189 chương, tổng 51.009 chữ. Chương 7–16 có 32.820 chữ; mỗi chương trong khoảng 3.000–5.000 chữ.
- Bìa Maru Kajuran cho Part 6, giữ nguyên 5 bìa trước và poster trang chủ/Wiki. Ảnh nhúng trong HTML.
- Wiki 600 mục, 56 bài chuyên sâu trên 1.000 chữ và 544 mục ngắn. Bổ sung Arvenza, Maru, 9 nhân vật và 2 mục sự kiện/địa điểm.
- Giữ nguyên các chức năng V11.7: tài khoản bí danh, avatar, điểm đọc, bảng xếp hạng tự nguyện, bình luận và Admin. Không thay đổi schema SQLite.
- Tên Kajuran xuất hiện tại Arvenza; chưa xác nhận danh tính hai bóng người. Chưa có các Phase của Raido hay cuộc xâm lược công khai. Part 6 là tiền truyện, chưa hoàn thành văn xuôi.

## Cập nhật website đang chạy V11.7 trên GitHub/Render
1. Sao lưu SQLite hiện tại (file archive.sqlite3 tại ARCHIVE_DATA). Dùng công cụ backup_db.py với đường dẫn đúng, giữ bản sao ở nơi an toàn ngoài GitHub. Nếu Render Free dùng lưu trữ tạm, redeploy có thể làm mất dữ liệu. Xuất dữ liệu trình duyệt không thay thế backup SQLite.
2. Giải nén Torejahanta_V11_8_UPDATE_ONLY.zip; tải nội dung gói lên đúng thư mục repository V11.7, giữ cấu trúc wiki_long/. Ghi đè các file có cùng tên. Không upload DB, mật khẩu, file .env hoặc đặt lại admin.
3. Commit: Upgrade Chronicle Archive V11.8. Giữ nguyên Web Service, branch, root directory, ARCHIVE_DATA, ARCHIVE_ORIGIN, ARCHIVE_ADMIN_NAME/PASSWORD. Start Command: python server.py; Build Command: python --version (index.html đã được build). Health Check Path: /api/health. Không cần tạo server mới.
4. Nếu Render không tự deploy, chọn Manual Deploy → Deploy latest commit. Khi Live, mở https://torejahanta-online.onrender.com/api/health và kiểm tra version=11.8. Địa chỉ này là hosting đang được người dùng thiết lập, chưa được kiểm tra trực tiếp trong lần cập nhật.
5. Mở website và Ctrl+F5. Kiểm tra Part 2 chương 7–16, Part 6 có ảnh mới, Wiki và đăng nhập cũ. Chương đã từng được Admin đăng riêng có thể ưu tiên hơn bản tích hợp; hãy kiểm tra trước khi ghi đè nội dung đó. Dữ liệu cũ chỉ được giữ nếu DB tồn tại.
6. Nếu deploy gặp lỗi, xem Logs, kiểm tra thư mục chứa server.py, commit đang chạy và biến ARCHIVE_ORIGIN. Có thể rollback mã nguồn; việc rollback không khôi phục dữ liệu SQLite đã mất.

## Kiểm thử
- test_v118.py /path/to/v11_7: API cục bộ, nâng cấp cơ sở dữ liệu, bảo toàn tài khoản, phiên đăng nhập, avatar, bình luận, tiến độ, bản đăng admin; kiểm tra điểm không cộng trùng và từ chối đề cương.
- test_ui_v118.py: Chromium offline, 139 chương Part 1 + 16 chương Part 2; 10 chương mới đạt độ dài, ảnh Part 6, 56 bài Wiki chuyên sâu và bố cục 390 px.
- Chưa triển khai trực tiếp trên Render; chưa kiểm thử tích hợp online với trình duyệt, tải lớn hay kiểm toán bảo mật đầy đủ.
