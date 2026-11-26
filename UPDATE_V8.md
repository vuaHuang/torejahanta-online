# Cập nhật Chronicle Archive V7 → V8 (Render / GitHub)

**Trước khi commit:** sao lưu dữ liệu trình duyệt bằng Cài đặt → Xuất dữ liệu. Sao lưu các chương Admin đã đăng và SQLite riêng tư. Dữ liệu SQLite trên filesystem tạm của Render có thể mất khi restart/redeploy. Không đổi ARCHIVE_DATA, không tạo service khác, không tải database, backup, token hoặc mật khẩu lên GitHub. Nếu chưa thể sao lưu và dữ liệu cũ quan trọng, chưa nên redeploy. Bản sao dữ liệu trình duyệt không thay thế backup SQLite. Nếu có quyền shell và script V7, chạy `python backup_db.py /duong-dan-rieng/archive-backup.sqlite3` với cùng ARCHIVE_DATA như server; lưu bản sao ở nơi bền vững, riêng tư. Nếu cần dịch vụ trả phí, nhờ phụ huynh/người giám hộ hỗ trợ.

1. Ghi lại commit V7 đang chạy. Giải nén `Torejahanta_V8_UPDATE_ONLY.zip`. Upload **nội dung bên trong** vào cùng thư mục repository GitHub đang chứa `server.py` và `index.html`, giữ đường dẫn các thư mục con như `wiki_long/`. Không tạo thư mục V8 lồng bên trong. Commit `Upgrade Chronicle Archive V8.0` sau khi sao lưu.
2. Render: giữ nguyên Web Service, branch, Root Directory, Build Command `python --version`, Start Command `python server.py`, Health Check Path `/api/health`. Không đặt cứng PORT. Giữ nguyên ARCHIVE_DATA, ARCHIVE_ADMIN_NAME, ARCHIVE_ADMIN_PASSWORD; không bật ARCHIVE_RESET_ADMIN nếu không cần đổi mật khẩu. Kiểm tra ARCHIVE_ORIGIN=https://torejahanta-online.onrender.com (không dấu / cuối), ARCHIVE_HOST=0.0.0.0, ARCHIVE_SECURE_COOKIE=1. Không đổi các biến đúng chỉ để nâng cấp.
3. Nếu Auto Deploy không bật, Manual Deploy → Deploy latest commit. Xem Logs đến khi Live. Kiểm tra https://torejahanta-online.onrender.com/api/health trả `ok: true`, `version: "8.0"`, `database: "ready"`. Health chỉ chứng minh DB mở được, không chứng minh dữ liệu cũ còn nguyên.
4. Mở lại trang, Ctrl+F5. Điện thoại/PWA đóng và mở lại khi có mạng. Không xóa toàn bộ site data nếu chưa sao lưu. Kiểm tra Part 1 chương 41–50, Wiki → Bài chuyên sâu, Cài đặt → Chủ đề từng Part, đăng nhập tài khoản cũ.
5. Kiểm tra đăng bình luận mới bằng tài khoản độc giả, báo cáo hoặc tự xóa bình luận. Admin kiểm tra mục quản trị, có thể ẩn hoặc khôi phục nội dung. Bình luận cũ đang chờ duyệt không tự chuyển thành công khai. Duy trì người kiểm duyệt sau khi mở tính năng, tránh công khai thông tin cá nhân.

## Xử lý lỗi
- Origin: kiểm tra tên miền chính xác, không tắt kiểm tra Origin.
- Vẫn V7: kiểm tra commit, branch/Root Directory, tải lại trang. 
- Không thấy chương mới: bản nháp riêng hoặc bản đã đăng qua Admin có thể được ưu tiên hơn bản nhúng; sao lưu trước khi khôi phục bản chính thức.
- Không đăng nhập được tài khoản cũ: kiểm tra đường dẫn SQLite/ổ lưu trữ và bản sao. ZIP không khôi phục được dữ liệu máy chủ đã mất.
- Deploy lỗi: xem Logs; nếu cần, rollback commit V7 (không thay thế khôi phục database). V8 chỉ thêm bảng báo cáo, giữ schema và session cũ. 

## Giới hạn
API/migration và UI được kiểm tra cục bộ riêng biệt; chưa triển khai thực tế lên Render của bạn, chưa kiểm thử tích hợp browser-host đầy đủ, chưa kiểm toán bảo mật/kiểm thử tải lớn. Vẫn cần kiểm duyệt cộng đồng sau khi bình luận được đăng. Wiki có 10 bài trên 1.000 chữ, 469 hồ sơ ngắn. 
