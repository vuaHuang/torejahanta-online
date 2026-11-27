# Torejāhantā no Nikki — V11.9: Signals Beyond the Sky

## Nội dung cập nhật
- Part 1 giữ nguyên 139/139 chương (405.646 chữ theo bộ đếm trình đọc).
- Part 2: 26/189 chương, tổng 81.858 chữ. Chương 17–26 gồm 30.849 chữ; mỗi chương đạt 3.000–5.000 chữ theo bộ đếm trình đọc.
- Ch.17–22 khép arc Siêu Tân Tinh; ch.23–26 mở arc Tín hiệu ngoài hành tinh tại Elnor. Ch.26 giới thiệu Faust từ phía Kajuran; tổ đội chưa xác nhận danh tính, chưa trực tiếp đối đầu Larkan/Cross hay kích hoạt Phase.
- Bìa Sieghart Paladin cho Part 7 từ ảnh người sáng tác gửi; giữ nguyên bìa Part 1–6 và poster chính/Wiki. Ảnh được nhúng trong HTML. Part 7 chưa được viết đầy đủ.
- 12 hồ sơ nhân vật mới, 56 hồ sơ Part 2, 397 hồ sơ toàn series. Wiki 614 mục, 58 bài dài trên 1.000 chữ, 556 mục ngắn. Hai bài chuyên sâu mới: Sieghart Paladin và Sangoro Daichi.
- Giữ nguyên schema SQLite V11.8, avatar, bình luận trực tiếp, xác minh Admin, điểm đọc và bảng xếp hạng tự nguyện. Không có DB thật hoặc mật khẩu trong ZIP.

## Cập nhật GitHub và Render từ V11.8
1. Sao lưu SQLite hiện tại (file archive.sqlite3 tại ARCHIVE_DATA) bằng backup_db.py, lưu ở nơi an toàn ngoài GitHub. Render Free dùng bộ nhớ tạm có thể mất SQLite khi redeploy. Xuất dữ liệu trình duyệt không thay thế bản sao DB.
2. Giải nén Torejahanta_V11_9_UPDATE_ONLY.zip. Tải các file lên đúng thư mục của repository hiện tại, ghi đè file cùng tên, giữ cấu trúc wiki_long/. Không tải DB, file .env hoặc mật khẩu. Không tạo thêm thư mục lồng chứa toàn bộ update.
3. Commit: Upgrade Chronicle Archive V11.9. Giữ nguyên Web Service, branch, root directory, ARCHIVE_DATA, ARCHIVE_ORIGIN, ARCHIVE_ADMIN_NAME/PASSWORD. Start Command: python server.py. Build Command: python --version (HTML đã dựng). Health Check Path: /api/health.
4. Nếu Render chưa tự triển khai, chọn Manual Deploy → Deploy latest commit. Khi Live, mở https://torejahanta-online.onrender.com/api/health, kiểm tra version=11.9.
5. Mở website, Ctrl+F5. Kiểm tra chương 17–26 Part 2, bìa Part 7 và đăng nhập cũ. Chương từng đăng qua Admin có thể ưu tiên hơn bản tích hợp; kiểm tra nội dung đó trước khi chỉnh sửa. Dữ liệu cũ chỉ được giữ nếu DB còn tồn tại.
6. Nếu gặp lỗi, xem Logs, kiểm tra commit đang chạy, root directory, Origin. Rollback mã nguồn không phục hồi DB đã mất.

## Kiểm thử
- test_v119.py /path/to/v11_8: API cục bộ; bảo toàn tài khoản, phiên đăng nhập, avatar, bình luận, đánh giá, tiến độ, điểm và bản đăng Admin; kiểm tra điểm không trùng và từ chối đề cương.
- test_ui_v119.py: Chromium offline; 139 chương Part 1 + 26 chương Part 2, kiểm tra độ dài, chuyển Part, bìa Part 7, 58 bài Wiki dài, bố cục điện thoại 390px.
- Chưa triển khai trực tiếp lên Render của người dùng, chưa kiểm thử tích hợp online trên trình duyệt, tải lớn hay kiểm toán bảo mật đầy đủ.
