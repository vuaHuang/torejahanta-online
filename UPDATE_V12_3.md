# Chronicle Archive V12.3 — Winter Edition: Thất Tinh

Nâng cấp từ V12.2: Part 2 chương 47–56 (30.725 chữ, 3.045–3.101 chữ/chương theo bộ đếm khoảng trắng JS). Part 1 giữ nguyên 139 chương, Part 2 đạt 56/189 chương và 178.697 chữ. Rà soát đại từ Faust ở chương 38, 40–42, 44–45 theo concept (Faust là nữ), thống nhất chi tiết Orven ở chương 44; tổng văn xuôi cũ giảm 2 chữ. Không thay đổi các mốc truyện chính. Cross chưa trực tiếp gặp Raido; chưa kích hoạt Phase. Wiki 649 mục, 70 bài trên 1.000 chữ; 579 hồ sơ ngắn chưa đạt chuẩn. Thêm 7 hồ sơ nhân vật (Sarel được nhắc tới), 2 mục sự kiện, 5 bài chuyên sâu Thất Tinh. Trang chủ thêm mục chương mới nhất; giữ Winter, 10 bìa và tùy chọn tắt hiệu ứng.

## Cập nhật GitHub / Render
1. Sao lưu SQLite trên máy chủ đang chạy trước khi redeploy. Xem backup_db.py và xác định đúng ARCHIVE_DATA. Không tải cơ sở dữ liệu, bản sao hay mật khẩu lên GitHub. Render Free dùng bộ nhớ tạm: nếu không có cách lấy bản sao dữ liệu, không thể đảm bảo tài khoản/điểm/bình luận sẽ còn sau redeploy. Không nhầm bản xuất tiến độ từ trình duyệt với DB.
2. Giải nén UPDATE_ONLY.zip; tải nội dung vào đúng thư mục gốc mã nguồn V12.2 trên repository đang được Render sử dụng, ghi đè các file tương ứng và giữ thư mục wiki_long/. Không tạo thư mục lồng mới. Không cần chạy build.py khi dùng HTML đã dựng.
3. Commit: `Upgrade Chronicle Archive V12.3 Winter Edition`.
4. Giữ nguyên Web Service, tên miền, branch, Root Directory, Start Command `python server.py`, ARCHIVE_DATA và các biến môi trường cũ. Nếu chưa tự deploy, chọn Manual Deploy > Deploy latest commit trong Render.
5. Khi Live, kiểm tra https://torejahanta-online.onrender.com/api/health có version 12.3. Mở trang, Ctrl+F5, xem Part 2 chương 47–56 và mục mới nhất. Đăng nhập bằng tài khoản cũ để kiểm tra dữ liệu thực.
6. Nếu lỗi, xem Logs, kiểm tra vị trí file/commit; có thể quay về commit V12.2, nhưng rollback mã nguồn không phục hồi DB bị mất. Dùng bản sao DB an toàn nếu cần.

## Kiểm thử
Chromium với HTML dựng sẵn, API thực trên máy chủ cục bộ và SQLite thử nghiệm đều PASS. Đã kiểm tra giữ tài khoản, phiên, bình luận, đánh giá, avatar, tiến độ, bài xuất bản Admin, điểm đọc không trùng, bảng xếp hạng tự nguyện, từ chối đề cương/chưa đăng nhập/sai Origin; kiểm tra Wiki, số chương, mục chương mới nhất, bìa Part 10, mobile 390px, popup, công tắc Winter, chế độ giảm chuyển động. Chưa triển khai lên Render thật, chưa kiểm chứng lưu tùy chọn qua tải lại hoặc PWA điện thoại thật, chưa kiểm toán bảo mật/tải lớn. Backend là Python HTTP Server thử nghiệm.
