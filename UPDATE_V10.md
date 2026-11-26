# Cập nhật Chronicle Archive V9 → V10

## 1. Bảo toàn dữ liệu trước khi cập nhật
V10 dùng migration cộng thêm bảng `reading_credits` và hai cột `avatar`, `rank_opt_in` vào bảng `users`. Không xóa hay đổi mật khẩu, phiên đăng nhập, bình luận, đánh giá, tiến độ hoặc chương xuất bản. Nếu đang dùng DB V9, giữ nguyên `ARCHIVE_DATA` và file `archive.sqlite3`. Tất cả dữ liệu cá nhân cần được lưu riêng, không đưa lên GitHub.

- Tại website cũ: Cài đặt → Xuất dữ liệu để sao lưu tiến độ cục bộ.
- Nếu có quyền truy cập môi trường máy chủ và CSDL: chạy `python backup_db.py /duong-dan-rieng/backup-v9.sqlite3` với cùng `ARCHIVE_DATA`. Tải bản sao ra nơi lưu trữ riêng an toàn trước khi deploy. Không chạy script trên một máy không chứa CSDL của website và tưởng đó là bản sao server.
- Render Free dùng hệ thống file tạm: SQLite có thể mất khi redeploy hoặc khởi động lại. Không thể bảo đảm giữ tài khoản nếu không có ổ đĩa bền vững hoặc bản sao ngoài máy chủ. Nếu chưa có bản sao, chưa redeploy nếu dữ liệu quan trọng. Các gói trả phí cần phụ huynh/người giám hộ hỗ trợ khi phù hợp.
- Giữ lại commit V9 và bản sao DB. Nếu cần rollback, mã nguồn V9 bỏ qua các cột/bảng bổ sung; tuyệt đối không khôi phục đè DB đang hoạt động khi chưa sao lưu dữ liệu mới.

## 2. Cập nhật repository hiện có
Tải `Torejahanta_V10_UPDATE_ONLY.zip`, giải nén. Trong repository GitHub đã liên kết Render, tải toàn bộ nội dung gói lên đúng thư mục chứa `server.py` và `index.html` của V9, giữ thư mục `wiki_long/`. Không tạo một thư mục V10 lồng trong V9. Nếu repository có cấu hình riêng, không ghi đè các tùy chỉnh ngoài gói này. Commit `Upgrade Chronicle Archive V10.0`.

Các tài sản ảnh đã được nhúng trực tiếp trong `index.html`, nên bản đọc offline hoạt động không cần ảnh rời. Hai file `anniversary-cover.jpg` và `anniversary-logo.jpg` dùng để build lại HTML; giữ chúng trong source.

## 3. Render
Giữ Web Service, repo, branch và root directory hiện có. Build command `python --version`, start command `python server.py`, health check `/api/health`. Giữ đúng các biến đang hoạt động:

- `ARCHIVE_ORIGIN=https://torejahanta-online.onrender.com` (hoặc tên miền HTTPS thực tế, không có / cuối, path, fragment)
- `ARCHIVE_HOST=0.0.0.0`
- `ARCHIVE_SECURE_COOKIE=1`
- `ARCHIVE_DATA` giữ nguyên thư mục đang chứa CSDL; không chuyển sang thư mục mới một cách tùy tiện.
- Giữ `ARCHIVE_ADMIN_NAME`, `ARCHIVE_ADMIN_PASSWORD`. Không bật `ARCHIVE_RESET_ADMIN=1` khi không cần đặt lại mật khẩu.

Manual Deploy → Deploy latest commit nếu không tự deploy. Sau khi Live, mở `/api/health`, kiểm tra `version: "10.0"`, `ok: true` và `database: "ready"`. Health chỉ kiểm tra server, không xác nhận dữ liệu cũ đã được giữ. Sau đó mở website và Ctrl+F5. Nếu vẫn hiện giao diện cũ, kiểm tra commit đang chạy; đóng và mở lại tab/PWA; có thể cần cập nhật cache của service worker. Không xóa toàn bộ dữ liệu trình duyệt nếu chưa xuất tiến độ.

## 4. Kiểm tra tính năng
- Mở trang chủ: poster kỷ niệm, logo ảnh và thanh BIG UPDATE 10.0 có nút xem chi tiết/đóng.
- Đăng nhập tài khoản cũ. Dấu tích Admin tiếp tục do quyền trong DB xác định.
- Tài khoản → Đổi avatar: chọn 1 trong 10 huy hiệu, lưu hồ sơ. Không yêu cầu tải ảnh cá nhân.
- Đọc chương văn xuôi → cuối chương → Xác nhận đã đọc · +10 điểm. Một chương chỉ được tính một lần, reload không cộng lại. Không tính đề cương hoặc việc chỉ mở trang. Điểm bắt đầu từ V10; trạng thái đánh dấu đọc cũ vẫn còn nhưng không được tự động quy đổi thành điểm. Đây là xác nhận của độc giả, không phải hệ thống kiểm tra họ đã thật sự đọc hết từng dòng.
- Trong Tài khoản, bật quyền công khai bí danh/điểm nếu muốn xuất hiện trong BXH. Mặc định tắt. BXH hiển thị tối đa 100 hồ sơ đã đồng ý, tổng chương và điểm, không công khai trạng thái trực tuyến hoặc chương đang đọc. Tắt quyền công khai bất kỳ lúc nào không làm mất điểm.
- Kiểm tra bình luận, bookmark, trang quản trị, Wiki và các chương 61–70.

## 5. Giới hạn và kiểm thử
Đã kiểm thử API bằng DB tạm tạo bởi V9, giữ phiên đăng nhập, bình luận, rating, tiến độ và publication; cộng điểm không trùng, từ chối đề cương, kiểm tra avatar, tùy chọn BXH và xóa tài khoản. Chromium kiểm tra UI bằng HTML và API mô phỏng do chặn localhost. Chưa deploy trực tiếp lên Render của bạn, chưa kiểm toán bảo mật production, chưa kiểm thử tích hợp thực trên hosting/PWA điện thoại. Các ảnh giao diện tài khoản/BXH sử dụng tài khoản giả lập. Nếu dùng công khai, tiếp tục kiểm duyệt bình luận, sao lưu và rà soát bảo mật.
