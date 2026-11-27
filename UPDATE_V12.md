# Chronicle Archive V12.0 — Christmas Edition

## Nội dung
- Giao diện mùa Giáng sinh: xanh thông, đỏ rượu vang, vàng kim; tuyết rơi CSS nhẹ, không tương tác với chuột, hỗ trợ prefers-reduced-motion. Có thể tắt chủ đề/tuyết ở Cài đặt. Lời chúc tự mở ở lần đầu của mỗi phiên nếu trình duyệt hỗ trợ sessionStorage; mở lại bằng nút Chi tiết.
- Bìa Part 8 Kioku no Karada dùng ảnh Mikage Seijin được cung cấp, nhúng trực tiếp vào HTML. Bìa Part 1–7 và Wiki giữ nguyên.
- Theo khoảng chương ghi rõ trong yêu cầu, biên tập mở rộng chương 17–26 Part 2, không thay bằng chương 27–36. 10 chương này có tổng 35.285 chữ, tăng 4.436 chữ so với V11.9; đều 3.000–5.000 chữ (đếm theo khoảng trắng). Không tăng số chương đã viết: Part 1 139/139, Part 2 26/189. Chương 27 trở đi vẫn là đề cương.
- 614 mục Wiki, 60 bài chuyên sâu trên 1.000 chữ; hai bài mới đạt chuẩn là Mikage Seijin và Faust Kajuran. 554 mục vẫn là hồ sơ ngắn.
- Không thay đổi schema SQLite; giữ tài khoản, điểm, bình luận, avatar, dữ liệu Admin.

## Cập nhật GitHub + Render từ V11.9
1. Sao lưu SQLite bằng phương thức đã có trên hosting. Nếu dữ liệu hiện trên ổ tạm của Render Free, redeploy có thể xóa dữ liệu; không tiến hành nếu chưa có bản sao an toàn và cần giữ tài khoản. Sao lưu trình duyệt riêng ở Cài đặt, không thay cho SQLite.
2. Tải và giải nén `Torejahanta_V12_UPDATE_ONLY.zip`. Giữ đúng cấu trúc thư mục: `wiki_long/` ở thư mục gốc mã nguồn. Upload tất cả file trong gói lên repository cũ. Không upload DB, mật khẩu, .env hoặc bản sao lưu riêng. Không xóa dữ liệu cũ. Gói dành cho V11.9; nếu dùng phiên bản thấp hơn, nên dùng ZIP mã nguồn đầy đủ sau khi sao lưu và kiểm tra tương thích.
3. Commit `Upgrade Chronicle Archive V12.0 Christmas Edition`. Giữ nguyên Web Service, branch và root directory. Build Command `python --version`; Start Command `python server.py`; Health Check Path `/api/health`.
4. Giữ nguyên ARCHIVE_DATA, ARCHIVE_ADMIN_NAME, ARCHIVE_ADMIN_PASSWORD, ARCHIVE_HOST, ARCHIVE_SECURE_COOKIE, ARCHIVE_ORIGIN và thiết lập ổ đĩa hiện tại. ARCHIVE_ORIGIN phải khớp tên miền HTTPS chính xác (không dấu / cuối).
5. Nếu chưa tự deploy, chọn Manual Deploy → Deploy latest commit. Chờ Render báo Live. Mở https://torejahanta-online.onrender.com/api/health để xem `version: "12.0"` và `database: "ready"`.
6. Nhấn Ctrl+F5 ở trang chủ; kiểm tra lời chúc Noel, bìa Part 8, chương 17–26 và Wiki. Kiểm tra đăng nhập bằng tài khoản cũ. Các chương đã được Admin đăng riêng có thể ưu tiên hơn bản tích hợp mới; không xóa bản đăng cũ khi chưa sao lưu.
7. Nếu trang còn cache cũ, tải lại cứng. Nếu triển khai thất bại, xem Logs và rollback code; rollback không tự phục hồi cơ sở dữ liệu bị mất trên ổ tạm.

## Trình đọc offline
Mở HTML bằng Chrome/Edge. Cài đặt → Chủ đề Giáng sinh hoặc Hiệu ứng tuyết rơi để tắt/bật riêng. Cơ chế lưu phụ thuộc localStorage của trình duyệt. Nút Chi tiết ở thanh thông báo mở lại lời chúc.

## Kiểm thử và giới hạn
Đã kiểm thử độ dài chương bằng Chromium, mục lục, ảnh Part 8, popup, tuyết, giảm chuyển động, điều khiển cài đặt và bố cục 390px. API nâng cấp V11.9→V12.0 thử trên SQLite tạm xác nhận tài khoản, phiên, avatar, điểm, bình luận, đánh giá và bản xuất bản cũ giữ nguyên. Browser chặn điều hướng tới địa chỉ thử nghiệm; lưu tùy chọn sau reload, PWA và tích hợp trực tuyến thực tế chưa được kiểm chứng. Không triển khai trực tiếp lên Render, không kiểm toán bảo mật toàn diện.
