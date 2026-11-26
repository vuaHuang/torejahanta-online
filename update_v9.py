from pathlib import Path
import json
root=Path(__file__).resolve().parent
f=root/'story.json'; parts=json.loads(f.read_text(encoding='utf-8')); p=parts[0]
for n in range(51,61):
    t=(root/f'chapter_{n:03}.txt').read_text(encoding='utf-8').strip()
    assert 2000<=len(t.split())<=5000,(n,len(t.split()))
    p['chapters'][str(n)]={'title':p['chapterPlans'][str(n)]['title'],'text':t,'status':'prose'}
new=[
('Beren','Nhân vật nền · Selvara','Chủ quán ăn ở Selvara, chứng kiến cuộc tái ngộ Setsuna và Hajime. Giữ bảy đồng bạc Hajime gửi trả; làm bánh theo công thức người thân trong lễ tưởng niệm. Ch. 51–59.'),
('Darel','Nhân vật phụ · Selvara','Người lái thuyền địa phương, ghi nhật ký những ngày thuyền không thể ra biển; phối hợp điều phối và giúp đối chiếu các dị tượng. Ch. 51–60.'),
('Ressa','Nhân vật nền · Selvara','Nhân viên kiểm kê và tiếp nhận tư liệu; giúp lưu biên bản, bàn giao hàng và thông tin các chuyến hỗ trợ. Ch. 51–60.'),
('Maurel Dast','Phản diện nền · Quỹ hàng hải','Đại diện quỹ nghiên cứu thuê Hội Thợ Săn Tự Do tìm Trái Tim Thủy Triều. Muốn ưu tiên quyền tiếp nhận hiện vật nhưng không làm rõ quyền từ chối của cư dân. Ch. 51–59. Chưa xác minh danh tính toàn bộ bên tài trợ hay liên hệ TTO.'),
('Orelle','Nhân vật phụ · Selvara','Người gìn giữ tư liệu vỏ sò; bảo vệ quyền tiếp cận và tình trạng các bản lưu âm vang. Ch. 52–60.'),
('Eiren','Nhân vật phụ · Selvara','Người chăm sóc nhà lưu niệm mũi bắc; đại diện cộng đồng trong họp và điều phối lễ tưởng niệm. Ch. 52–59.'),
('Orina','Nhân vật phụ · Serein','Đại diện nhà sinh hoạt chung ở làng Serein, phân công phân phối nhu yếu phẩm và hỗ trợ gia đình người đi biển. Ch. 53–54.'),
('Vela','Nhân vật nền · Serein','Người giữ giống rong phát sáng, bà của Pio. Chia sẻ ghi chép thu hoạch; muốn người dân trở lại công việc bình thường. Ch. 53, 57, 60.'),
('Pio','Nhân vật nền · Serein','Cháu Vela, mơ mở cửa hàng đèn rong. Gặp Yuuto và học gấp thuyền giấy; tham gia lễ tưởng niệm. Ch. 53, 57, 60.'),
('Aven Pell','Nhân vật phụ · Serein','Người phụ trách bến Serein, tiếp nhận báo cáo và phối hợp hỗ trợ người đi biển. Ch. 54, 60. Khác với Aven Sol ở Aster.'),
('Nalo','Nhân vật nền · Selvara','Cậu bé đi biển cùng mẹ, từng bán móc khóa hình cá cho Hajime. Được đoàn hỗ trợ đưa trở về trong dị tượng phản chiếu. Ch. 54, 57.'),
('Laris','Nhân vật nền · Selvara','Hành khách mất một hộp kỷ niệm trong dị tượng. Yuu và Shinkou giúp ghi lại những tên người bà còn nhớ. Ch. 54.'),
('Talien','Nhân vật phụ · Kho vỏ sò','Người trẻ phục hồi bản chép âm vang; đối chiếu cách dịch cổ, từng vẽ Trái Tim Thủy Triều như một lời hứa giữa con người. Ch. 55–60.'),
('Iwasaki Fumi','Nhân vật phụ · TPO','Điều phối viên đoàn hỗ trợ Hiro, phối hợp với hội đồng đảo thay vì tự nắm quyền điều phối. Ch. 56–60.'),
('Minato Rei','Nhân vật nền · Quá khứ TPO','Thành viên đội khảo sát Meret cũ của Hajime, ghi nhận biến động ma lực, đề nghị bổ sung cứu trợ; không trở về sau biến cố. Ch. 57–58, qua hồi tưởng và hồ sơ.'),
('Kurata Shio','Nhân vật phụ · TPO','Người phụ trách lưu trữ, giúp Maki tìm lại mục lục hồ sơ Meret. Ch. 58.'),
('Kisaragi Tōen','Nhân vật nền · TPO cũ','Cựu viên chức có tên trong sổ tiếp nhận yêu cầu cứu trợ Meret. Chưa xác minh trách nhiệm cá nhân; lời kể Hajime cần được đối chiếu thêm. Ch. 58.'),
('Irella Voss','Nhân vật phụ · Quỹ hàng hải','Cố vấn quỹ, giải thích điều kiện tài trợ, tiếp nhận văn bản chấm dứt phần hợp đồng tranh chấp. Ch. 59.'),
('Sena Meral','Nhân vật phụ · Nacre','Đại diện cộng đồng đặt câu hỏi về việc nhận hỗ trợ khi không chấp thuận chuyển giao quyền giữ di sản. Ch. 59.'),
]
for name,role,bio in new:
    if not any(c['name']==name for c in p['characters']):p['characters'].append({'name':name,'role':role,'bio':bio,'arcs':[3],'origin':'v9-expansion'})
updates={
'Akiyama Hajime':' Ch. 51–60: tái ngộ Setsuna tại quán Beren; hợp đồng Maurel gây tranh luận về quyền định đoạt di sản. Ch. 57 kể biến cố Meret và Minato Rei; ch. 58 gửi yêu cầu xem xét hồ sơ, chưa trở lại TPO. Ch. 59 cùng hai đồng đội dừng phần hợp đồng tranh chấp. Ch. 60 phối hợp TPO cứu trợ Selvara.',
'Yuugama Yuu':' Ch. 51–60: thường nhìn vào nhu cầu trước mắt; giúp Laris ghi lại tên người thân trong ch. 54; đồng ý dừng phần hợp đồng chưa rõ quyền sở hữu ở ch. 59. Nắm Đấm Shazam phản ứng nhẹ với dị tượng nhưng không sử dụng tùy tiện.',
'Yaguruma Shinkou':' Ch. 51–60: coi trọng lời hứa và phạm vi hợp đồng; giúp Laris phục hồi ký ức qua bản ghi; ch. 59 chủ động đề nghị chấm dứt phần việc chưa thống nhất, nhận trách nhiệm về quyết định ban đầu.',
'Kasayuki Hiro':' Ch. 56–60: đến đảo cùng đoàn Fumi; hướng dẫn Yuuto đánh giá trải nghiệm kết giới, hỗ trợ lễ tưởng niệm, chuyển đề nghị xem xét Meret, phối hợp cứu trợ và không biện hộ cho sai sót chưa được xác minh.',
'Kaiba Setsuna':' Ch. 51–60: gặp lại Hajime, tranh luận về nghĩa vụ và tự do; nghe quá khứ Meret; phối hợp đội độc lập trong biến động biển.',
'Sangoro Haruka':' Ch. 51–60: khảo sát tư liệu vỏ sò, phân biệt lời kể với nguyên nhân đã chứng minh; ghi nhận dị tượng biển và phản ứng của báu vật, điều phối với Neris.',
'Sakurai Yuuto':' Ch. 51–60: tìm hiểu Hội Thợ Săn Tự Do, giúp cư dân Serein và kiểm soát kết giới hẹp; được Hiro khuyến khích không đo trách nhiệm chỉ bằng sức mạnh.',
'Neris':' Ch. 51–60: tổ chức trao đổi di sản, đối chiếu bản ghi âm vang với Haruka, phản đối việc quỹ yêu cầu quyền chuyển giao chưa có sự đồng ý cộng đồng; phối hợp ghi nhận biến động biển.',
'Salia Mer':' Ch. 51–60: điều phối các cuộc họp và cứu trợ tại Selvara; chưa cấp phép khảo sát nhạy cảm theo yêu cầu quỹ; phối hợp cả TPO và nhóm độc lập.',
'Hoshino Maki':' Ch. 58: cùng Kurata tìm danh mục hồ sơ Meret, xác nhận yêu cầu cứu trợ đã được tiếp nhận nhưng chưa biết trách nhiệm cuối cùng.',
}
for c in p['characters']:
    if c['name'] in updates and updates[c['name']].strip() not in c['bio']:c['bio']+=updates[c['name']]
    if c['name']=='Neris':c['arcs']=list(dict.fromkeys(c.get('arcs',[])+[3]))
p['arcs'][3]['support']=list(dict.fromkeys(p['arcs'][3]['support']+['Neris']+[x[0] for x in new]))
add=' V9 ch. 51–60: Hajime, Yuu và Shinkou tái ngộ đoàn tại quán Beren; Maurel Dast thuê khảo sát Trái Tim Thủy Triều, quyền chuyển giao chưa thống nhất. Ch. 52 hội đồng không cho khảo sát nhạy cảm; ch. 53 đoàn giúp làng Serein; ch. 54 đưa người đi biển trở về, Yuu và Shinkou giúp Laris ghi lại tên người thân; ch. 55 kho vỏ sò có bản kể về phản chiếu và vùng nước gần khu bỏ hoang nhưng chưa xác nhận nguyên nhân; ch. 56 Hiro đến cùng đoàn Fumi, hướng dẫn Yuuto; ch. 57 Hajime kể biến cố Meret, Minato Rei không trở về, gửi yêu cầu xem xét; ch. 58 Maki tìm sổ tiếp nhận, Kisaragi Tōen chưa xác minh trách nhiệm; ch. 59 hội tự do đề nghị chấm dứt phần hợp đồng chưa rõ quyền sở hữu, Maurel và Irella tiếp nhận; ch. 60 biển chuyển tím, hai nhóm phối hợp dưới điều phối địa phương, kết giới hẹp của Yuuto hỗ trợ một khu vực; chưa xác nhận nguồn gốc dị tượng hoặc hiện vật Trái Tim Thủy Triều. Arc vẫn tiếp tục tới ch. 65. Hajime chưa trở lại TPO.'
if ' V9 ch. 51–60:' not in p['continuity']:p['continuity']+=add
f.write_text(json.dumps(parts,ensure_ascii=False,indent=2),encoding='utf-8')
for start,end in [(51,60),(1,60)]:
    rows=[]
    for n in range(start,end+1):
        c=p['opening'] if n==1 else p['chapters'][str(n)];rows.append(f'CHƯƠNG {n:02d} — {c["title"].upper()}\n\n{c["text"]}')
    (root.parent/f'Torejahanta_Part1_Chuong_{start:02}_{end:02}.txt').write_text('\n\n'.join(rows)+'\n',encoding='utf-8')
print('Số chữ:',[(n,len(p['chapters'][str(n)]['text'].split())) for n in range(51,61)],'Nhân vật:',len(p['characters']),sum(len(q['characters']) for q in parts))
