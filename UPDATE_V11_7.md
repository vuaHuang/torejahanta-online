# Cập nhật Chronicle Archive V11.7 — The New Generation

## Nội dung
- Part 1 hoàn thành 139/139 chương. Chương 136–139 dài lần lượt 3.055, 3.041, 3.000 và 3.045 chữ.
- Part 2 mở đầu 6/189 chương, lần lượt 3.044, 3.023, 3.027, 3.045, 3.032, 3.018 chữ.
- Tổng 30.330 chữ văn xuôi mới. Giữ nguyên chương 1–135 của Part 1. Chương 139 xác nhận Setsuna qua đời tuổi 69; Part 2 diễn ra năm năm sau đại thảm họa, không phải năm năm sau khi ông qua đời.
- Bìa Part 5 dùng ảnh Daisuke Dante do người dùng cung cấp; ảnh nhúng vào HTML. Giữ bìa Part 1–4 và Wiki.
- 589 mục Wiki, 54 bài chuyên sâu trên 1.000 chữ. 535 mục còn ngắn. Thêm 6 hồ sơ nhân vật và địa danh Arvenza. Cập nhật bài Daisuke Dante, Siêu Tân Tinh và hồ sơ liên quan.
- Mục lục Part 1 có nhãn hoàn thành, hiển thị số chương đạt độ dài. Các tính năng tài khoản, avatar, dấu tích Admin, bình luận, bảng điểm tự nguyện giữ nguyên.

## Cập nhật trên GitHub và Render
1. Sao lưu cơ sở dữ liệu SQLite tại đường dẫn ARCHIVE_DATA trước khi redeploy; không đưa cơ sở dữ liệu hoặc mật khẩu lên GitHub. Render dùng lưu trữ tạm có thể mất dữ liệu khi khởi động lại. Gói cập nhật không thể khôi phục dữ liệu đã mất.
2. Tải Torejahanta_V11_7_UPDATE_ONLY.zip, giải nén. Tải toàn bộ file trong gói lên repository V11.6 hiện tại, đúng vị trí, giữ thư mục wiki_long/. Nếu dùng phiên bản cũ hơn V11.6, dùng gói đầy đủ thay vì patch.
3. Commit `Upgrade Chronicle Archive V11.7`.
4. Giữ nguyên Render Web Service, branch, root directory, Start Command `python server.py`, ARCHIVE_DATA và biến môi trường khác. ARCHIVE_ORIGIN phải đúng origin HTTPS thực tế, không kèm đường dẫn.
5. Nếu chưa tự deploy, chọn Manual Deploy → Deploy latest commit. Sau khi Live, kiểm tra `/api/health` trả version 11.7; Ctrl+F5 tải lại trang. Kiểm tra tài khoản cũ, Part 1 ch.139, nút sang Part 2 và bìa Part 5.
6. Nếu đã xuất bản chương qua Admin, bản đăng trong SQLite có thể được ưu tiên hơn nội dung đóng gói. Không xóa dữ liệu để ép hiển thị; kiểm tra bản đã đăng trước.

## Kiểm thử và giới hạn
Đã kiểm tra API thực trên server cục bộ, nâng cấp SQLite V11.6 → V11.7: giữ tài khoản, phiên, avatar, điểm, bình luận, đánh giá, tiến độ và bản đăng. Chương 139 Part 1 và chương 6 Part 2 đủ điều kiện cộng điểm một lần; đề cương Part 2 chương 7 không được tính. Chromium chạy HTML offline xác nhận độ dài, điều hướng ch.139 → Part 2 ch.1, bìa Part 5, 54 bài Wiki và bố cục 390px. Chưa triển khai trên Render thực tế, chưa kiểm toán bảo mật toàn diện hoặc kiểm thử tích hợp UI online. Giữ cơ sở dữ liệu hiện có để bảo toàn dữ liệu. Các chương còn thiếu của Part 2–10 vẫn là đề cương hoặc bản mở đầu ngắn.
