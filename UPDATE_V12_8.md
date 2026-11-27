# Chronicle Archive V12.8 — Winter Edition: Journey to Kajuran

Nâng cấp từ V12.7. Part 2 thêm 10 chương 97–106, tổng 31.478 chữ phần văn xuôi (không tính tiêu đề, đếm theo khoảng trắng JavaScript). Part 1 giữ nguyên 139/139 chương, 405.646 chữ; Part 2 đạt 106/189 chương, 335.196 chữ; tổng hai Part 740.842 chữ. Arc 5 đạt 15/24 chương (92–106). Jinsoku Raijin tái hiện ch.104, Raido vẫn điều khiển và tự kết thúc; chưa hoàn toàn làm chủ, Phase 3–4 chưa xuất hiện. Đoàn Hiro thăm Kajuran, khảo sát Ashel, trở về Neralis; Larkan đưa ra yêu cầu nghiên cứu mới, TPO chưa chấp thuận. Thêm 7 hồ sơ nhân vật Part 2 và 4 mục địa danh/hệ thống/sự kiện mới; mở rộng Ashel và thành phố nổi Kajuran thành bài chuyên sâu. Wiki 711 mục (82 bài trên 1.000 chữ, 629 hồ sơ ngắn). Sửa thanh thông báo và trang tài khoản/quản trị còn ghi V12.6; nút đọc đợt chương mới tính tự động từ 10 chương mới nhất. 10 bìa, Winter Edition, tùy chọn hiệu ứng và hệ thống tài khoản giữ nguyên. Cập nhật cache PWA; không đổi schema SQLite.

## Cập nhật GitHub / Render
1. Sao lưu SQLite trên máy chủ đang chạy. Kiểm tra ARCHIVE_DATA và dùng backup_db.py nếu có quyền phù hợp. Không đưa DB, bản sao DB, mật khẩu hoặc thông tin tài khoản lên GitHub. Render Free có nguy cơ mất SQLite nếu dùng bộ nhớ tạm; chưa redeploy nếu chưa có bản sao an toàn. File tiến độ trình duyệt không thay thế DB.
2. Giải nén Torejahanta_V12_8_UPDATE_ONLY.zip, chép nội dung vào đúng thư mục gốc repository đang chạy V12.7. Ghi đè các file trùng tên, giữ cấu trúc wiki_long/ và không tạo thư mục V12.8 lồng thêm. index.html đã được build; không cần chạy build.py khi deploy gói dựng sẵn. Nếu phiên bản hiện tại cũ hơn V12.7, dùng gói mã nguồn đầy đủ, sao lưu DB và kiểm tra các thay đổi riêng trước khi ghi đè.
3. Commit: `Upgrade Chronicle Archive V12.8 Journey to Kajuran`.
4. Giữ nguyên Web Service, tên miền, branch, Root Directory, Start Command `python server.py`, ARCHIVE_DATA và biến môi trường hiện tại. Nếu chưa tự động deploy, chọn Manual Deploy > Deploy latest commit.
5. Khi Live, mở https://torejahanta-online.onrender.com/api/health, kiểm tra version 12.8. Mở website, Ctrl+F5; kiểm tra Part 2 ch.97–106, nút đọc từ ch.97, Wiki, đăng nhập cũ, avatar, bình luận và xác nhận đọc. +10 điểm một lần cho mỗi chương, không cộng trùng; BXH tự nguyện. Nếu quản trị viên từng phát hành văn xuôi riêng cho cùng số chương, ấn bản đó có ưu tiên hơn dữ liệu tích hợp; xem lại trong trang quản trị.
6. Nếu lỗi, xem Logs, xác nhận commit và đường dẫn file. Có thể rollback về commit V12.7. Rollback mã nguồn không phục hồi DB đã mất; phải dùng bản sao lưu nếu cần.

## Kiểm thử và giới hạn
Chromium HTML dựng sẵn: 139 chương Part 1, 106 chương Part 2 đạt chuẩn tương ứng; 82 bài Wiki chuyên sâu, mục chương mới và liên kết ch.97, thanh thông báo đúng phiên bản, popup, bìa Part 10, bố cục 390px, công tắc Winter/tuyết và reduced motion PASS. Đối chiếu dữ liệu với gói V12.7: toàn bộ chương 1–96 Part 2, toàn bộ Part 1 và Part 3–10, 10 bìa không đổi. API cục bộ với SQLite thử nghiệm: giữ tài khoản, phiên, bình luận, đánh giá, tiến độ, bài đăng Admin, avatar, quyền công khai BXH; điểm không cộng trùng; từ chối đề cương, sai Origin và chưa đăng nhập. Chưa triển khai Render thật, chưa kiểm thử tích hợp giao diện online toàn diện, lưu tùy chọn sau reload, cài PWA trên thiết bị thật, tải lớn hoặc kiểm toán bảo mật. Backend Python HTTP Server vẫn là bản thử nghiệm.

## Chương mới

| Chương | Tiêu đề | Chữ văn xuôi |
|---:|---|---:|
| 97 | Lời mời đi qua các vì sao | 3,191 |
| 98 | Một bầu trời không có bản đồ | 3,153 |
| 99 | Khu vườn đã đi qua mùa mưa | 3,103 |
| 100 | Chiếc ghế của người đứng đầu | 3,176 |
| 101 | Người giữ cây cầu của Ashel | 3,170 |
| 102 | Những viên đá không biết nói dối | 3,234 |
| 103 | Kho lưu trữ không có bóng người | 3,163 |
| 104 | Tia sét chạy giữa hai mái vòm | 3,014 |
| 105 | Khi ánh hào quang trở thành mệnh lệnh | 3,058 |
| 106 | Hai bầu trời và một con đường về | 3,216 |
