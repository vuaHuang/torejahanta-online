# Chronicle Archive V12.4 — Winter Edition: Hai ý chí trước ngưỡng cửa

Nâng cấp từ V12.3. Part 2 thêm chương 57–66 (31.854 chữ nội dung, mỗi chương 3.000–5.000 theo bộ đếm JavaScript). Part 1 giữ nguyên 139 chương (405.646 chữ), Part 2 đạt 66/189 chương (210.551 chữ). Cross gặp Raido, Larkan tới Neralis, hai người đối đầu trong hành lang chồng lấn rồi trở về, chưa phân thắng bại và chưa hợp nhất. Giữ nguyên toàn bộ chương cũ, 10 bìa, giao diện Winter và tùy chọn hiệu ứng. Wiki 654 mục, 72 bài chuyên sâu trên 1.000 chữ, 582 mục tham chiếu ngắn. Thêm Lysa, Eren Sol và Navel cùng 2 mục sự kiện; mở rộng Cross, Larkan và các hồ sơ liên quan.

## Cập nhật GitHub / Render
1. Sao lưu SQLite trên máy chủ đang chạy trước khi redeploy. Xem `backup_db.py`, xác định đúng thư mục `ARCHIVE_DATA`. Không tải DB, bản sao DB hoặc mật khẩu lên GitHub. Render Free sử dụng lưu trữ tạm thời; nếu không có bản sao dữ liệu an toàn thì không thể đảm bảo giữ tài khoản và bình luận khi triển khai lại. File xuất bookmark/tiến độ từ trình duyệt không thay thế DB.
2. Giải nén `Torejahanta_V12_4_UPDATE_ONLY.zip`. Tải nội dung vào đúng thư mục gốc mã nguồn V12.3 trên repository đang liên kết Render, ghi đè file tương ứng. Giữ nguyên cấu trúc `wiki_long/`. Không tạo một thư mục V12.4 lồng bên trong repository. Không cần chạy build.py vì index.html đã dựng sẵn.
3. Commit: `Upgrade Chronicle Archive V12.4 Winter Edition`.
4. Giữ nguyên Web Service, tên miền, branch, Root Directory, Start Command `python server.py`, ARCHIVE_DATA, tài khoản Admin và biến môi trường. Nếu chưa tự động deploy, chọn Manual Deploy > Deploy latest commit trong Render.
5. Khi Live, truy cập https://torejahanta-online.onrender.com/api/health và kiểm tra version 12.4. Mở web, Ctrl+F5, kiểm tra Part 2 chương 57–66, mục chương mới nhất, Wiki và đăng nhập cũ. Mỗi chương mới nhận 10 điểm một lần khi người đọc xác nhận hoàn thành, giữ nguyên tùy chọn tham gia bảng xếp hạng.
6. Nếu lỗi, xem Logs, xác nhận commit đang chạy và vị trí file. Có thể rollback về commit V12.3; rollback mã nguồn không phục hồi DB bị mất. Khôi phục từ bản sao DB nếu cần.

## Kiểm thử và giới hạn
Chromium với HTML dựng sẵn: 139 chương Part 1, 66 chương Part 2 đạt chuẩn độ dài tương ứng; Wiki, mục chương mới nhất, thông báo mùa đông, bìa Part 10, bố cục 390px, công tắc Winter/tuyết và reduced motion đều PASS. API cục bộ và SQLite thử nghiệm: giữ tài khoản, phiên, bình luận, đánh giá, tiến độ, bài đăng Admin, avatar, quyền công khai BXH; điểm đọc không trùng, từ chối đề cương, sai Origin và chưa đăng nhập. Chưa triển khai Render thật, chưa kiểm thử tích hợp online toàn diện, PWA trên điện thoại thật, lưu tùy chọn sau reload, tải lớn hoặc kiểm toán bảo mật. Backend Python HTTP Server là bản thử nghiệm.
