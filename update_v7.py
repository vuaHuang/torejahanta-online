from pathlib import Path
import json,unicodedata
root=Path(__file__).resolve().parent
f=root/'story.json'; parts=json.loads(f.read_text(encoding='utf-8')); p=parts[0]
for n in range(31,41):
    t=unicodedata.normalize('NFC',(root/f'chapter_{n:03}.txt').read_text(encoding='utf-8').strip()); assert 2000<=len(t.split())<=5000,(n,len(t.split()))
    p['chapters'][str(n)]={'title':p['chapterPlans'][str(n)]['title'],'text':t,'status':'prose'}
new=[
('Orha','Nhân vật phụ · TTO','Thư ký cuộc họp TTO, từng phân loại tài liệu tại một thị trấn; ghi nguyên ý kiến phản đối và giữ biên bản. Ch. 31–32, 39.'),
('Merek','Nhân vật nền · Khu vực bỏ hoang','Thợ sửa đồng hồ ở cộng đồng cư dân, góp phần xây dựng đời sống thường ngày. Ch. 31–32.'),
('Fujita Nozomi','Nhân vật phụ · TPO','Nhân viên mới phòng quản lý số bốn; phát hiện sai lệch hồ sơ cùng Maki, được Hiro khuyến khích đặt câu hỏi. Ch. 33, 40.'),
('Shiba Aoi','Nhân vật phụ · Truyền thông TPO','Điều phối họp báo, giúp Yuuto bảo vệ quyền riêng tư và công bố bản báo cáo đầy đủ. Ch. 34.'),
('Toma Kei','Nhân vật nền · Báo chí','Phóng viên quan tâm xếp hạng người sở hữu báu vật; đại diện góc nhìn truyền thông danh tiếng. Ch. 34.'),
('Endō Ritsu','Nhân vật phụ · TPO','Nhân viên quản lý hồ sơ thương mại, phối hợp đoàn thợ săn với chi nhánh Aster. Ch. 35–40.'),
('Lâm Serin','Nhân vật phụ · TPO Aster','Trưởng nhóm bảo tồn tại Aster; tổ chức tiếp nhận yêu cầu về di vật và xử lý biến động ma lực tại gallery. Ch. 36–40.'),
('Milo Venn','Nhân vật nền · TPO Aster','Nhân viên giới thiệu mô hình cảng cũ và lịch sử phát triển đô thị. Ch. 36.'),
('Lina','Nhân vật nền · Cư dân Aster','Cô bé làm thuyền giấy, giúp Yuuto hiểu giá trị phi thương mại của di vật gia đình. Ch. 36, 40.'),
('Elara Venn','Nhân vật phụ · Cư dân Aster','Mẹ Lina, tìm lại thông tin về phù hiệu cổ được cho mượn trưng bày. Đồng ý chia sẻ lời kể nhưng bảo vệ thông tin của con. Ch. 36, 40.'),
('Celia Dorn','Nhân vật phụ · Aurelia Gallery','Quản lý gallery, bổ sung mô tả nguồn gốc và tạm dừng chương trình khi có biến động. Ch. 36–40.'),
('Hana Saitō','Nhân vật phụ · Phòng khám cộng đồng','Bác sĩ phụ trách phòng khám ven cảng, yêu cầu Zukan phân biệt nghiên cứu và lời hứa; bảo vệ quyền của cư dân. Ch. 37, 39.'),
('Aven Sol','Nhân vật nền · Bảo tồn','Ghi nhận hiện tượng ánh sáng của mẫu đá tại phòng khám cùng Hana và Zukan. Ch. 37.'),
('Nalia Kress','Nhân vật phụ · Nghiên cứu','Cựu nhà nghiên cứu ánh vọng ma lực; cho phép Zukan đọc tài liệu công khai và tham gia dự thảo trao đổi. Ch. 37–39.'),
('Dario Pellan','Nhân vật nền · Nghệ nhân Aster','Kể lịch sử chiếc đèn gia đình tại gallery, cung cấp lời chứng về di sản phi ma lực. Ch. 38, 40.'),
('Iria','Nhân vật nền · Aurelia Gallery','Nhân viên thông tin được Yuuto và Kotoha hỗ trợ khi buổi trưng bày gián đoạn. Ch. 38.'),
('Soren Bale','Nhân vật phụ · Nhóm lưu giữ Aster','Đại diện nhóm giữ tài liệu, yêu cầu thỏa thuận nghiên cứu có phạm vi rõ ràng. Ch. 39.'),
('Sada Morio','Nhân vật nền · Báo chí','Biên tập viên của Mion, đồng ý công bố các dữ kiện đã xác minh. Ch. 40.'),
('Takeda Nori','Nhân vật phụ · TPO','Nhân viên lưu trữ từng tham gia chuyển đổi danh mục; bị Hugo hướng sự chú ý sang, chưa có căn cứ sai phạm. Ch. 40.'),
('Eda','Nhân vật nền · Tuyến Shigure','Người phụ trách liên lạc của Shigure, chuyển phản hồi từ nhà sưu tập sau bài điều tra. Ch. 40.')]
for name,role,bio in new:
    if not any(c['name']==name for c in p['characters']):p['characters'].append({'name':name,'role':role,'bio':bio,'arcs':[2],'origin':'v7-expansion'})
updates={
'Kurogane Ryuga':' Ch. 31–32: tập hợp bảy thành viên TTO, nêu lý tưởng thay đổi trật tự báu vật; ch. 39 chấp nhận dự thảo hợp tác có điều kiện, chưa ký chính thức.',
'Mizuko Kana':' Ch. 31–32, 39: trung thành với Ryuga, tranh luận với Bando về thủ tục; yêu cầu ghi nhận nguồn tài liệu từ vùng bỏ hoang.',
'Okobane Bando':' Ch. 31–32, 39: đòi hỏi trách nhiệm với cư dân và quyền đồng ý của người lưu giữ di vật, đề nghị giới hạn hợp tác nghiên cứu.',
'Shusan Zukan':' Ch. 37–39: quan sát mẫu ma lực hư cấu cùng Hana, phát hiện tài liệu ánh vọng qua Nalia; chưa kết luận mối liên hệ với ký hiệu.',
'Samehada Yujiro':' Ch. 32: bộc lộ mong muốn được đối xử bình thường, nhận nhiệm vụ hỗ trợ sửa nhà cho cư dân.',
'Kokawa Hugo':' Ch. 32–33: xuất hiện trong cuộc họp TTO rồi làm việc tại phòng quản lý TPO. Ch. 40: cố hướng chú ý sang Nori; Maki vẫn đề nghị kiểm tra độc lập.',
'Datt Rita':' Ch. 32: đề cao quyền lựa chọn cuộc đời, yêu cầu được rời tổ chức nếu không còn đồng ý với lý tưởng.',
'Kotetsu Kaminari':' Ch. 31–32: báo cáo mảnh ký hiệu với Ryuga. Ch. 38: gây gián đoạn trưng bày Aster bằng Mèo Lửa; ký hiệu vòng tròn đứt tái xuất, chưa rõ nguồn gốc.',
'Hoshino Maki':' Ch. 33, 40: phát hiện hai ngày lưu hồ sơ khác nhau, giữ nguyên bản gốc và đề nghị đánh giá độc lập; không vội quy lỗi Nori.',
'Kanda Jirō':' Ch. 35: trở lại cung cấp lời khai về môi giới Shigure, muốn cập nhật hồ sơ di vật đã bán nhưng chưa giải quyết xong hậu quả.',
'Mion':' Ch. 34–40: đặt câu hỏi về quyền sở hữu di sản, điều tra Aster và công bố bài Người mua phép màu và những người bị bỏ lại; chưa khẳng định Shigure thuộc TTO.',
'Shigure':' Ch. 35–40: xuất hiện trong tài liệu thương mại như bí danh môi giới; đọc bài điều tra của Mion và lo ngại các yêu cầu xác minh. Trách nhiệm cụ thể chưa kết luận.',
'Sakurai Yuuto':' Ch. 31–40: trải nghiệm sức ép truyền thông, học quyền từ chối trình diễn và tìm hiểu hậu quả thương mại hóa di vật qua gia đình Lina.',
'Sangoro Haruka':' Ch. 33–40: bảo vệ quyền riêng tư Yuuto, xác minh lời khai và hồ sơ Aster, ghi nhận ký hiệu tại gallery nhưng chưa suy diễn nguyên nhân.',
'Ayami Kotoha':' Ch. 38: trở lại đoàn tại Aster, nhận diện Kaminari và hỗ trợ cư dân khi buổi trưng bày bị gián đoạn.'}
for c in p['characters']:
    v=updates.get(c['name'])
    if v and v.strip() not in c['bio']:c['bio']+=v
p['arcs'][2]['support']=list(dict.fromkeys(p['arcs'][2]['support']+['Orha','Fujita Nozomi','Endō Ritsu','Lâm Serin','Mion','Celia Dorn','Hana Saitō','Nalia Kress','Takeda Nori']))
add=' V7 ch. 31–40: ch. 31–32 Ryuga xuất hiện, bảy thành viên TTO nêu lý tưởng riêng; Hugo có mặt từ xa. Ch. 33 Maki và Nozomi phát hiện ngày lưu hồ sơ Aster sai lệch, Hiro yêu cầu xác minh độc lập. Ch. 34 hội đồng báo chí, Haruka bảo vệ quyền riêng tư của Yuuto; Mion nêu câu hỏi về thị trường cổ vật. Ch. 35 Kanda cung cấp lời khai, Ren hỗ trợ xác minh. Ch. 36 đoàn tới Aster, gặp Elara và Lina, phù hiệu gia đình chưa tìm lại. Ch. 37 Zukan làm việc với Hana, nghiên cứu mẫu ánh sáng hư cấu; gặp Nalia sau đó. Ch. 38 Kaminari gây biến động ánh sáng tại Aurelia Gallery, đội bảo vệ khách, ký hiệu vòng tròn đứt xuất hiện chưa rõ nguyên nhân. Ch. 39 Bando, Kana và Zukan đề xuất hợp tác với Nalia và Soren, Ryuga đồng ý điều kiện; dự thảo chưa ký chính thức. Ch. 40 Mion công bố bài điều tra, Shigure đọc bài; Hugo đề nghị tập trung vào Nori, Maki ghi nhận Nori chưa có lỗi xác định và yêu cầu đánh giá độc lập. Kết thúc ch. 40: đoàn còn ở Aster; chưa đối đầu Ryuga trực tiếp, chưa giải mã vòng tròn đứt; giữ nguyên đề cương ch. 41–48.'
if ' V7 ch. 31–40:' not in p['continuity']:p['continuity']+=add
f.write_text(json.dumps(parts,ensure_ascii=False,indent=2),encoding='utf-8')
for start,end in [(31,40),(1,40)]:
    rows=[]
    for n in range(start,end+1):
        c=p['opening'] if n==1 else p['chapters'][str(n)];rows.append(f'CHƯƠNG {n:02d} — {c["title"].upper()}\n\n{c["text"]}')
    (root.parent/f'Torejahanta_Part1_Chuong_{start:02}_{end:02}.txt').write_text('\n\n'.join(rows)+'\n',encoding='utf-8')
counts=[len((p['opening'] if n==1 else p['chapters'][str(n)])['text'].split()) for n in range(1,41)]
print('Counts:',counts,'new:',sum(counts[30:]),'total:',sum(counts),'characters:',len(p['characters']),sum(len(q['characters']) for q in parts))
