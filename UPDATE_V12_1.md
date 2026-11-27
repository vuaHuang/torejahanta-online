# Chronicle Archive V12.1 — Beyond the Winter Sky

## Nội dung
- 10 chương mới Part 2 từ 27–36, tổng 30,532 chữ theo khoảng trắng. Giữ nguyên toàn bộ 139 chương Part 1 và 26 chương Part 2 từ V12.0.
- Bìa Part 9 Hize Yuuma, giữ nguyên tỷ lệ dọc, nhúng trong HTML. Giữ bìa Part 1–8, poster chính và Wiki.
- Giữ Christmas Edition, tuyết rơi, popup chúc mừng, tùy chọn tắt chủ đề và giảm chuyển động. Cập nhật thanh Big Update và phiên bản cache PWA.
- Part 2 có 36/189 chương (116.826 chữ); 77 hồ sơ nhân vật, thêm 21. Wiki 638 mục, 62 bài trên 1.000 chữ (thêm Hize Yuuma và Sena Kajuran); 576 hồ sơ ngắn chưa mở rộng đủ. Không thay đổi schema SQLite.

## Số chữ văn xuôi
| Chương | Tiêu đề | Chữ |
|---:|---|---:|
| 27 | Người đưa thư không biết đường | 3,115 |
| 28 | Thung lũng có hai mùa | 3,082 |
| 29 | Một từ không có trong từ điển | 3,037 |
| 30 | Người mang về một lời đồn | 3,053 |
| 31 | Hồ sơ không có người nhận | 3,042 |
| 32 | Người đã rời khỏi Ordel | 3,021 |
| 33 | Tiếng chuông dưới bờ vực | 3,030 |
| 34 | Những người nhìn xuống bầu trời | 3,048 |
| 35 | Trạm quan sát trên cao nguyên | 3,039 |
| 36 | Tên của người bên kia | 3,065 |

## Cập nhật GitHub + Render từ V12.0
1. Sao lưu SQLite máy chủ và xuất dữ liệu trình duyệt riêng. Nếu SQLite nằm trên ổ tạm Render Free, redeploy có thể làm mất tài khoản và bình luận; không deploy nếu cần giữ chúng nhưng chưa có bản sao an toàn.
2. Giải nén `Torejahanta_V12_1_UPDATE_ONLY.zip`. Upload các file vào đúng thư mục của repository V12.0; giữ `wiki_long/` đúng vị trí. Không upload DB, mật khẩu, .env, bản sao riêng. Nếu đang ở bản thấp hơn V12.0, dùng mã nguồn đầy đủ sau khi sao lưu và kiểm tra tương thích.
3. Commit `Upgrade Chronicle Archive V12.1`. Giữ Web Service, branch, root directory, Build Command `python --version`, Start Command `python server.py`, Health Check Path `/api/health`.
4. Giữ nguyên ARCHIVE_DATA, ARCHIVE_ADMIN_NAME, ARCHIVE_ADMIN_PASSWORD, ARCHIVE_HOST, ARCHIVE_SECURE_COOKIE, ARCHIVE_ORIGIN và ổ đĩa hiện tại. ARCHIVE_ORIGIN khớp đúng tên miền HTTPS, không dấu / cuối.
5. Nếu không tự triển khai, chọn Manual Deploy → Deploy latest commit. Khi Live, xem https://torejahanta-online.onrender.com/api/health có version 12.1 và database ready.
6. Ctrl+F5; kiểm tra chương 27–36 Part 2, Part 9, Wiki và thông báo Noel. Đăng nhập tài khoản cũ. Nếu Admin đã xuất bản riêng chương tương ứng, bản đó có thể được ưu tiên; không xóa khi chưa sao lưu.
7. Nếu lỗi, xem Logs và rollback code. Rollback không tự phục hồi SQLite mất trên ổ tạm.

## Đọc offline và kiểm thử
Mở `index.html` hoặc HTML độc lập bằng Chrome/Edge. Cài đặt → Chủ đề Giáng sinh / Hiệu ứng tuyết rơi. API online cần máy chủ.
Đã kiểm tra bằng Chromium: 139 chương Part 1 (405.646 chữ), 36 chương Part 2 (116.826 chữ), ảnh Part 9, 62 bài Wiki, popup, tuyết, giảm chuyển động, bố cục 390px. Kiểm thử API SQLite V12.0 → V12.1 giữ tài khoản, phiên, avatar, điểm, bình luận, đánh giá, bản xuất bản; xác nhận +10 điểm mỗi chương mới, không cộng trùng (thử lại 27 và 36), từ chối đề cương và Origin sai. Kiểm thử API và giao diện tách riêng. Chưa triển khai lên Render thực tế; chưa kiểm chứng reload cài đặt, PWA trên điện thoại thật, tải lớn hoặc kiểm toán bảo mật toàn diện.
