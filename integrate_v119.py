from pathlib import Path
import json
root=Path(__file__).resolve().parent
s=json.loads((root/'story.json').read_text())
old=json.loads((root.parent/'v11_8/story.json').read_text())
assert s[0]==old[0] and all(s[1]['chapters'][str(n)]==old[1]['chapters'][str(n)] for n in range(1,17))
titles=['Sau cuộc giao hội','Tạm biệt Arvenza','Bài học không có thứ hạng','Một bàn mười hai người','Tên của những vì sao','Ngày hội thế hệ mới','Tín hiệu từ phương bắc','Hai thợ săn trở lại','Những dấu sáng trên bản đồ','Người đứng bên kia bầu trời']
for n,title in enumerate(titles,17):
 t=(root/f'part2_chapter_{n:03}.txt').read_text().strip();count=len(t.split());assert 3000<=count<=5000,(n,count);s[1]['chapters'][str(n)]={'title':title,'text':t};print(n,title,count)
new=[('Belan','Nhân vật nền · Arvenza','Thợ sửa đồng hồ, cung cấp lời chứng về hiện tượng chạy ngược và lịch sử các kỷ vật. Ch.17.',0),('Alva','Nhân vật nền · Arvenza','Chủ cửa hàng chén đĩa, cung cấp lời kể về những người thu mua đồ có ký hiệu vòng tròn. Ch.18.',0),('Riko Hase','Nhân vật phụ · TPO','Kỹ thuật viên tiếp nhận tài liệu Arvenza, phối hợp Garou và Ema. Ch.18.',0),('Miu','Nhân vật nền · Học viện','Học viên thích lập bản đồ, được Raido giới thiệu tới Kenzan. Ch.22.',0),('Kei','Nhân vật nền · Học viện','Học viên đặt câu hỏi về cách xác minh phát hiện trong ngày hội. Ch.22.',0),('Natsuki Fuyuno','Nhân vật phụ · Elnor','Nhân viên trạm quan sát phía bắc, đồng nghiệp khảo sát của Daichi; ghi nhận dị tượng. Ch.21–26.',1),('Tera','Nhân vật nền · Elnor','Chủ quán ăn ven bến; cung cấp lời kể về khách tìm hiện vật. Ch.23–26.',1),('Adela Voss','Nhân vật phụ · Elnor','Phụ trách nhà lưu dấu thủy triều và bảo tồn, làm việc với Kana, Bando và đội Hiro. Ch.24–26.',1),('Loris','Nhân vật nền · Elnor','Chủ cửa hàng đồ cũ, cung cấp quảng cáo liên quan tới thương hội. Ch.25.',1),('Neria','Nhân vật nền · Elnor','Chủ nhân hiện vật ba đường cong; đồng ý khảo sát có giới hạn. Ch.25–26.',1),('Orelan','Nhân vật nền · Elnor','Thủy thủ cao tuổi, kể về hiện tượng đường chân trời có hai lớp. Ch.26.',1),('Maho Iseri','Nhân vật phụ · TPO','Điều phối trao đổi dữ liệu giữa các trạm quan sát. Ch.25–26.',1)]
for name,role,bio,arc in new:
 if not any(c['name']==name for c in s[1]['characters']):s[1]['characters'].append(dict(name=name,role=role,bio=bio,arcs=[arc],origin='expansion'))
for a,names in [(0,['Isshou Kenzan','Sangoro Daichi','Riko Hase','Miu','Kei']),(1,['Natsuki Fuyuno','Adela Voss','Maho Iseri','Orelan','Kenzan','Tera'])]:
 s[1]['arcs'][a]['support']=list(dict.fromkeys(s[1]['arcs'][a]['support']+[('Isshou Kenzan' if x=='Kenzan' else x) for x in names]))
s[1]['continuity']+=' V11.9: ch.17–22 khép Arvenza, đánh giá nhiệm vụ và ngày hội học viện; 12 Siêu Tân Tinh gặp lại, Kenzan và Daichi đối chiếu các bản ghi phía bắc. Ch.23–26 mở arc Tín hiệu ngoài hành tinh tại Elnor, Kana/Bando trở lại theo thỏa thuận bảo tồn. Faust xuất hiện ở góc nhìn Kajuran ch.26; các nhân vật tại Elnor chưa biết tên cô. Chưa có đối đầu trực tiếp với Larkan hoặc Cross, chưa có Phase.'
assert s[0]==old[0] and s[2:]==old[2:] and all(s[1]['chapters'][str(n)]==old[1]['chapters'][str(n)] for n in range(1,17))
(root/'story.json').write_text(json.dumps(s,ensure_ascii=False,indent=2))
for start,end,label in [(17,26,'17_26'),(1,26,'01_26')]:
 t='TOREJĀHANTĀ NO NIKKI — PART 2: HOSHI NO SHINRYAKUSHA\nV11.9 · Otosumi Akaishi\n\n'
 for n in range(start,end+1):
  c=s[1]['chapters'][str(n)];t+=f"CHƯƠNG {n:03d} — {c['title']}\n\n{c['text']}\n\n{'='*48}\n\n"
 (root.parent/f'Torejahanta_Part2_Chuong_{label}_V11_9.txt').write_text(t)
print('Part2:',sum(len(c['text'].split()) for c in s[1]['chapters'].values()),'new:',sum(len(s[1]['chapters'][str(n)]['text'].split()) for n in range(17,27)))
