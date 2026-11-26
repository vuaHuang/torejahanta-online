from pathlib import Path
import json
root=Path(__file__).resolve().parent
f=root/'story.json'; parts=json.loads(f.read_text(encoding='utf-8')); p=parts[0]
for n in range(41,51):
    t=(root/f'chapter_{n:03}.txt').read_text(encoding='utf-8').strip()
    assert 2000<=len(t.split())<=5000,(n,len(t.split()))
    p['chapters'][str(n)]={'title':p['chapterPlans'][str(n)]['title'],'text':t,'status':'prose'}
new=[
('Hilda Mare','Nhân vật phụ · Aster','Cựu nhân viên kiểm kê di vật cảng cũ; tự nguyện cung cấp bản sao ghi chép cho nhóm đánh giá. Ch. 41–48.',2),
('Ameda Corin','Nhân vật phụ · Đánh giá độc lập','Chuyên gia lưu trữ ngoài TPO, yêu cầu phân biệt lời khai, dữ kiện và kết luận; không quy lỗi Nori khi chưa có căn cứ. Ch. 41–48.',2),
('Malik Deren','Nhân vật phụ · Hội đồng Aster','Đại diện hội đồng cư dân, điều phối cuộc đối thoại ở cầu Đông. Ch. 41–42.',2),
('Leona Vask','Nhân vật phụ · Vùng bỏ hoang','Đại diện một cộng đồng vùng bỏ hoang; yêu cầu tiếp cận tài liệu và quyền tự quyết, không để TPO hoặc TTO nói thay. Ch. 42–43, 48.',2),
('Teren Moss','Nhân vật nền · Aster','Người từng bảo dưỡng đèn dẫn đường; sở hữu hộp gỗ có hoa văn chưa xác nhận ma lực. Ch. 43.',2),
('Eron Venn','Nhân vật nền · Lịch sử Aster','Người dẫn đường gắn với hồ sơ chiếc đồng hồ cũ của gia đình Venn. Ch. 44.',2),
('Saegusa Renji','Nhân vật phụ · Hội đồng TPO','Đề nghị ưu tiên thông điệp ổn định uy tín TPO, tranh luận với Genba về kết luận chưa đủ chứng cứ. Ch. 46.',2),
('Maera Sol','Nhân vật phụ · Tàu Hương Triều','Thuyền trưởng dẫn đoàn tới Đảo Nhân Ngư; am hiểu phong tục và tôn trọng quy định địa phương. Ch. 49–50.',3),
('Rian Pel','Nhân vật nền · Trạm nổi','Người bán đồ uống, từng làm vận chuyển giữa đảo và lục địa; kể về ảnh hưởng của việc hạn chế đi lại. Ch. 49.',3),
('Kelsa Mir','Nhân vật phụ · Thợ săn độc lập','Dẫn nhóm hợp đồng liên kết Hội Thợ Săn Tự Do, đưa hàng tới hải đảo. Ch. 49.',3),
('Ozu Nall','Nhân vật nền · Thợ săn độc lập','Đồng hành Kelsa; hài hước về truyền thông thợ săn. Ch. 49.',3),
('Pera Sion','Nhân vật nền · Thợ săn độc lập','Đồng hành Kelsa, nhận ra Haruka và hỏi về Aster. Ch. 49.',3),
('Elda','Nhân vật phụ · Dịch thuật','Hành khách am hiểu cách gọi địa danh cổ trong bài ca thủy triều. Ch. 49.',3),
('Salia Mer','Nhân vật phụ · Hội đồng Selvara','Điều phối nhiệm vụ hỗ trợ cư dân và các nhóm nghiên cứu, ưu tiên nhu yếu phẩm ở Nacre. Ch. 50.',3),
('Lume','Nhân vật phụ · Làng Nacre','Điều phối viên phân phối nhu yếu phẩm; yêu cầu thợ săn tôn trọng cách làm việc của làng. Ch. 50.',3),
('Talo','Nhân vật phụ · Làng Nacre','Tình nguyện viên địa phương; đồng hành Yuuto khi hỗ trợ cư dân. Ch. 50.',3),
('Miro','Nhân vật nền · Làng Nacre','Người lưu giữ ký ức gia đình về bài ca thủy triều, sở hữu vật giữ nhịp hình vỏ sò không có ma lực. Ch. 50.',3),
]
for name,role,bio,arc in new:
    if not any(c['name']==name for c in p['characters']):p['characters'].append({'name':name,'role':role,'bio':bio,'arcs':[arc],'origin':'v8-expansion'})
updates={
'Kaiba Setsuna':' Ch. 41–50: gặp Ryuga trên cầu Đông, thừa nhận TPO có sai sót nhưng phản đối việc áp đặt tương lai; đối đầu ma lực tại Aster không phân thắng bại, ưu tiên cư dân; mở hành trình Selvara và nhận ra dấu hiệu Hajime.',
'Sakurai Yuuto':' Ch. 41–50: học chính nghĩa cần chịu kiểm chứng từ Hiro, ghi hai quan điểm của Setsuna và Ryuga, hỗ trợ kết giới hẹp tại Aster, chủ động chọn tiếp tục nhiệm vụ và giúp cư dân Nacre.',
'Sangoro Haruka':' Ch. 41–50: bảo vệ quyền lựa chọn của cư dân và Yuuto; phân biệt báo cáo với phụ lục thất lạc; phối hợp xử lý biến động ma lực Aster; tôn trọng quyền quản lý di sản hải đảo.',
'Kurogane Ryuga':' Ch. 42, 45, 48: đối thoại công khai với Setsuna về quyền lực; hai người chạm trán ma lực không phân thắng bại; trở về vùng bỏ hoang và tiếp tục tìm hiểu tài liệu.',
'Kokawa Hugo':' Ch. 46–47: băn khoăn giữa đồng nghiệp TPO và TTO; xin lỗi Nori vì cách đề nghị giải trình trước đây, nhưng chưa công khai thân phận.',
'Gotoh Genba':' Ch. 41, 46: thành lập nhóm đánh giá độc lập và bảo vệ quyền nêu thiếu sót của tổ chức trước hội đồng.',
'Kasayuki Hiro':' Ch. 41–50: giải thích chính nghĩa cần chịu kiểm chứng; hỗ trợ Genba, tôn trọng quyền lựa chọn của Yuuto và xác nhận nhiệm vụ phối hợp tại Đảo Nhân Ngư.',
'Neris':' Ch. 48–50: gửi lời cầu viện từ Đảo Nhân Ngư; đón đoàn tại Selvara và giới thiệu truyền thuyết Trái Tim Thủy Triều chưa được xác minh.',
'Kanda Jirō':' Ch. 44, 48: từ chối bán đồng hồ liên quan gia đình Venn, đồng ý lưu giữ trung lập và cung cấp tài liệu. Chưa xác định vị trí chiếc phù hiệu.',
'Mion':' Ch. 46: công bố lời chứng về biến động Aster, không biến cuộc chạm trán thành kết quả thắng thua.',
'Hoshino Maki':' Ch. 46–47: ghi nhận thêm tệp không tìm thấy; không kết luận nguyên nhân, bảo vệ Nori khỏi suy diễn.',
'Shusan Zukan':' Ch. 44, 48: mượn mảnh di vật có điều kiện nghiên cứu, trở về vùng bỏ hoang; chưa xác minh cơ chế ánh vọng.',
'Okobane Bando':' Ch. 42–43: bảo vệ quyền đồng ý của các cộng đồng trong thỏa thuận mực bạc; cùng Ryuga rời Aster sau biến động.',
}
for c in p['characters']:
    v=updates.get(c['name']);
    if v and v.strip() not in c['bio']:c['bio']+=v
for arc in (2,3):
    p['arcs'][arc]['support']=list(dict.fromkeys(p['arcs'][arc]['support']+[n for n,_,_,a in new if a==arc]))
add=' V8 ch. 41–50: Genba lập nhóm đánh giá độc lập, Hiro nhắc Yuuto chính nghĩa cần chịu kiểm chứng. Ch. 42 Setsuna và Ryuga gặp công khai ở cầu Đông Aster, bất đồng về quyền định đoạt báu vật. Ch. 43 Haruka giúp cư dân giữ quyền lựa chọn, báo cáo cũ trích phụ lục thất lạc được tìm thấy nhưng chưa giải mã ký hiệu. Ch. 44 Kanda từ chối bán đồng hồ nhà Venn; Shigure giải trình chưa đủ; Zukan mượn di vật nghiên cứu theo điều kiện. Ch. 45 biến động ánh vọng dưới mưa, Setsuna và Ryuga đối đầu ma lực không phân thắng bại; Yuuto bảo hộ phạm vi hẹp. Ch. 46 Mion công bố lời chứng, Genba giải trình, Maki nhận ra tệp tham chiếu không tìm thấy. Ch. 47 Hugo xin lỗi Nori về cách tập trung nghi ngờ nhưng vẫn giữ bí mật; Yuuto chọn tiếp tục nhiệm vụ. Ch. 48 kết arc TTO, bàn giao việc Aster, Neris cầu viện từ Đảo Nhân Ngư. Ch. 49 tàu Hương Triều, nhóm Kelsa liên kết Hội Thợ Săn Tự Do, Setsuna nhận ra biểu tượng Hajime. Ch. 50 Selvara, Nacre thiếu nước ngọt, đoàn giúp cư dân và nghe truyền thuyết Trái Tim Thủy Triều. Cuối ch. 50 Setsuna nhận ra giọng đàn anh tại quán ăn; cuộc tái ngộ đầy đủ ở ch. 51. Giữ bí ẩn nguồn ký hiệu và phụ lục; chưa xác định nguyên nhân biến động nước.'
if ' V8 ch. 41–50:' not in p['continuity']:p['continuity']+=add
f.write_text(json.dumps(parts,ensure_ascii=False,indent=2),encoding='utf-8')
for start,end in [(41,50),(1,50)]:
    rows=[]
    for n in range(start,end+1):
        c=p['opening'] if n==1 else p['chapters'][str(n)];rows.append(f'CHƯƠNG {n:02d} — {c["title"].upper()}\n\n{c["text"]}')
    (root.parent/f'Torejahanta_Part1_Chuong_{start:02}_{end:02}.txt').write_text('\n\n'.join(rows)+'\n',encoding='utf-8')
print('Số chữ:',[(n,len(p['chapters'][str(n)]['text'].split())) for n in range(41,51)],'Nhân vật:',len(p['characters']),sum(len(q['characters']) for q in parts))
