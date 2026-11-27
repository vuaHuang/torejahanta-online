"""Build offline encyclopedia data from the novel database and curated lore."""
import json
from pathlib import Path
root=Path(__file__).parent
parts=json.loads((root/'story.json').read_text(encoding='utf-8'))
entries=[]
def add(id,title,cat,summary,part=None,origin='Concept gốc',sections=None,related=None,link=None):
    entries.append(dict(id=id,title=title,category=cat,summary=summary,part=part,origin=origin,sections=sections or [],related=related or [],link=link))
def sec(title,body): return {'title':title,'body':body if isinstance(body,list) else [body]}
add('series','Torejāhantā no Nikki','Tổng quan','Nhật ký thợ săn báu vật — một thiên truyện giả tưởng nhiều thế hệ, từ thời đại thám hiểm đến hai vũ trụ.',sections=[sec('Thông tin tác phẩm',['Tác giả trong hồ sơ sáng tác: Otosumi Akaishi (sinh 20/01/1973), biệt danh Quỷ đầu bạc. Các thông tin xuất bản và tác giả là thiết lập hư cấu của dự án, không phải dữ liệu xuất bản đã xác minh.','Part 1 dự kiến ra mắt cuối 1989 – đầu 1990 trong lịch sử hư cấu của tác phẩm. Ban đầu được xây dựng như một phần độc lập, sau đó mở rộng thành nhiều thế hệ nhân vật.','Thể loại: thám hiểm, hành động giả tưởng, shōnen, hài hước, chính kịch, bí ẩn và khoa học viễn tưởng.']),sec('Cấu trúc series',['10 Part có concept, tổng 1.508 mục chương. Part 11 và 12 chưa có nội dung chính thức trong tài liệu.','Part 1–5 diễn ra trong vũ trụ gốc; Part 6 là tiền truyện Kajuran; Part 7–10 diễn ra sau Reset.']),sec('Chủ đề',['Quyền sở hữu và trách nhiệm đối với báu vật; giới hạn của quyền lực; ký ức, danh tính, tự do; di sản được truyền giữa những thế hệ.']),sec('Quy ước wiki',['Nguồn concept: Pasted text(1).txt do người sáng tác cung cấp. Nội dung phát triển ở V1–V7 được ghi là bổ sung biên tập. Những chi tiết chưa được chốt được để ngỏ.','Wiki có tiết lộ các kết thúc. Số chương trong thư viện không đồng nghĩa với số chương văn xuôi đã hoàn tất.'])],related=['timeline','treasure','tpo','reset'])
add('timeline','Dòng thời gian hai vũ trụ','Tổng quan','Thứ tự sự kiện nội tại khác với thứ tự đọc.',sections=[sec('Vũ trụ gốc',['Part 6: thời đại Zett, Doki, Larkan và anh em Maru/Cross; tiền truyện Part 2. Không có mốc năm tuyệt đối.','Part 1: khoảng hai thế kỷ sau khi báu vật xuất hiện. Part 2 bắt đầu năm năm sau biến cố Part 1.','Part 3: hơn 42 năm sau cuộc chiến Part 2. Part 4: hậu tận thế sau hơn một thế kỷ biến động ma lực. Part 5: khoảng 2.000 năm sau Part 4.']),sec('Vũ trụ Reset',['Part 7: thời kiếm và ma pháp, TPO sơ khai. Part 8: Nhật Bản, 2004. Part 9: Mexico, 2014. Part 10: London, 2017.','Ghi chú: concept có cách ghi mốc Part 8 khác nhau; wiki dùng năm 2004 và trật tự Reset, không tự gán khoảng cách tuyệt đối từ Part 7.'])],related=['reset','part-6','part-7','part-8','part-9','part-10'])
add('treasure','Báu vật và ma lực','Hệ thống','Những di vật siêu nhiên làm thay đổi xã hội, môi trường và lịch sử.',sections=[sec('Khái niệm','Báu vật có nhiều hình dạng: vật phẩm, vũ khí giả tưởng, quyền năng, hoặc năng lượng. Người dùng và điều kiện kích hoạt quyết định mức độ biểu hiện của năng lực.'),sec('Cấp Thần','Các báu vật cấp Thần được mô tả là thuộc nhóm mạnh nhất, ví dụ Nhẫn Kết Giới, Excalibur, Hào Quang Chúa Solomon. Concept chưa quy định một thang xếp hạng đầy đủ thống nhất cho mọi Part.'),sec('Giới hạn và biến động','Ma lực suy giảm mạnh sau biến cố ở Part 2; Part 3 chỉ khoảng 20% báu vật còn sử dụng được. Những biến động vũ trụ dẫn đến phục hồi và thảm họa, tạo bối cảnh Part 4.'),sec('Nguyên tắc biên tập','Năng lực là cơ chế hư cấu. Mỗi báu vật cần có điều kiện sử dụng, giới hạn, hậu quả và vai trò cốt truyện; wiki không gán cấp độ hay kỹ thuật mới nếu concept chưa xác nhận.')],related=['ring','excalibur','zeus','solomon','reset'])
add('reset','Reset Vũ trụ','Hệ thống','Biến cố kết Part 5 mở ra một vũ trụ có lịch sử mới.',5,sections=[sec('Nguyên nhân','Azar Roth sử dụng cấm thuật Reset khi Makai no Seijin truy tìm được hắn. Thế giới trở về điểm khởi đầu.'),sec('Hệ quả','Part 7 mở ra thời đại kiếm và ma pháp. Một số nhân vật có đối ứng trong vũ trụ mới; họ không nhất thiết mang ký ức, tính cách hay kết cục của bản gốc.'),sec('Đối ứng tiêu biểu',['Kaiba Setsuna ↔ Sieghart Paladin; Kurogane Ryuga ↔ Rodion Primitive.','Gotoh Genba ↔ Geron Gogh; Yuzuhara Karen ↔ Suzuki Karena; Daisuke Dante ↔ Date Shouth.','Sangoro Haruka ↔ Sakura Haruka; Akiyama Hajime ↔ Mikage Hajime; Sakurai Yuuto ↔ Hize Yuuma.'])],related=['part-5','part-7','part-8','part-9'])
# Detailed part articles based on story bible; arcs automatically follow.
ends={1:'Yuuto không qua khỏi biến cố bản ngã bóng tối; Setsuna kế thừa Nhẫn Kết Giới, đánh bại Ryuga rồi mất ma lực. Haruka, Gen và Genba không trở về sau đại thảm họa. Hiro sống, Excalibur vỡ; Hajime kế nhiệm TPO. Setsuna lang thang đến tuổi 69.',2:'Raido giành quyền làm chủ bốn Phase và cùng thế hệ mới chống cuộc xâm lược. Sau chiến tranh anh xây dựng gia đình với Rin và Akemi. 36 năm sau, anh đi vào cổng không gian để bảo vệ thế giới; ma lực suy giảm.',3:'Karen theo đuổi Megatronmetal, Taiga và Shinobu chống lại âm mưu trong TPO. Raido tái xuất ở arc cuối. Shinobu được đưa lên lãnh đạo TPO; một thập kỷ sau, Taiga không trở về từ cuộc đối đầu với các tông đồ Azar Roth.',4:'Seijin không thể tiêu diệt Azar Roth ở tầng không gian cao hơn và bị đẩy qua cổng. Hành trình của cậu tiếp tục ở Part 5.',5:'Dante đối đầu Tosshin; Makai no Seijin đối đầu Azar Roth. Azar Roth Reset vũ trụ, khép lại chuỗi sự kiện vũ trụ gốc.',6:'Sojin phản bội, Zett và Doki không trở về; Larkan trở thành lãnh đạo mới. Sự mất mát của Maru định hình con đường Cross trước Part 2.',7:'Rodion hi sinh, Sieghart tiến hóa Thiết Bích và đánh bại Edward. Anh mang Mộ Xác Khải Huyền đi bảo hộ.',8:'Seijin biết mình là hợp nhất Kotarou và Tenjin, nhưng chấp nhận bản ngã riêng, vượt qua Kalman và xây dựng cuộc sống mới với Karena.',9:'Yuuma từ chối đánh đổi người khác để hồi sinh mẹ, vượt qua bản ngã bóng tối rồi rời đi cùng Azura. Vashco giải tán Pannora và tìm kiếm người bạn của mình.',10:'Touma chiến thắng Michael. Điều ước đưa Koyomi trở lại, nhưng ký ức về Huyết Chiến biến mất. Touma trở thành người bảo hộ ẩn danh.'}
for p in parts:
    pid=p['id']; title=p['title']; links=[f'arc-{pid}-{i+1}' for i in range(len(p['arcs']))]
    add(f'part-{pid}',f'Part {pid} · {title}','Thiên truyện',p['desc'],pid,sections=[sec('Thông tin',[f'Tên tiếng Việt: {p["vi"]}',f'Nhân vật trung tâm: {p["hero"]}',f'Bối cảnh: {p["era"]}',f'Số chương theo concept: {p["total"]}']),sec('Các arc',[f'{a["start"]}–{a["end"]}: {a["name"]}' for a in p['arcs']]),sec('Kết thúc (spoiler)',ends[pid]),sec('Quy tắc tính liên tục',p.get('continuity',''))],related=links,link=f'#part/{pid}')
    for i,a in enumerate(p['arcs']):
        add(f'arc-{pid}-{i+1}',f'Part {pid} · {a["name"]}','Arc & sự kiện',f'Chương {a["start"]}–{a["end"]}. {a.get("stakes","")}',pid,'Bổ sung biên tập theo concept',sections=[sec('Diễn biến chính',a['beats']),sec('Nhân vật hỗ trợ',a.get('support',[]) or ['Chưa xác định trong đề cương.']),sec('Ý nghĩa & xung đột',a.get('stakes','Chưa ghi nhận.'))],related=[f'part-{pid}'],link=f'#read/{pid}/{a["start"]}')
# Curated main cast, including source-level details and consequences.
extra={
'Kaiba Setsuna':['28 tuổi ở Part 1, thợ săn TPO. Tóc đen layer rối, trang phục thám hiểm với áo khoác dài đen.','Hài hước, điềm tĩnh và quyết đoán; thích trêu đồng đội nhưng coi trọng mạng sống và quyền tự quyết.','Cặp vũ khí giả tưởng có thể chuyển đổi hình thái; ma lực tím và xung kích đỏ là dấu hiệu nhận diện.','Đối trọng với Kurogane Ryuga; kế thừa Nhẫn Kết Giới ở chương 100 theo đề cương biên tập. Sau chiến thắng, mất ma lực rồi sống cuộc đời lãng du.'],
'Sangoro Haruka':['26 tuổi, tóc đỏ dài uốn sóng; giàu năng lượng, giỏi phân tích và giữ bình tĩnh khi nguy hiểm.','Thần Thấu Nhãn: tăng tầm quan sát và dự đoán chuyển động trong khoảng 5 giây (thiết lập giả tưởng).','Là người lập chiến lược và giữ tổ đội gắn kết. Hi sinh trong Đại thảm họa Lục địa Đen.'],
'Sakurai Yuuto':['23 tuổi, tân binh hiền lành, coi trọng người khác.','Nhẫn Kết Giới cấp Thần cho khả năng bảo hộ và biến đổi không gian trong phạm vi giả tưởng. Bản phát triển Part 1 cho cậu tìm thấy nhẫn tại Kurogawa ở chương 8–9.','Bi kịch bản ngã bóng tối dẫn đến việc Setsuna tiếp nhận nhẫn. Hize Yuuma là đối ứng Reset.'],
'Gotoh Genba':['58 tuổi, hội trưởng TPO; thích cờ và câu cá.','Là người định hướng thế hệ trẻ, nghiêm khắc nhưng quan tâm cấp dưới. Không trở về từ cuộc đối đầu Vua Lục địa Đen.'],
'Kasayuki Hiro':['Sở hữu Excalibur, giáp trắng vàng kim, tượng trưng cho lý tưởng ánh sáng và lòng khiêm nhường.','Excalibur vỡ sau ba ngày chiến đấu; Hiro sống và quản lý thế hệ thợ săn mới. Sau này dạy Tomaru Rin và Kuroui Akemi.'],
'Kurogane Ryuga':['Thủ lĩnh TTO, đối trọng tư tưởng và sức mạnh với Setsuna. Muốn sử dụng báu vật thay đổi thế giới theo lý tưởng của mình.','Thất bại trong trận cuối với Setsuna. Rodion Primitive là đối ứng Reset.'],
'Akiyama Hajime':['30 tuổi ở Part 1, từng là đàn anh của Setsuna trong TPO. Rời tổ chức để tìm tự do, lập Hội Thợ Săn Tự Do.','Sau khi nhận ra ý nghĩa tự do gắn với trách nhiệm, kế nhiệm Genba.'],
'Hikaru Raido':['20 tuổi, tóc trắng, mắt xanh; tự tin, tràn sức sống, thường nói Chiwa Chiwa. Xếp hạng 4 Siêu Tân Tinh.','Huy hiệu Zeus cho khả năng sấm sét giả tưởng. Cross trở thành ý chí tồn tại bên trong cậu, mở ra bốn Phase.','Kết hôn với Rin và Akemi sau Part 2. 36 năm sau biến cố, đi qua cổng không gian; tái xuất ở đoạn cuối Part 3.'],
'Tomaru Rin':['21 tuổi ở Part 2, học trò Hiro, hạng 1 Siêu Tân Tinh; nghiêm túc, dùng Phong Kiếm.','Sau này là Hikaru Rin; Shinobu kế thừa Phong Kiếm từ cô.'],
'Kuroui Akemi':['Hạng 9 Siêu Tân Tinh, bạn Raido và đối thủ Rin, học trò thứ hai của Hiro. Dùng Phong Kiếm với lưỡi hái giả tưởng.','Sau Part 2 trở thành Hikaru Akemi, giảng dạy tại học viện TPO.'],
'Gotoh Garou':['23 tuổi ở Part 2, cháu Genba, hạng 6 Siêu Tân Tinh. Thiên về chế tạo công nghệ ma lực.','Sau này dẫn dắt Kumon Taiga; từng hướng dẫn cha mẹ Taiga trong ban kỹ thuật.'],
'Cross Kajuran':['Em song sinh của Maru, sở hữu tiến hóa vô hạn. Mất mát của Maru khiến tính cách trở nên xa cách.','Sau cuộc đối đầu với Raido, tồn tại trong cơ thể cậu như một ý chí khác. Quá trình hợp tác làm cả hai thay đổi.'],
'Maru Kajuran':['Anh song sinh của Cross, nhân hậu và thường giúp đỡ người yếu. Năng lực hồi phục ma thuật đặc biệt.','Được Doki dìu dắt. Là trung tâm tình cảm của Part 6, mất mát của cậu là nền tảng tâm lý Cross ở Part 2.'],
'Larkan Kajuran':['Từng thuộc Thất Tinh dưới thời Zett; sau phản bội Sojin trở thành thủ lĩnh Kajuran.','Sở hữu Hào Quang Chúa Solomon; dẫn cuộc xâm lược trong Part 2.'],
'Doki Kajuran':['Bạn thân Larkan và người thầy yêu quý của Maru/Cross; anh trai Rossa.','Đôi mắt toàn tri, tài năng phi thường; câu cửa miệng Yo, Doki đây! Mất đi trong biến cố Sojin.'],
'Kumon Taiga':['22 tuổi, ban kỹ thuật TPO, học trò duy nhất của Garou. Kiêu hãnh, không tin tuyệt đối vào báu vật.','Cha mẹ Kumon Daigo và Kumon Kaoru phát hiện âm mưu Karen. Taiga điều tra sự thật về họ.','Giúp Shinobu trở thành chủ tịch TPO; kết thúc cuộc đời trong biến cố tông đồ Azar Roth sau mười năm.'],
'Tomogi Shinobu':['30 tuổi, đội trưởng kỹ thuật TPO, học trò của Rin, từng là bạn Karen.','Bảo vệ cấp dưới, thường gọi Taiga là Ngốc Taiga. Kế nhiệm Shinpei sau biến cố Part 3.'],
'Yuzuhara Karen':['30 tuổi, phó chủ tịch TPO. Một mặt là nhà lãnh đạo được tin tưởng, mặt khác theo đuổi quyền lực tuyệt đối.','Muốn phục hồi ma lực và sử dụng Megatronmetal. Là người liên quan trực tiếp đến bi kịch cha mẹ Taiga. Suzuki Karena là đối ứng Reset nhưng có phẩm chất khác.'],
'Hikaru Shinpei':['Chủ tịch TPO thời Part 3, coi trọng kỷ luật. Bị Karen lợi dụng lòng tin.','Concept có cách ghi khác nhau về quan hệ huyết thống/nhận nuôi với Raido, nên chưa chốt trong wiki.'],
'Seijin':['19 tuổi ở Part 4, bị chính quyền Seven Heaven coi là tội phạm. Sở hữu Kẻ Kế Thừa Mặt Trời và Quyền Năng Bóng Tối.','Cùng Settsu và Aru đi qua bảy Heaven. Việc dùng bóng tối có thể lấy đi một điều quan trọng.','Bị đưa qua cổng ở cuối Part 4; về sau là Makai no Seijin.'],
'Settsu':['Đồng hành Seijin, bị kết án oan, khao khát tự do; tính cách hài hước và hướng thiện.','Tên báu vật có biến thể giữa các bản mô tả, chưa chốt tên thống nhất.'],
'Aru':['Cựu Thánh Kiếm, bị buộc tội phản bội đồng đội. Háu ăn và mạnh mẽ.','Sở hữu Excalibur, Ma Hư của Ác Thần, Khiên Alchemist và Tạo Tác của God.'],
'Azar Roth':['Thực thể ở tầng không gian cao hơn, liên hệ với Quyền Năng Bóng Tối. Xuất hiện qua tông đồ và hình tượng mắt sao.','Đối thủ của Seijin, tạo Reset ở cuối Part 5. Không phải đối thủ chính trực tiếp của Dante.'],
'Daisuke Dante':['Thợ săn đa nguyên mang Phẫn Nộ của Hỏa Ngục. Vui tính và nhân hậu, đặt trách nhiệm bảo vệ vũ trụ lên trên danh vọng.','Đi cùng Amai Yuusuke, Azura, Koto và Kiko trên Gavarion Space. Apollon Infinity cần sự cho phép của chiều không gian tối cao.','Đối đầu Tosshin, người từng là thần tượng của anh.'],
'Makai no Seijin':['Seijin sau biến cố Part 4; một trong Tứ Thiên Vương của Haibaru Alliance.','Làm chủ Quyền Năng Bóng Tối sau biến đổi trong không gian hư vô. Truy tìm Azar Roth.'],
'Tosshin':['Cựu thợ săn đa nguyên, tiền bối và thần tượng thời nhỏ của Dante. Trở thành tông đồ số một của Azar Roth.','Là đối thủ trung tâm của Dante trong Part 5.'],
'Haibaru Eval':['Tên đầy đủ Haibaru Van Goatsting Eval. Xuất thân thái tử hành tinh Eval, sau biến cố trở thành đạo tặc không gian.','Lãnh đạo Haibaru Alliance; Tứ Thiên Vương gồm Bersek, Doga, Akatsuki và Makai no Seijin.'],
'Sieghart Paladin':['Đối ứng Reset của Setsuna; ít nói và mong trở thành anh hùng. Đồng hành với Rodion dù hai người xung khắc.','Thiết Bích tiến hóa thành Vô Hạ Thiết Bích. Trở thành người bảo hộ Mộ Xác Khải Huyền.'],
'Rodion Primitive':['Đối ứng Reset của Ryuga, tự tin và mê ánh hào quang. Tìm công bằng cho một đứa trẻ bị kết án.','Sở hữu Rìu Chiến của Gã Ma Sói. Hi sinh trong đoạn kết Part 7.'],
'Edward Thousand':['Thủ lĩnh TPO sơ khai có hai nhân cách Ed và Edward; Ed tốt bụng, Edward theo đuổi quyền năng.','Sở hữu Ma Đạo Thư Toàn Năng, lợi dụng hai thợ săn để tìm Động Cơ Khải Huyền.'],
'Mikage Seijin':['Người mất ký ức được tổ đội 9775 tìm thấy trên bờ biển năm 2004; Mikage Hajime nhận nuôi.','Hợp nhất từ Minami Kotarou và Itsuki Tenjin, sở hữu Quyền Năng Hắc Quang. Tự lựa chọn bản ngã của mình.'],
'Suzuki Karena':['Đội phó 9775, người phát hiện Seijin. Đối ứng Reset của Karen nhưng chính trực và lương thiện.','Ngọn Giáo Athena, hỗ trợ hành trình khám phá danh tính Seijin.'],
'Date Shouth':['Đội trưởng 9775, đối ứng của Dante, coi trọng đồng đội.','Đội Trưởng Giác Thú có năm giác thú: Viêm, Phi, Cương, Thủy và Minh.'],
'Kalman':['Thủ lĩnh Human Ancient dưới lòng đất, theo đuổi tham vọng thống trị.','Sở hữu Đôi Mắt Medusa, đối thủ trung tâm của Part 8.'],
'Hize Yuuma':['Đối ứng của Sakurai Yuuto. Đạo tặc người Nhật hoạt động ở Mexico năm 2014, muốn tìm Mộ Xác Khải Huyền để gặp lại mẹ Izumi.','Vua Trộm Lupin và về sau Nhẫn Kết Giới; từ chối cái giá của việc hồi sinh, rời đi cùng Azura.'],
'Vashco':['Con trai Basco, đồng hành với Yuuma, chống lại cha để ngăn Pannora chiếm báu vật.','Không sở hữu báu vật ở Part 9; trí tuệ, sự hài hước và lòng trung thành là điểm nổi bật. Trở lại trong Huyết Chiến Part 10.'],
'Basco':['Ông trùm Pannora, cha Vashco. Theo đuổi Mộ Xác Khải Huyền; sở hữu Trái Tim El Dorado.','Đế chế Pannora sụp đổ ở cuối Part 9.'],
'Ayakashi Koyomi':['Nhân vật chính Part 10, thuộc dòng lai Dhampir, tham gia Huyết Chiến Báu Vật.','Quyền năng huyết ma thuật là thiết lập siêu nhiên, không dựa trên thao tác sinh học thực tế.','Cùng Touma chống Michael; trở về cuộc sống sau điều ước nhưng mất ký ức về cuộc tranh đoạt.'],
'Kamiyama Touma':['17 tuổi, du học sinh Nhật Bản, ít nói và muốn tránh rắc rối. Bị cuốn vào Huyết Chiến với tư cách người thứ 12.','Huyết Thánh đánh thức ma lực tiềm ẩn. Thắng Michael và dùng điều ước đưa Koyomi trở lại; về sau bảo hộ thế giới trong bí mật.'],
'Michael Rudra':['Chính trị gia trẻ, người tham gia số 1, phản diện cuối Part 10.','Báu vật Công Lý Vương; theo đuổi quyền lực với danh nghĩa công lý. Thất bại trước Touma.']}
for p in parts:
    pid=p['id']
    for i,c in enumerate(p['characters']):
        name=c['name']; orig='Bổ sung biên tập' if 'expansion' in c.get('origin','') else 'Concept gốc / hồ sơ biên tập'
        sections=[sec('Hồ sơ',[f'Vai trò: {c["role"]}',c['bio']])]
        if name in extra: sections.append(sec('Tiểu sử & năng lực',extra[name]))
        aa=[p['arcs'][a] for a in c.get('arcs',[]) if isinstance(a,int) and 0<=a<len(p['arcs'])]
        if aa:sections.append(sec('Arc liên quan',[f'{a["name"]} (ch. {a["start"]}–{a["end"]})' for a in aa]))
        related=[f'part-{pid}']+[f'arc-{pid}-{a+1}' for a in c.get('arcs',[]) if isinstance(a,int) and 0<=a<len(p['arcs'])]
        add(f'char-{pid}-{i+1}',name,'Nhân vật',c['bio'],pid,orig,sections,related,link=f'#characters/{pid}')
# Curated concise encyclopedia topics, with explicit universe distinctions.
def topic(id,title,cat,desc,body,part=None,related=None,origin='Concept gốc'):
    add(id,title,cat,desc,part,origin,[sec('Chi tiết',body)],related)
for row in [
('tpo','Treasure Protection Organization (TPO)','Tổ chức','Tổ chức bảo hộ báu vật được nhiều quốc gia thành lập.',['Tuyển chọn người có ma lực và năng lực thám hiểm, thu thập và bảo tồn báu vật. Các thợ săn nổi tiếng như thần tượng của công chúng.','Hội trưởng Part 1 là Gotoh Genba, sau đó Akiyama Hajime kế nhiệm. Part 3 do Hikaru Shinpei lãnh đạo trước biến cố Karen, sau đó Tomogi Shinobu tiếp nhận.','TPO tái xuất dưới hình thái sơ khai ở Part 7, rồi phát triển thành nhiều chi nhánh trong vũ trụ Reset. Quyền hạn và quy chế nội bộ ở V3–V5 là bổ sung biên tập.'],None,['tto','free-hunters','supernova','part-1','part-3','part-7']),
('tto','Treasure Thieves Organization (TTO)','Tổ chức','Phe đối lập TPO ở vũ trụ gốc.',['Thủ lĩnh Kurogane Ryuga; bảy nhân vật chủ chốt là Kana, Bando, Zukan, Yujiro, Kaminari, Hugo và Rita.','Căn cứ ở khu vực bỏ hoang. Mục tiêu: sử dụng báu vật để thay đổi thế giới theo mong muốn.','Kana và Bando bị giam sau Part 1; tái xuất trong Part 2 với vai trò thợ săn.'],1,['tpo','wasteland','part-1']),
('free-hunters','Hội Thợ Săn Tự Do','Tổ chức','Nhóm độc lập với TPO và TTO.',['Akiyama Hajime lãnh đạo; Yuugama Yuu và Yaguruma Shinkou là hai thân cận. Họ nhận hợp đồng, đề cao tự do và không thuộc phe cố định.','Hajime phải đối diện câu hỏi: tự do có thể tách khỏi trách nhiệm với người khác hay không?'],1,['tpo','part-1']),
('supernova','Siêu Tân Tinh','Tổ chức','Bảng xếp hạng 12 thợ săn trẻ nổi bật của Part 2.',['1. Tomaru Rin · 2. Hisamitsu Taira · 3. Isshou Kenzan · 4. Hikaru Raido.','5. Otsuka Kuyou · 6. Gotoh Garou · 7. Sangoro Daichi · 8. Mugai Shou.','9. Kuroui Akemi · 10. Ichimonji Sadao · 11. Retsu Kazui · 12. Kyou Shinnichirou.','Đây là xếp hạng của nhóm ở thời điểm giới thiệu, không phải bảng sức mạnh toàn series.'],2,['tpo','part-2']),
('kajuran','Chủng tộc Kajuran','Chủng tộc','Nền văn minh ngoài hành tinh với tuổi thọ 200–400 năm.',['Đặc trưng giả tưởng gồm mắt thứ ba, tai nhọn, các ấn chú; một số bộ tộc có sừng.','Part 6 kể giai đoạn Zett, Doki, Larkan, Maru và Cross trước cuộc xâm lược Part 2.','Thất Tinh là nhóm chiến binh cấp cao; các thành viên thay đổi theo thời đại.'],None,['seven-stars','part-2','part-6']),
('seven-stars','Thất Tinh Kajuran','Tổ chức','Bảy chiến binh Kajuran nổi bật ở mỗi thời đại.',['Thời Zett (Part 6): Tengen, Larkan, Doki, Faust, Rokuso, Viktor, Sojin.','Thời Larkan (Part 2): Gemoe, Rossa, Rokuso, Demian, Faust, Tengen, Cross.'],None,['kajuran','part-2','part-6']),
('heaven-government','Seven Heaven','Tổ chức','Bảy miền trú ẩn cai quản báu vật trong thế giới hậu tận thế.',['88% thế giới bị sa mạc hóa. Người sở hữu báu vật ngoài hệ thống bị coi là tội phạm.','Red, Dark Purple, Yellow, Green, Light Blue, Orange, White Heaven có bản sắc, môi trường và thiết chế riêng.','Seijin đi qua cả bảy miền để tìm sự thật.'],4,['part-4','red-heaven','white-heaven','apostles']),
('apostles','Tông đồ Azar Roth','Tổ chức','Các cá nhân liên hệ với thực thể ở tầng không gian cao hơn.',['Part 4: Gaku (Red), Ashun (Dark Purple), Kayo (Yellow), Perica (Green), Shuuma (Light Blue), Lucas (Orange), Seiya (White).','Part 5: Tosshin là tông đồ số một. Các tông đồ là cầu nối của Azar Roth với thế giới.'],None,['part-4','part-5']),
('federation','Cục Liên Bang Bảo Hộ Báu Vật Đa Nguyên','Tổ chức','Tổ chức bảo vệ báu vật giữa các thế giới trong Part 5.',['Tên tiếng Anh biên tập đề xuất: Multiversal Treasure Protection Federation (MTPF). Concept xác lập tên tiếng Việt nhưng chưa chốt viết tắt.','Dante là thợ săn đa nguyên; Amai Yuusuke, AI Azura, Koto và Kiko hỗ trợ hành trình trên Gavarion Space.'],5,['gavarion','part-5','haibaru']),
('haibaru','Haibaru Alliance','Tổ chức','Vùng tự trị do Haibaru Eval lãnh đạo.',['Tứ Thiên Vương: Ma Đạo Bersek (Asuihiko Giriko), Thiết Giáp Doga, Tuyệt Viêm Akatsuki và Makai no Seijin.','Có quan hệ đối đầu và hợp tác phức tạp với các thế lực đa nguyên.'],5,['part-5','federation']),
('team9775','Tổ đội 9775','Tổ chức','Đội thợ săn cứu và đồng hành với Mikage Seijin.',['Đội trưởng Date Shouth, đội phó Suzuki Karena, Sakura Haruka, Fumijo Izu, về sau thêm Mikage Seijin.','Hành trình xoay quanh bí mật Human Ancient và danh tính của Seijin.'],8,['part-8','human-ancient']),
('human-ancient','Human Ancient','Chủng tộc','Cộng đồng con người cổ đại dưới lòng đất.',['Kalman là thủ lĩnh theo đuổi tham vọng thống trị. Không nên đồng nhất mọi thành viên của cộng đồng với lý tưởng của Kalman.','Lethan là nhân vật biên tập đại diện cho tiếng nói phản đối.'],8,['team9775','part-8']),
('pannora','Pannora','Tổ chức','Tổ chức tội phạm do Basco lãnh đạo ở Mexico.',['Đối đầu TPO và nhóm Yuuma trong cuộc tranh đoạt Mộ Xác Khải Huyền.','Sau biến cố cuối Part 9, Vashco giải tán tổ chức và bồi thường cho nạn nhân.'],9,['luna','part-9']),
('luna','Luna Cafe','Tổ chức','Quán cà phê hỗ trợ nhóm Yuuma.',['Patt là chủ quán, David và Emma là hai nhân viên. Đóng vai trò hậu cần và gia đình được lựa chọn.'],9,['pannora','part-9']),
('blood-war','Hōki no Ketsusen / Huyết Chiến','Arc & sự kiện','Cuộc tranh đoạt báu vật bí mật mỗi 25 năm.',['Part 10 diễn ra tại London năm 2017 với 12 người tham gia.','Danh sách theo concept: Michael (1), KING (2), Lucy Erika (3), Tetsuya Endo (4), Soldat Scar (5), Devi Deadman (6), Jack Stamford (9), Vashco (8), Julian (11), Touma (12), cùng Koyomi và Kurouni. Các số chưa nhất quán được để ngỏ.','Người chiến thắng có quyền ước nguyện và chịu cái giá liên quan ký ức/trách nhiệm.'],10,['blood-treasure','part-10']),
('dhampir','Dhampir và Vampire','Chủng tộc','Những dòng tộc giả tưởng trong Part 10.',['Koyomi là con lai, sở hữu quyền năng huyết ma thuật.','Thể chất và năng lực là yếu tố kỳ ảo; không phải sinh học người thật.'],10,['blood-war','part-10'])]: topic(*row)
for row in [
('ring','Nhẫn Kết Giới','Báu vật','Báu vật cấp Thần điều khiển không gian giả tưởng.',['Chủ nhân đầu ở Part 1: Sakurai Yuuto, về sau Kaiba Setsuna. Hize Yuuma sở hữu đối ứng trong Part 9.','Khả năng: bảo hộ, nhận biết không gian, dịch chuyển và tái tạo vật chất trong kết giới. Phạm vi tối đa theo concept Part 1 là 100 m.','V5: Yuuto mới được công nhận cấp Thần và giới hạn nhiệm vụ; bản ngã bóng tối chưa bộc lộ công khai.'],None,['treasure','part-1','part-9']),
('excalibur','Excalibur','Báu vật','Thánh kiếm cấp Thần biểu tượng ánh sáng.',['Kasayuki Hiro sử dụng ở Part 1. Bị vỡ sau trận chiến kéo dài. Aru sử dụng Excalibur trong Part 4; nguồn gốc cụ thể của lần tái xuất chưa chốt.'],None,['part-1','part-4']),
('zeus','Huy hiệu Zeus','Báu vật','Báu vật sấm sét của Hikaru Raido.',['Tích trữ và điều khiển sấm sét trong hệ ma lực hư cấu. Phối hợp với sự tiến hóa của Cross tạo các Phase.'],2,['raido-phases','part-2']),
('raido-phases','Bốn Phase Raido–Cross','Hệ thống','Bốn giai đoạn tiến hóa liên kết Raido và Cross.',['Phase 1 Shorai-Tai: hoa văn sấm sét xanh trắng.','Phase 2 Jinsoku Raijin: đôi mắt đảo màu, sét đen, dáng hình ma thú ở chân.','Phase 3 Seika-Tai: Cross chi phối; hình thái thay đổi mạnh và xuất hiện đuôi sét.','Phase 4 Mugen Raijin: mặt nạ sét, mắt thứ ba, sừng và trống sét; tiến hóa vô hạn theo thiết lập.','Sau trận cuối Raido chịu ảnh hưởng lâu dài và mất ma lực tạm thời.'],2,['zeus','part-2']),
('solomon','Hào Quang Chúa Solomon','Báu vật','Báu vật cấp Thần của Larkan.',['Gắn với quyền năng ánh sáng và vai trò lãnh đạo của Larkan. Xuất hiện ở thời Kajuran tiền truyện và Part 2.'],None,['kajuran','part-2','part-6']),
('wind-sword','Phong Kiếm','Hệ thống','Trường phái kiếm thuật giả tưởng được truyền qua nhiều thế hệ.',['Tomaru Rin và Kuroui Akemi là học trò của Hiro; Akemi vận dụng với lưỡi hái. Shinobu và Ryoshu thuộc thế hệ tiếp nối.'],None,['part-2','part-3']),
('fairy','Dược Sĩ của Tiên','Báu vật','Báu vật của Shusan Zukan.',['Liên hệ chuyên môn nghiên cứu ma lực của Zukan; giới hạn đầy đủ chưa chốt.'],1,['tto']),
('fire-cat','Mèo Lửa','Báu vật','Báu vật của Kotetsu Kaminari.',['Liên hệ năng lực lửa giả tưởng và phong cách xảo quyệt của Kaminari.'],1,['tto']),
('vali','Vali tội đồ','Báu vật','Báu vật của Kokawa Hugo.',['Chủ nhân là gián điệp hoạt động trong TPO. Cơ chế chi tiết chưa được xác định đầy đủ.'],1,['tto']),
('rabbit','Đôi giày của Thỏ','Báu vật','Báu vật của Datt Rita.',['Thuộc nhóm báu vật TTO. Giới hạn cụ thể chưa chốt.'],1,['tto']),
('shazam','Nắm đấm Shazam','Báu vật','Báu vật của Yuugama Yuu.',['Liên hệ Hội Thợ Săn Tự Do và bộ đôi địa ngục.'],1,['free-hunters']),
('black-flame','Đôi chân Hắc Hỏa','Báu vật','Báu vật của Yaguruma Shinkou.',['Năng lực ma thuật lửa đen; đồng hành Yuugama Yuu.'],1,['free-hunters']),
('homura','Hỏa thần Homura','Báu vật','Báu vật của Rokuso Kajuran.',['Rokuso là thành viên Thất Tinh trầm tĩnh và trung thành.'],2,['seven-stars']),
('apollo','Cổng Apollo','Báu vật','Báu vật không gian của Faust Kajuran.',['Liên hệ khả năng mở cổng ma thuật và di chuyển giữa không gian hư cấu.'],2,['seven-stars']),
('perfect-copy','Bản Sao Hoàn Hảo','Báu vật','Báu vật của Otsuka Kuyou.',['Hạng 5 Siêu Tân Tinh; cơ chế và giới hạn sao chép cần được làm rõ ở các chương tương ứng.'],2,['supernova']),
('tornado','Vũ Điệu Tornado','Báu vật','Báu vật của Hisamitsu Taira.',['Hạng 2 Siêu Tân Tinh, đối trọng với Raido về phong cách và năng lực.'],2,['supernova']),
('hercules','Tạo tác Hercules','Báu vật','Báu vật của Ikkey Kazuya.',['Một trong các báu vật còn hoạt động thời Part 3.'],3,['part-3']),
('megatronmetal','Megatronmetal','Báu vật','Cỗ máy hư cấu gắn với âm mưu của Karen.',['Được thiết lập là công nghệ ma lực quy mô lớn, sức mạnh phụ thuộc báu vật. Là biểu tượng nguy cơ lạm dụng quyền lực. Không có thông số chế tạo thực tế.'],3,['tpo','part-3']),
('sun-heir','Kẻ Kế Thừa Mặt Trời','Báu vật','Một trong hai báu vật của Seijin.',['Xuất hiện ở Part 4–5; ở vũ trụ Reset gắn với Minami Kotarou. Kết hợp với Bóng Tối thành Hắc Quang ở Part 8.'],None,['dark-power','black-light','part-4','part-8']),
('dark-power','Quyền Năng Bóng Tối','Báu vật','Báu vật liên hệ trực tiếp Azar Roth.',['Ở Part 4, mỗi lần dùng Seijin mất một điều quan trọng. Về sau Makai no Seijin làm chủ sức mạnh. Trong vũ trụ Reset, Itsuki Tenjin sở hữu đối ứng.'],None,['sun-heir','black-light','apostles']),
('barbatos','Phong Ma Barbatos','Báu vật','Báu vật của Juuga.',['Juuga thuộc Red Heaven và là đối thủ đáng kể của Seijin.'],4,['red-heaven','part-4']),
('aru-kit','Bộ báu vật của Aru','Báu vật','Excalibur, Ma Hư của Ác Thần, Khiên Alchemist, Tạo Tác của God.',['Aru là cựu Thánh Kiếm bị kết án. Bốn vật tạo thành bộ năng lực của cô; giới hạn từng vật chưa được concept mô tả đầy đủ.'],4,['excalibur','part-4']),
('hell-rage','Phẫn Nộ của Hỏa Ngục','Báu vật','Năng lượng siêu nhiên của Dante.',['Cảm xúc phẫn nộ làm bộc phát ma lực lửa. Apollon Infinity chỉ được phép kích hoạt theo điều kiện của chiều không gian tối cao.'],5,['apollon-infinity','part-5']),
('apollon-infinity','Apollon Infinity','Hệ thống','Hình thái quyền năng tối cao có điều kiện của Dante.',['Hình tượng mặt trời, dải vô hạn và ánh sáng vàng rực. Điều kiện cấp phép giữ vai trò giới hạn cốt truyện. Không phải quyền năng vô điều kiện.'],5,['hell-rage','part-5']),
('destruction-order','Quyền Năng Hủy Diệt và Trật Tự','Báu vật','Báu vật của Zett Kajuran.',['Thể hiện lý tưởng bảo hộ chủng tộc và vị trí lãnh đạo Zett.'],6,['kajuran','part-6']),
('nebula','Tinh Vân','Báu vật','Báu vật của Viktor Kajuran.',['Viktor là nhà nghiên cứu thuộc Thất Tinh thời Zett.'],6,['seven-stars']),
('meteor','Khải Giáp Meteor','Báu vật','Báu vật của Sojin Kajuran.',['Sojin là đối thủ Larkan, phản bội trong Part 6.'],6,['seven-stars','part-6']),
('iron-wall','Thiết Bích / Vô Hạ Thiết Bích','Báu vật','Báu vật phòng thủ của Sieghart.',['Có khả năng bảo hộ và cường hóa trong hệ ma thuật. Tiến hóa ở cuối Part 7 sau mất mát Rodion.'],7,['part-7','apocalypse']),
('wolf-axe','Rìu Chiến của Gã Ma Sói','Báu vật','Báu vật của Rodion.',['Liên quan biến đổi ma sói khi đêm đến; là cơ chế giả tưởng.'],7,['part-7']),
('grimoire','Ma Đạo Thư Toàn Năng','Báu vật','Báu vật của Edward Thousand.',['Một phần mưu đồ thu thập Động Cơ Khải Huyền.'],7,['apocalypse','part-7']),
('apocalypse','Động Cơ Khải Huyền / Mộ Xác Khải Huyền','Báu vật','Báu vật có quyền năng liên quan bốn kỵ sĩ Khải Huyền.',['Động Cơ là tên trước tiến hóa; Sieghart giữ Mộ Xác sau Part 7.','Yuuma truy tìm Mộ Xác ở Part 9. Điều ước hồi sinh đòi cái giá mà Yuuma từ chối trả.'],None,['part-7','part-9']),
('beast-captain','Đội Trưởng Giác Thú','Báu vật','Báu vật của Date Shouth.',['Năm giác thú: Viêm Giác, Phi Giác, Cương Giác, Thủy Giác, Minh Giác.'],8,['team9775']),
('athena','Ngọn Giáo Athena','Báu vật','Báu vật của Suzuki Karena.',['Gắn với vai trò đội phó 9775 và lý tưởng chính trực.'],8,['team9775']),
('eyes-god','Đôi Mắt của Chúa','Báu vật','Báu vật của Sakura Haruka.',['Đối ứng với năng lực của Sangoro Haruka ở vũ trụ gốc.'],8,['team9775']),
('weapon-power','Quyền Năng Vũ Khí','Báu vật','Báu vật của Fumijo Izu.',['Cho phép triệu hồi vật phẩm chiến đấu giả tưởng.'],8,['team9775']),
('black-light','Quyền Năng Hắc Quang','Báu vật','Hợp nhất quyền năng Mặt Trời và Bóng Tối.',['Xuất hiện ở Mikage Seijin sau dung hợp hai bản ngã Kotarou và Tenjin.'],8,['sun-heir','dark-power','part-8']),
('medusa','Đôi Mắt Medusa','Báu vật','Báu vật hóa đá của Kalman.',['Khả năng siêu nhiên hư cấu. Kalman là thủ lĩnh Human Ancient.'],8,['human-ancient']),
('lupin','Vua Trộm Lupin','Báu vật','Báu vật của Hize Yuuma.',['Năng lực đánh cắp giả tưởng, gắn với câu hỏi về quyền sở hữu. Không phải phương thức trộm cắp ngoài đời.'],9,['ring','part-9']),
('eldorado','Trái Tim El Dorado','Báu vật','Báu vật của Basco.',['Quyền năng hóa vàng và hấp thu sinh lực trong thế giới hư cấu; đối trọng Yuuma.'],9,['pannora','part-9']),
('blood-treasure','Huyết Báu Vật / Huyết Thánh','Báu vật','Trung tâm cuộc tranh đoạt Part 10.',['Huyết Thánh gắn với sự thức tỉnh ma lực Touma. Huyết Báu Vật có quyền ban điều ước và áp đặt cái giá liên quan ký ức.','Tên gọi và quan hệ chính xác giữa các thành phần cần chốt thêm khi viết toàn văn.'],10,['blood-war','part-10']),
('justice-king','Công Lý Vương','Báu vật','Báu vật của Michael Rudra.',['Đại diện việc sử dụng danh nghĩa công lý để theo đuổi quyền lực.'],10,['blood-war','part-10'])]: topic(*row)
for row in [
('human-land','Lục địa loài người','Địa lý','Nơi cư trú của nhiều quốc gia và trung tâm TPO.',['Kurogawa và trụ sở TPO ở bản phát triển Part 1 thuộc vùng người.','Kinh tế chịu ảnh hưởng của việc thu thập báu vật và danh tiếng thợ săn.'],1,['tpo','kurogawa']),
('wasteland','Khu vực bỏ hoang','Địa lý','Lục địa từng chịu đại thảm họa báu vật.',['Căn cứ TTO trong Part 1. Tàn tích và dấu vết di vật là trọng tâm các cuộc thám hiểm.'],1,['tto']),
('demon-land','Vùng đất Quỷ','Địa lý','Một trong sáu lục địa.',['Có cộng đồng và truyền thống riêng; chưa có bản đồ biên giới chi tiết trong concept.'],1,['part-1']),
('forest','Rừng ngàn tuổi','Địa lý','Lục địa của elf, người lùn và thú nhân.',['Trong bản phát triển Part 1, cư dân tự quản di sản; nhóm TPO phải thương lượng để khảo sát. Liora là thủ thư, Raku là người dẫn đường, Brannik là thợ rèn.','Chương 13–30 là arc chính, xoay quanh cân bằng ma lực và tranh chấp quyền sở hữu.'],1,['arc-1-2','part-1']),
('mermaid','Đảo Nhân Ngư','Địa lý','Một trong sáu lục địa, nơi cư trú cộng đồng nhân ngư.',['Hội Thợ Săn Tự Do và TPO gặp nhau trong arc tương ứng của bản biên tập.'],1,['free-hunters']),
('black-continent','Lục địa Đen','Địa lý','Lục địa rộng nhất và nguy hiểm nhất theo concept.',['Diện tích xấp xỉ 10 lần lục địa loài người. Đại thảm họa ở cuối Part 1 khiến nhiều vùng khác bị đe dọa.'],1,['arc-1-7','part-1']),
('kurogawa','Kurogawa','Địa lý','Thị trấn tháp chuông trong bản phát triển Part 1.',['Nhân vật địa phương: Ren, bà Sayo, Ueda, Aki, hội đồng thị trấn.','Sự kiện chương 1–10: giếng cạn, tiếng chuông gọi tên, hành lang ký ức, tìm thấy Nhẫn Kết Giới, giải cứu cư dân, tiếng chuông lắng xuống.','Mạng lưới ký hiệu liên kết các vùng đất được Haruka phát hiện.'],1,['ring','arc-1-1','forest'],'Bổ sung biên tập'),
('red-heaven','Red Heaven','Địa lý','Thành phố cát và gió.',['Juuga thuộc đội kỵ binh cấp cao; Gaku là tông đồ gắn với miền này.'],4,['heaven-government','barbatos']),
('purple-heaven','Dark Purple Heaven','Địa lý','Thành phố lửa và bóng tối.',['Tông đồ: Ashun.'],4,['heaven-government']),
('yellow-heaven','Yellow Heaven','Địa lý','Thành phố đất và mặt trời.',['Tông đồ: Kayo.'],4,['heaven-government']),
('green-heaven','Green Heaven','Địa lý','Thành phố thiên nhiên nhiệt đới.',['Tông đồ: Perica.'],4,['heaven-government']),
('blue-heaven','Light Blue Heaven','Địa lý','Thành phố điện và kim loại.',['Tông đồ: Shuuma, anh trai Juuga.'],4,['heaven-government']),
('orange-heaven','Orange Heaven','Địa lý','Thành phố sa mạc và di tích cổ.',['Tông đồ: Lucas.'],4,['heaven-government']),
('white-heaven','White Heaven','Địa lý','Di tích thiêng nằm giữa sáu Heaven khác.',['Tông đồ: Seiya, anh em song sinh thất lạc của Seijin.'],4,['heaven-government']),
('eval','Hành tinh Eval','Địa lý','Quê hương Haibaru, mang văn hóa võ sĩ đạo.',['Biến cố quê hương định hình con đường của Haibaru.'],5,['haibaru']),
('gavarion','Gavarion Space','Địa lý','Chiến hạm du hành đa nguyên.',['Nơi Dante, Yuusuke, Azura, Koto và Kiko đồng hành.'],5,['federation','part-5']),
('japan-reset','Nhật Bản (2004)','Địa lý','Bối cảnh Part 8 trong vũ trụ Reset.',['TPO chi nhánh Nhật Bản, tổ đội 9775 và bí mật Human Ancient là trung tâm.'],8,['team9775','part-8']),
('mexico-reset','Mexico (2014)','Địa lý','Bối cảnh Part 9 trong vũ trụ Reset.',['Yuuma truy tìm di tích liên hệ Mộ Xác Khải Huyền, cùng Vashco và Azura. Các địa điểm cụ thể của truyện là hư cấu.'],9,['pannora','luna','apocalypse']),
('london-reset','London (2017)','Địa lý','Bối cảnh Huyết Chiến Báu Vật ở Part 10.',['Koyomi, Touma và các người tham gia bị cuốn vào cuộc tranh đoạt bí mật.'],10,['blood-war','part-10'])]: topic(*row)
for row in [
('green-border','Trạm Biên giới Xanh','Địa lý','Trạm tiếp nhận khách tại rìa Rừng ngàn tuổi.',['Trạm được dựng quanh cây cổ thụ; Seln Verdan tiếp nhận thư bảo chứng của Genba. Liora điều phối hội đồng và thư viện.','Chương 13–14: quy định vùng biên, tôn trọng quyền sở hữu và phạm vi khảo sát.'],1,['forest','arc-1-2'],'Bổ sung biên tập V5'),
('root-market','Chợ dưới rễ cây','Địa lý','Khu chợ nhiều tầng giữa rễ của năm cây cổ thụ.',['Nơi giao thương giữa elf, người lùn, thú nhân; có gian thủ công của Brannik, Elin và khu triển lãm ngày hội.','Chương 16–19: Kotoha, Gen, Setsuna và Haruka điều tra hiện vật sai nguồn gốc, sau đó xác minh vụ Đá Giữ Mùa.'],1,['festival','season-stone','arc-1-2'],'Bổ sung biên tập V5'),
('festival','Ngày hội ba tộc','Arc & sự kiện','Lễ hội chia sẻ văn hóa giữa các cộng đồng Rừng ngàn tuổi.',['Ch. 17: đèn giấy, kể chuyện, trao đổi ẩm thực, trưng bày hiện vật. Yuuto làm đèn cùng trẻ nhỏ.','Cuối lễ hội Edris phát hiện sự khác biệt của Đá Giữ Mùa; lời đồn tạo tranh chấp, được xử lý ở ch. 18–19.'],1,['root-market','season-stone','arc-1-2'],'Bổ sung biên tập V5'),
('season-stone','Đá Giữ Mùa','Báu vật','Hiện vật của cộng đồng elf phía nam, giúp nhận biết biến động ma lực tự nhiên.',['Chủ sở hữu là cộng đồng; Edris Vael phụ trách gìn giữ trong năm. Không có khả năng bảo đảm mùa màng bội thu.','Ch. 17: sau lễ hội phát hiện khác biệt; ch. 19: Brannik và Melia xác nhận vật trong hộp là bản sao. Bản gốc chưa tìm thấy, chưa xác định thủ phạm.','Không nên coi vụ mất đá là nguyên nhân duy nhất của lá bạc: Valmora đã báo khó khăn trước lễ hội.'],1,['festival','silver-leaves','valmora','arc-1-2'],'Bổ sung biên tập V5'),
('silver-leaves','Hiện tượng lá bạc','Hệ thống','Sự biến đổi màu và dao động ma lực ở Rừng ngàn tuổi.',['Ch. 14: một khoảng rừng mất màu, đàn hươu đèn mất phương hướng, nhánh cây gãy; người dân và đoàn thợ săn phối hợp bảo đảm an toàn.','Ch. 20: sổ của Asha xác nhận mùa màng ở Valmora đã bị ảnh hưởng trước lễ hội. Mối liên hệ với Đá Giữ Mùa và Nhẫn Kết Giới chưa xác nhận.'],1,['forest','valmora','season-stone'],'Bổ sung biên tập V5'),
('valmora','Valmora','Địa lý','Làng thú nhân phía tây, quê nhà Raku.',['Cư dân: Mira, Toma, Asha, Harel và các hộ trồng trọt. Gặp khó khăn do dao động ma lực tự nhiên và đơn hàng bị hủy sau tranh chấp.','Ch. 20: đoàn Setsuna khảo sát cùng cư dân, ghi nhận vấn đề giao thương riêng với nghiên cứu báu vật, tìm ký hiệu cổ ở Bậc Rễ Cũ.'],1,['silver-leaves','old-root','arc-1-2'],'Bổ sung biên tập V5'),
('old-root','Bậc Rễ Cũ','Địa lý','Nơi cộng đồng Valmora lưu các tấm đá theo dõi ma lực.',['Ch. 20: Haruka phát hiện ký hiệu vòng tròn có đường đứt tương tự Kurogawa. Asha cho phép sao hình để đối chiếu, không mang bản gốc khỏi làng.','Chưa có kết luận về nguồn gốc và mạng lưới liên quan.'],1,['valmora','kurogawa','silver-leaves'],'Bổ sung biên tập V5'),
('ring-assessment','Hồ sơ cấp Thần của Yuuto','Arc & sự kiện','TPO đánh giá Nhẫn Kết Giới ở ch. 11–12.',['Genba, Hiro và Kirisawa xác nhận phản ứng phù hợp tài liệu cấp Thần, nhưng chưa biết giới hạn.','Yuuto được khảo sát có giám sát, không nhận nhiệm vụ độc lập hoặc tự thử năng lực. Hiro nhấn mạnh quyền từ chối và trách nhiệm của người mang vật phẩm.'],1,['ring','tpo','arc-1-1'],'Bổ sung biên tập V5'),
('border-files','Hồ sơ vùng biên thất lạc','Arc & sự kiện','Manh mối nối vụ Kurogawa với Rừng ngàn tuổi.',['Maki tìm phụ lục có các điểm vận chuyển nhưng hồ sơ chính không còn ở kho hiện tại.','Haruka đối chiếu với ký hiệu Kurogawa; nguồn gốc thất lạc và danh tính người nhận chưa xác minh.'],1,['kurogawa','green-border','old-root'],'Bổ sung biên tập V5')]: topic(*row)
# V6: update existing articles without leaving obsolete claims as current facts.
for e in entries:
    if e['id']=='season-stone':
        e['sections'][0]['body'] += ['Ch. 28: bản gốc được tìm thấy và xác minh trong phòng nghiên cứu thuê. Đã trở về cộng đồng phía nam; trách nhiệm liên quan chưa kết luận đầy đủ. Ch. 30: cho phép Melia theo dõi định kỳ.']
    if e['id']=='silver-leaves': e['sections'][0]['body'] += ['Ch. 24–27: ảnh hưởng tới thư viện sống. Ch. 29–30: một chiếc lá trở lại màu xanh, chưa đủ kết luận hồi phục.']
    if e['id']=='arc-1-2': e['sections'].append(sec('Diễn biến V6 ch. 21–30', ['Cứu học sinh; phát hiện TTO; đọc thư viện sống; hoãn hợp đồng khai thác của Varek; đối đầu Kaminari; trả lại Đá Giữ Mùa; hoàn thành bản sao bản đồ; đoàn rời rừng.']))
    if e['id']=='forest': e['sections'][0]['body'] += ['Ch. 30: đoàn rời rừng, Raku ở lại giúp cộng đồng sửa đường.']
for row in [
('living-library','Thư viện sống','Địa lý','Kho lưu giữ ký ức ma lực của Rừng ngàn tuổi.',['Liora và Thalen bảo quản tài liệu gắn với cây trung tâm. Sách phản ứng trước câu hỏi và dấu ấn ma lực, không phán xét đạo đức.','Ch. 24–26: lá bạc và biến động không gian khiến kho đóng tạm; người giữ sách được đưa ra an toàn.'],1,['forest','silver-leaves','six-map'],'Bổ sung biên tập V6'),
('six-map','Bản đồ sáu lục địa','Báu vật','Tài liệu cổ được bổ sung qua nhiều thế hệ; chưa xác nhận là báu vật có quyền năng.',['Ch. 23–29: Liora cho đọc và sao chép có điều kiện. Bản đồ ghi lục địa loài người, vùng bỏ hoang, vùng Quỷ, Rừng ngàn tuổi, đảo Nhân Ngư và Lục địa Đen.','Ký hiệu vùng xám gần giống Kurogawa; ghi chú “không phải cửa” vẫn chưa giải được. Không dùng bản đồ cổ để xác định đường đi hiện đại.'],1,['living-library','black-continent','old-root'],'Bổ sung biên tập V6'),
('boundary-keeper','Người Canh Ranh Giới','Hệ thống','Tên vật thể trong bản ghi thư viện sống, có thể liên hệ Nhẫn Kết Giới.',['Ch. 24: bản dịch cảnh báo “Người giữ ranh giới phải còn nhận ra người ở bên kia ranh giới”. Danh tính và ý nghĩa chưa được xác nhận.','Ch. 26: Yuuto sử dụng kết giới hẹp dưới giám sát để giúp người giữ sách.'],1,['ring','living-library'],'Bổ sung biên tập V6'),
('forest-contract','Tranh chấp hợp đồng bản đồ','Arc & sự kiện','Đề xuất tài trợ đổi lấy quyền khai thác của Varek.',['Ch. 23–25: hội đồng yêu cầu công khai đối tác, hoãn hợp đồng, xem xét phương án chung.','Ch. 28: Varek tạm rút khỏi quyết định, Calen cung cấp lời khai; vụ Đá Giữ Mùa được giải quyết bước đầu.'],1,['season-stone','six-map','arc-1-2'],'Bổ sung biên tập V6'),
('fire-cat-encounter','Cuộc đối đầu Mèo Lửa','Arc & sự kiện','Chương 27: Kaminari xác nhận là thành viên TTO.',['Setsuna ưu tiên người dân, Kaminari rời đi với mẩu thông tin không đầy đủ. Nguyên nhân biến động thư viện chưa xác định.','Ch. 30: Kaminari báo cáo cho người đứng đầu TTO chưa nêu tên.'],1,['tto','living-library','arc-1-2'],'Bổ sung biên tập V6')]: topic(*row)
# V7: published chapters 31–40 and new locations, events, artifacts and institutional concepts.
for e in entries:
    if e['id']=='arc-1-3':e['sections'].append(sec('Diễn biến đã viết ch. 31–40',['TTO họp bảy thành viên; Maki phát hiện sai lệch hồ sơ; họp báo TPO; Kanda cung cấp lời khai; đoàn đến Aster; Zukan nghiên cứu ánh vọng; sự cố Mèo Lửa tại gallery; dự thảo mực bạc; Mion công bố bài điều tra. Các chương 41–48 vẫn là đề cương.']))
    if e['id']=='tto':e['sections'].append(sec('Chương 31–32, 39',['Ryuga muốn thay đổi cách quyền lực được phân phối, Bando đặt câu hỏi về sự đồng ý, Kana bảo vệ vùng bỏ hoang. Bảy thành viên có mục tiêu khác nhau. Hugo duy trì hai vai trò; chưa bị TPO phát hiện.']))
for row in [
('aster-port','Thành phố cảng Aster','Địa lý','Thành phố thương mại với mặt tiền bằng kính và khu chợ ven biển.',['Ch. 35–40: địa điểm điều tra giao dịch di vật. Chi nhánh TPO do nhóm bảo tồn của Serin phối hợp; cộng đồng ven cảng vẫn gặp khó khăn khi truy tìm nguồn gốc hiện vật.','Địa danh hư cấu bổ sung, không phải địa điểm thực.'],1,['aurelia-gallery','arc-1-3'],'Bổ sung biên tập V7'),
('aurelia-gallery','Aurelia Gallery','Địa lý','Phòng trưng bày cổ vật do Celia Dorn quản lý tại Aster.',['Ch. 37: bổ sung nhãn phân biệt giả thuyết và thông tin đã xác minh. Ch. 38: sự kiện gián đoạn bởi hiện tượng Mèo Lửa; chưa xác định nguồn của ký hiệu vòng tròn đứt.'],1,['aster-port','aster-exhibition'],'Bổ sung biên tập V7'),
('light-echo','Ánh vọng ma lực','Hệ thống','Tên mô tả hiện tượng ánh sáng bất thường ở một số di vật.',['Nalia Kress từng nghiên cứu các phản chiếu và sự đổi màu. Zukan tìm bản ghi liên hệ một ký hiệu chưa rõ nguồn. Không phải tên báu vật riêng; chưa biết nguyên nhân.'],1,['aster-port','six-map'],'Bổ sung biên tập V7'),
('aster-emblem','Phù hiệu gia đình Lina','Báu vật','Kỷ vật nghề dẫn đường, chưa xác nhận có ma lực.',['Gia đình Elara cho mượn để trưng bày, sau đó hiện vật chuyển sang bộ sưu tập khác. Ch. 40: tìm thấy hồ sơ tương tự, chưa xác nhận vị trí hiện vật.'],1,['aster-port','aster-exhibition'],'Bổ sung biên tập V7'),
('aster-exhibition','Sự cố trưng bày Aster','Arc & sự kiện','Chương 38: Kaminari tạo hiệu ứng Mèo Lửa làm gián đoạn sự kiện.',['Đoàn giúp khách và nhân viên; Celia tạm dừng sự kiện. Haruka và Kotoha quan sát vòng tròn đứt, chưa biết nguyên nhân. Không có kết luận rằng mọi hiện vật đều có vấn đề.'],1,['aurelia-gallery','tto','arc-1-3'],'Bổ sung biên tập V7'),
('silver-ink','Dự thảo hợp đồng mực bạc','Arc & sự kiện','Chương 39: đề nghị trao đổi tài liệu nghiên cứu giữa Aster và nhóm vùng bỏ hoang.',['Bando, Kana và Zukan trao đổi cùng Nalia, Soren; Ryuga chấp nhận điều kiện sử dụng và ghi nguồn. Chưa ký chính thức. Mực bạc chỉ là mực ghi chép, không có năng lực ma pháp.'],1,['light-echo','tto','aster-port'],'Bổ sung biên tập V7'),
('fourth-office','Phòng quản lý số bốn','Tổ chức','Đơn vị quản lý hồ sơ của TPO, nơi Maki và Hugo làm việc.',['Ch. 33, 40: Nozomi, Maki đối chiếu thời điểm lưu và phụ lục Aster. Nori chưa bị xác định có lỗi. Hiro yêu cầu giữ bản gốc và đánh giá độc lập.'],1,['tpo','border-files','arc-1-3'],'Bổ sung biên tập V7'),
('mion-investigation','Người mua phép màu và những người bị bỏ lại','Arc & sự kiện','Bài điều tra của Mion xuất bản tại chương 40.',['Ghi nhận các vấn đề về nguồn gốc di vật tại Aster và bí danh Shigure. Không khẳng định mọi giao dịch trái luật hay Shigure thuộc TTO.'],1,['aster-port','fourth-office','arc-1-3'],'Bổ sung biên tập V7')]:topic(*row)
# V8: stable old article IDs, additional entries and curated long-form editorial articles.
for e in entries:
    if e['id']=='arc-1-3':
        e['sections']=[x for x in e['sections'] if x['title']!='Diễn biến đã viết ch. 31–40']+ [sec('Diễn biến ch. 31–40','TTO họp; đoàn tới Aster; Kanda cung cấp lời khai; Zukan nghiên cứu ánh vọng; Mion công bố bài điều tra về thị trường di vật.'),sec('Diễn biến ch. 41–48','Genba lập nhóm đánh giá độc lập. Setsuna gặp Ryuga ở cầu Đông. Haruka bảo vệ quyền lựa chọn của cư dân. Kanda từ chối bán đồng hồ gia đình Venn. Biến động dưới mưa không tạo kết quả thắng thua. Hugo vẫn giữ bí mật. Đoàn bàn giao hồ sơ và rời Aster theo lời cầu viện của Neris.')]
    if e['id']=='arc-1-4':e['sections'].append(sec('Đã viết ch. 49–50','Đoàn đi tàu Hương Triều, gặp Kelsa và thợ săn độc lập, tới Selvara, giúp cư dân Nacre và nghe truyền thuyết Trái Tim Thủy Triều. Cuộc tái ngộ Hajime chính thức ở chương 51 theo đề cương.'))
for row in [
('east-bridge','Cầu Đông Aster','Địa lý','Cây cầu nối khu cảng cũ và quảng trường, địa điểm cuộc gặp đầu giữa Setsuna và Ryuga.',['Ch. 42: hội đồng Aster tổ chức đối thoại gần cầu. Leona trình bày yêu cầu của cư dân vùng bỏ hoang. Hai phe bất đồng về quyền quyết định tương lai, không có đấu tay đôi. Ch. 45: Ryuga rời khu vực sau biến động ma lực.'],1,['aster-port','arc-1-3','tto'],'Bổ sung biên tập V8'),
('independent-review','Nhóm đánh giá độc lập Aster','Tổ chức','Được Genba lập để xem xét hồ sơ và lời khai về di vật.',['Ameda Corin, Malik Deren và các đầu mối địa phương phối hợp với Maki, Hiro, Serin. Nhóm bảo vệ thông tin nhân chứng, phân biệt sai lệch dữ liệu với kết luận trách nhiệm. Ch. 48: việc xem xét tiếp tục sau khi đoàn rời Aster.'],1,['tpo','fourth-office','aster-port'],'Bổ sung biên tập V8'),
('venn-clock','Đồng hồ gia đình Venn','Báu vật','Kỷ vật không xác nhận có ma lực, từng được Kanda mua qua trung gian.',['Ch. 44: Elara nhận ra đồng hồ cũ, hồ sơ chưa xác nhận quyền chuyển nhượng. Kanda từ chối đề nghị mua và đồng ý lưu giữ trung lập. Khác với phù hiệu gia đình chưa tìm thấy.'],1,['aster-emblem','aster-port'],'Bổ sung biên tập V8'),
('aster-rain','Biến động ma lực dưới mưa','Arc & sự kiện','Ch. 45: phản chiếu hư cấu biến đổi tại Aster.',['Setsuna và Ryuga có một cuộc chạm trán ma lực, không phân thắng bại. Yuuto bảo hộ phạm vi hẹp, Haruka, Kotoha và Serin hỗ trợ cư dân. Nguyên nhân chưa được xác minh.'],1,['light-echo','east-bridge','ring'],'Bổ sung biên tập V8'),
('huong-trieu','Tàu Hương Triều','Địa lý','Tàu vận chuyển do Maera Sol điều hành.',['Ch. 49–50: đưa đoàn từ Aster tới Selvara, dừng ở trạm nổi; Yuuto nghe về cách gọi địa danh và bài ca thủy triều.'],1,['aster-port','selvara','arc-1-4'],'Bổ sung biên tập V8'),
('selvara','Selvara','Địa lý','Khu cảng của Đảo Nhân Ngư, tiếp nhận đoàn TPO.',['Ch. 50: Neris và Salia Mer đón đoàn, giải thích biến động ma lực và tình hình nhu yếu phẩm. Có nhà tư liệu và các đầu mối hỗ trợ địa phương.'],1,['nacre','tide-heart','arc-1-4'],'Bổ sung biên tập V8'),
('nacre','Làng Nacre','Địa lý','Làng ven vùng nước nông thiếu nước ngọt do vận chuyển bị gián đoạn.',['Ch. 50: Lume tổ chức phân phối, Talo đồng hành Yuuto, Miro giới thiệu vật giữ nhịp bài ca không có ma lực. Đoàn hỗ trợ cư dân trước khi khảo sát di vật.'],1,['selvara','tide-heart','arc-1-4'],'Bổ sung biên tập V8'),
('tide-heart','Trái Tim Thủy Triều','Báu vật','Tên xuất hiện trong truyền thuyết địa phương. Chưa xác nhận là báu vật có thật.',['Các bản kể mô tả chuông, đá hoặc giọng hát, liên hệ nhịp dòng nước sau biến cố cổ. Neris đề nghị đối chiếu bản ghi gốc. Chưa biết hình dạng, năng lực hoặc mối liên hệ với ký hiệu Aster.'],1,['selvara','nacre','six-map'],'Bổ sung biên tập V8')]:topic(*row)
# V9: chapters 51–60, newly established narrative only; future outline remains separate.
for e in entries:
    if e['id']=='arc-1-4':
        e['sections']=[z for z in e['sections'] if z['title']!='Đã viết ch. 49–50']+[sec('Diễn biến ch. 49–60',['Ch. 49–50: đoàn tới Selvara, hỗ trợ Nacre, tìm hiểu truyền thuyết. Ch. 51–52: gặp Hajime, Yuu và Shinkou; Maurel Dast đề nghị khảo sát nhưng chưa thống nhất quyền chuyển giao. Ch. 53–54: hỗ trợ Serein và những người đi biển; hai thành viên hội tự do giúp Laris ghi lại tên người thân. Ch. 55–56: kho vỏ sò và đoàn Hiro; Yuuto học cách đánh giá giới hạn của kết giới. Ch. 57–58: lễ tưởng niệm, quá khứ Meret và yêu cầu xem xét hồ sơ. Ch. 59: hội tự do dừng phần hợp đồng tranh chấp. Ch. 60: biến động biển màu tím, hợp tác cứu trợ; chưa xác minh nguồn gốc. Ch. 61–65 vẫn là đề cương.'])]
    if e['id']=='free-hunters':e['sections'].append(sec('Selvara, ch. 49–60','Các nhóm độc lập có cả nhiệm vụ nhận thù lao và hỗ trợ tự nguyện. Hajime, Yuu, Shinkou không đại diện cho mọi thợ săn độc lập; phần hợp đồng Maurel bị dừng do chưa thống nhất quyền chuyển giao. Hợp tác với TPO dưới điều phối địa phương.'))
    if e['id']=='tide-heart':e['sections'].append(sec('Ch. 51–60','Kho vỏ sò lưu nhiều bản kể khác nhau. Bản tổng hợp của quỹ mô tả hiện vật như thể đã xác nhận, nhưng chưa có trích dẫn rõ; chưa biết nó có thật hay liên hệ trực tiếp với dị tượng.'))
    if e['id']=='selvara':e['sections'].append(sec('Ch. 51–60','Quán Beren, nhà tư liệu, kho vỏ sò và nhà lưu niệm mũi bắc. Hội đồng Salia chủ trì họp với quỹ, hỗ trợ lễ tưởng niệm và điều phối các nhóm trong biến động biển.'))
    if e['id']=='mermaid':e['sections'].append(sec('Ch. 49–60','Đảo có nhiều cộng đồng với ngôn ngữ, nghề nghiệp, cách lưu ký ức khác nhau; Selvara là cảng tiếp nhận, Nacre thiếu nước ngọt, Serein chịu gián đoạn nghề rong phát sáng. Chưa xác minh nguồn biến động.'))
for row in [
('beren-tavern','Quán Beren','Địa lý','Quán ăn tại Selvara, nơi Setsuna tái ngộ Hajime.',['Ch. 51: Hajime trả khoản nợ bảy đồng bạc; ch. 57: chủ quán làm bánh cho lễ tưởng niệm.'],1,['selvara','arc-1-4'],'Bổ sung biên tập V9'),
('serein-village','Làng Serein','Địa lý','Làng ven biển sống một phần bằng nghề rong phát sáng.',['Ch. 53: Orina điều phối phân phối, Vela và Pio kể khó khăn. Ch. 54: các nhóm hỗ trợ một thuyền bị dị tượng đánh lạc hướng. Không đồng nhất với nhân vật Serein ở Vùng đất Quỷ.'],1,['mermaid','selvara','arc-1-4'],'Bổ sung biên tập V9'),
('shell-archive','Kho vỏ sò Selvara','Địa lý','Kho lưu ký ức bằng vỏ sò và bản chép.',['Ch. 55: Orelle và Talien giới thiệu âm vang, những bản dịch khác nhau, ghi chép cổ về hình ảnh đèn ở nhiều vị trí. Các bản ghi cần đối chiếu bối cảnh và nguồn, không phải chứng minh quyền năng.'],1,['tide-heart','selvara','living-library'],'Bổ sung biên tập V9'),
('meret-incident','Biến cố thung lũng Meret','Arc & sự kiện','Biến cố quá khứ ảnh hưởng quyết định rời TPO của Hajime.',['Ch. 57: Hajime kể đội khảo sát từng gửi đề nghị cứu trợ, Minato Rei không trở về. Ch. 58: Maki và Kurata tìm mục lục, xác nhận tiếp nhận đề nghị nhưng chưa xác minh trách nhiệm cuối cùng.'],1,['tpo','free-hunters','arc-1-4'],'Bổ sung biên tập V9'),
('maritime-contract','Tranh chấp hợp đồng hàng hải','Arc & sự kiện','Tranh luận về quyền chuyển giao di vật chưa xác nhận.',['Ch. 51–52: Maurel muốn thuê khảo sát, hội đồng không cho khảo sát nhạy cảm. Ch. 59: Hajime, Yuu, Shinkou đề nghị chấm dứt phần hợp đồng tranh chấp, tiếp tục cứu trợ riêng.'],1,['free-hunters','tide-heart','selvara'],'Bổ sung biên tập V9'),
('sea-purple','Dị tượng biển tím','Hệ thống','Hiện tượng phản chiếu và biến động ma lực trong ch. 60.',['Một số trạm phía gần vùng bỏ hoang báo trước Selvara; ánh sáng và âm thanh không đồng nhất, Nhẫn Kết Giới và Excalibur phản ứng nhẹ. Chưa xác nhận nguồn và cơ chế.'],1,['tide-heart','ring','excalibur','arc-1-4'],'Bổ sung biên tập V9')]:topic(*row)

# V10: new localities and events, with references to prose 61–70.
for row in [
('lareth','Lareth','Địa lý','Thành phố đường sắt còn người sinh sống trong khu vực bỏ hoang.',['Ch. 66–70: Enzo dẫn đoàn qua khu dân cư, Tháp Chưa Chạm Đất, trường học, nhà lưu giữ và nhà ga. Nhiều tên phố vẫn được gìn giữ dù bản đồ cũ đã bỏ chúng.'],1,['wasteland','char-1-34','lareth-station'],'Bổ sung biên tập V10'),
('lareth-station','Sân ga Lareth','Địa lý','Ga cũ với những bản lưu hồ sơ đoàn khảo sát TPO.',['Ch. 69: Varen giữ danh mục, lịch tàu và bản sao ghi chép. Mã đoàn được Maki xác nhận có thật ở ch. 70 nhưng vị trí tài liệu chưa rõ. Dị tượng hình ảnh chưa được xác minh.'],1,['lareth','wasteland','ring'],'Bổ sung biên tập V10'),
('varn','Varn','Địa lý','Khu phố có trường học và cửa hàng hình chim trắng.',['Ilva xác nhận cách viết tên Varn, không phải Varan trong bản đồ cũ. Ch. 70, dì Luma của Sio được liên hệ qua đầu mối Ilva.'],1,['lareth','wasteland'],'Bổ sung biên tập V10'),
('free-charter','Điều lệ mới Hội Thợ Săn Tự Do','Arc & sự kiện','Thay đổi quy tắc nội bộ sau vụ Selvara.',['Ch. 63: thành viên thảo luận quyền từ chối công việc, thông tin về cộng đồng, tranh chấp thù lao và cơ chế xem xét nhiều bên. Không phải thỏa thuận gia nhập TPO.'],1,['free-hunters','arc-1-4','char-1-9'],'Bổ sung biên tập V10'),
('lareth-agreement','Thỏa thuận tại Lareth','Arc & sự kiện','Thỏa thuận hạn chế tranh chấp giữa đoàn TPO, Rita và đại diện cộng đồng.',['Ch. 68: Kotoha đề xuất bảo vệ người ngoài cuộc, quyền quản lý di vật và quyền không gia nhập tổ chức. Rita ký trong phạm vi cá nhân, không đại diện toàn TTO.'],1,['lareth','char-1-16','tpo','tto'],'Bổ sung biên tập V10')]:topic(*row)
for e in entries:
    if e['id']=='arc-1-4':e['sections'].append(sec('Kết thúc arc (61–65)','Đoàn dân đảo trở về, Hajime nhận một bữa ăn thay phần thưởng cá nhân, hội sửa điều lệ, Haruka xác định Lareth và cả đội rời Selvara.'))
    if e['id']=='arc-1-5':e['sections'].append(sec('Chương 66–70 đã xuất bản','Enzo dẫn đội tới Lareth; trả kỷ vật, gặp Rita, phát hiện hồ sơ đường sắt, Samehada hỗ trợ cư dân. Chương 71–87 đã có văn xuôi đủ độ dài.'))
    if e['id']=='wasteland':e['sections'].append(sec('Góc nhìn cư dân Lareth','Tên khu vực bỏ hoang không có nghĩa nơi này không có cư dân. Enzo, Ilva, Mira, Maiva và những người khác duy trì trường học, ký ức và mạng lưới liên lạc.'))

# V11: verified prose 71–75; short drafts 76–90 are not full chapters.
for e in entries:
    if e['id']=='arc-1-5':
        e['sections'].append(sec('Chương 71–75 (đủ độ dài)', 'Erena và Mirov cung cấp bản sao hồ sơ Lareth; Maki rà soát; Hugo tự xác nhận vai trò hai mặt và sai phạm hồ sơ; Genba yêu cầu công bố thông tin đã xác minh. Chưa xác định đầy đủ nguyên nhân thảm họa.'))
        e['sections'].append(sec('Chương 76–84 (đủ độ dài)', 'Gen trở lại và cùng Setsuna giúp gia đình Dema ở Meren; Yuuto trải qua hành lang khả thể và tạm ngừng dùng nhẫn. Tại Ordel, hội đồng yêu cầu quyền quản lý phiến đá ký ức, Bando phản đối quyết định đơn phương; Zukan và Haruka đối chiếu dữ liệu. Arven cho xem bản ghi phía bắc, Ren gửi bản chép Kurogawa, Genba yêu cầu tổ đội về trụ sở sau bàn giao. Khi bầu trời Ordel phản chiếu hai cảnh, các phe hỗ trợ cư dân; chưa xác định nguyên nhân.'))
    if e['id']=='arc-1-6':e['sections'].append(sec('Chương 88–90 (đủ độ dài)', 'Hiro hỗ trợ Yuuto nghỉ ngơi; Haruka và Nao ghi nhận hiện tượng của chiếc nhẫn; Genba nhận báo cáo riêng từ Lục địa Đen. Chưa xác nhận liên hệ giữa hai vấn đề.'))
    if e['id']=='lareth':e['sections'].append(sec('Hồ sơ viện nghiên cứu (71–75)', 'Nhà lưu giữ Erena, Mirov và nhân chứng Davel giúp đoàn đối chiếu tài liệu. Các cơ quan từng có nhiều mục tiêu; chưa thể xác định toàn bộ trách nhiệm.'))
    if e['id']=='char-1-15':e['summary'] += ' Ch. 71–75: xác nhận thân phận hai mặt và sai phạm hồ sơ, quyền hạn ở TPO bị đình chỉ.'
    if e['id']=='char-1-19':e['summary'] += ' Ch. 71–75: phối hợp rà soát hồ sơ Lareth và ghi nhận lời khai Hugo.'

# V11.3: verified narrative developments through chapter 104.
for e in entries:
    if e['id']=='arc-1-6':
        e['summary']='Chương 88–105 · Khủng hoảng Nhẫn Kết Giới, Yuuto, Setsuna kế thừa và báo cáo liên lục địa. Toàn bộ arc đã có văn xuôi đủ độ dài đến chương 105.'
        e['related']=list(dict.fromkeys(e['related']+['ring','char-1-1','char-1-3','char-1-45','black-continent']))
    if e['id']=='ring':
        e['sections'].append(sec('V11.3 · Chương 95–101', ['Dị tượng lan ra phòng sinh hoạt; Setsuna tìm Yuuto trong không gian ký ức. Yuuto muốn trở lại với đồng đội nhưng không qua khỏi khủng hoảng.', 'Ở chương 100, chiếc nhẫn rời nơi lưu giữ và tự gắn kết với Setsuna. Chương 101: Nao, Hiro và Haruka đánh giá các phản ứng mới; chưa xác định quyền năng có được chuyển nguyên vẹn hay không.']))
    if e['id']=='black-continent':
        e['related']=list(dict.fromkeys(e['related']+['arc-1-6','arc-1-7','forest','wasteland']))
    if e['id']=='char-1-6':
        e['related']=list(dict.fromkeys(e['related']+['char-1-1','arc-1-6','char-1-7']))
    if e['id']=='char-1-45':
        e['related']=list(dict.fromkeys(e['related']+['ring','arc-1-6','char-1-2']))
    if e['id']=='timeline':
        e['related']=list(dict.fromkeys(e['related']+['arc-1-6','black-continent']))

# V11.4 — new narrative material, with spoilers through chapter 115.
for row in [
('venn','Venn','Địa lý','Thị trấn tiếp nhận dân cư trong đại thảm họa.',['Ch. 109–111: Radel, Talia Venn, Fara và các nhóm địa phương phối hợp với Gen, Kotoha. Gen không qua khỏi biến cố; những người anh hỗ trợ được tiếp nhận.'],1,['arc-1-7','char-1-6','kurogawa'],'Bổ sung biên tập V11.4'),
('six-council','Hội đồng sáu lục địa','Arc & sự kiện','Cuộc họp liên lục địa trong chương 108.',['Genba, Maki, Liora, Neris, Serein, Hajime và các đại diện địa phương thống nhất phối hợp hỗ trợ theo nhu cầu, tôn trọng cộng đồng và di sản.'],1,['tpo','free-hunters','arc-1-7'],'Bổ sung biên tập V11.4'),
('haruka-map','Bản đồ của Haruka','Hệ thống','Hồ sơ tổng hợp quan sát và giả thuyết ranh giới, chương 115.',['Haruka đối chiếu dữ liệu từ sáu lục địa, lời kể của Setsuna, Hiro và ghi chép Excalibur. Giả thuyết ma lực tưởng tượng chưa được kiểm chứng ở quy mô liên lục địa.'],1,['char-1-2','ring','excalibur','arc-1-7'],'Bổ sung biên tập V11.4')]:topic(*row)
for e in entries:
    if e['id']=='arc-1-7':
        e['summary']='Chương 106–132 · Đại thảm họa Lục địa Đen; văn xuôi đã hoàn thiện đến chương 115.'
        e['sections'].append(sec('Chương 105–115 đã xuất bản',['105–108: dị tượng lan tới sáu lục địa, TPO và các cộng đồng tổ chức tiếp nhận, phối hợp qua hội đồng.','109–111: Gen hỗ trợ cư dân Venn, không qua khỏi biến cố; Kotoha tiếp tục gìn giữ ký ức.','112–114: Excalibur hỗ trợ ba ngày đêm trước khi tan vỡ; Hiro sống sót.','115: Haruka tổng hợp dữ liệu, đề xuất giả thuyết ranh giới, chưa xác định phương án cuối cùng.']))
        e['related']=list(dict.fromkeys(e['related']+['venn','six-council','haruka-map','excalibur']))
    if e['id']=='char-1-6':e['sections'].append(sec('Chương 109–111','Gen cùng Kotoha hỗ trợ Venn, có lời hẹn về một chuyến đi bình thường. Anh không qua khỏi biến cố khi bảo vệ cư dân. Kotoha giữ lời hẹn và những kỷ vật, không biến mất mát thành hận thù.'))
    if e['id']=='char-1-5':e['sections'].append(sec('Chương 112–114','Hiro dùng Excalibur trong công tác bảo hộ ba ngày đêm, có đội ngũ hỗ trợ. Thanh kiếm vỡ, anh sống sót và tiếp tục giữ lý tưởng của mình.'))
    if e['id']=='excalibur':e['sections'].append(sec('Sự kiện tan vỡ đã được viết thành văn xuôi','Chương 112–114: Aven, Haruka và Rie ghi lại sự bất ổn của thanh kiếm, các nhóm hỗ trợ chuẩn bị phương án thay thế. Excalibur tan vỡ ngày thứ ba; Hiro trở về cùng đồng đội.'))
    if e['id']=='char-1-2':e['sections'].append(sec('Chương 115','Haruka tổng hợp các quan sát từ sáu lục địa, ghi nhận ma lực tưởng tượng như một giả thuyết về ổn định ranh giới. Cô trao hồ sơ cho Maki để các bên tiếp tục đánh giá.'))
    if e['id']=='black-continent':e['sections'].append(sec('Chương 105–115','Sinh vật lạ xuất hiện bên ngoài vùng vốn được coi là cách biệt. Nguồn gốc chính xác của biến động chưa được xác nhận ở thời điểm chương 115.'))

# V11.5 — narrative updates through chapter 125.
for row in [
('arnel','Arnel','Địa lý','Thành phố ven biển, nơi Haruka phối hợp các cộng đồng ở chương 117–118.',['Irena, Dalen, Bess, Marek và Eila hỗ trợ người dân. Haruka không qua khỏi dị tượng chương 118; các đoàn được tiếp nhận nhờ nỗ lực phối hợp.'],1,['char-1-2','haruka-map','arc-1-7']),
('orel','Orel','Địa lý','Bán đảo và nơi tiếp nhận dân cư trong đại thảm họa.',['Chương 119–122: Mera Dast, Lian, Ressa Orel, Ovin và các nhóm phối hợp với Genba, Hajime, Hiro. Genba không qua khỏi cuộc đối đầu Vua Lục địa Đen; Hajime nhận điều phối tạm thời.'],1,['char-1-4','char-1-9','arc-1-7','black-king']),
('black-king','Vua Lục địa Đen','Hệ thống','Hiểm họa giả tưởng xuất hiện tại Orel, chương 119–121.',['Tên dùng để nhận diện hiện tượng trong báo cáo, dựa trên truyền thuyết; bản chất chưa được xác nhận đầy đủ. Genba đối đầu và không qua khỏi; chưa xác nhận thực thể đã bị đánh bại.'],1,['black-continent','char-1-4','orel','arc-1-7']),
]:
    id,title,cat,summary,body,part,related=row
    add(id,title,cat,summary,part=part,origin='Bổ sung biên tập V11.5',sections=[sec('Diễn biến đã xuất bản',body)],related=related)
for e in entries:
    if e['id']=='arc-1-7':
        e['summary']='Chương 106–132 · Đại thảm họa Lục địa Đen; văn xuôi đã hoàn thiện đến chương 125.'
        e['sections'].append(sec('Chương 116–125 đã xuất bản',['116–118: Setsuna và Haruka chia nhóm sau lời hẹn. Haruka cùng các cộng đồng hỗ trợ Arnel, không qua khỏi biến cố; Maki lưu báo cáo nguyên tên cô.','119–122: Genba đối đầu Vua Lục địa Đen tại Orel và không qua khỏi. Hajime nhận điều phối tạm thời, chưa chính thức kế nhiệm.','123–125: TTO chia rẽ về lý tưởng của Ryuga. Một số người rời nhóm. Setsuna gặp Ryuga; cuộc đối thoại kết thúc khi dị tượng biến chuyển, trước quyết chiến.']))
        e['related']=list(dict.fromkeys(e['related']+['arnel','orel','black-king']))
    if e['id']=='char-1-2':
        e['sections'].append(sec('Chương 116–118',['Lời hẹn một chuyến đi không cần báo cáo. Haruka làm việc cùng các nhóm địa phương tại Arnel; không qua khỏi biến cố ma lực trong chương 118.','Maki bảo toàn báo cáo và ghi nhận đóng góp của Haruka, Marek, Eila cùng những người hỗ trợ.']))
        e['related']=list(dict.fromkeys(e['related']+['arnel','haruka-map']))
    if e['id']=='char-1-4':e['sections'].append(sec('Chương 119–121','Genba đến Orel, giao trách nhiệm điều phối tạm thời cho Hajime, đối đầu Vua Lục địa Đen và không qua khỏi. Kết quả đầy đủ của cuộc đối đầu chưa xác định.'))
    if e['id']=='char-1-9':e['sections'].append(sec('Chương 121–122','Tiếp nhận điều phối tạm thời, đọc thư của Genba và đối thoại với Setsuna. Chưa chính thức trở thành hội trưởng TPO tại thời điểm chương 125.'))
    if e['id']=='char-1-8':e['sections'].append(sec('Chương 123–125','Ryuga thúc đẩy lý tưởng tái định hình thế giới bằng một ý chí, bất đồng với Bando và gặp Setsuna. Cuộc đối thoại chưa phải trận chiến cuối.'))
    if e['id']=='char-1-1':e['sections'].append(sec('Chương 116–125','Chia nhóm với Haruka, nhận tin mất mát ở Selvara và Orel. Gặp Hajime rồi đối thoại với Ryuga; vẫn giữ Nhẫn Kết Giới ở chương 125.'))
    if e['id']=='tto':e['sections'].append(sec('Chương 123–124','Varo và Cera đại diện cho những thành viên muốn rời nhóm hoặc tìm gia đình. Bando yêu cầu bàn giao và tôn trọng hội đồng cư dân; Kana vẫn tin Ryuga. TTO chưa tan rã hoàn toàn ở chương 125.'))
    if e['id']=='black-continent':e['sections'].append(sec('Chương 119–121','Hình thể được gọi là Vua Lục địa Đen xuất hiện ở phía ngoài Orel. Genba không qua khỏi khi đối đầu. Phạm vi hiện tượng thay đổi nhưng không có xác nhận toàn bộ thảm họa đã kết thúc.'))
    if e['id']=='char-3-1':e['related']=list(dict.fromkeys(e['related']+['part-3','char-3-2','char-3-3','char-3-5']))

# V11.6 — narrative updates through chapter 135, preserving the prior records.
for row in [
 ('ryuga-final','Cuộc đối đầu cuối cùng giữa Setsuna và Ryuga','Arc & sự kiện','Ch. 125–130, vùng dị tượng ngoài Ordel.',['Setsuna từ chối những khả thể ký ức giả tưởng và bảo vệ quyền tự quyết của các cộng đồng. Ryuga không chấp nhận dừng ý định của mình; bị đánh bại và qua đời ở ch. 129. Setsuna dùng phần ma lực cuối để giữ lại sự sống ở ch. 130, mất quyền năng.'],1,['char-1-1','char-1-8','ring','arc-1-7']),
 ('tto-hearing','Phiên điều trần hậu TTO','Arc & sự kiện','Ch. 133, giai đoạn xem xét trách nhiệm sau khi TTO tan rã.',['Kana và Bando bị TPO giữ. Kiyose Rina ghi nhận lời khai; Olsa đại diện cư dân Ordel. Chưa có kết luận trách nhiệm cuối cùng; không quy chụp những người từng nhận hỗ trợ của TTO.'],1,['arc-1-8','tto','char-1-10','char-1-11','tpo']),
 ('yuuto-diary','Nhật ký của Sakurai Yuuto','Hệ thống','Ghi chép cá nhân của Yuuto, được bảo toàn trong kho lưu trữ.',['Ch. 135: Ayami Kotoha bàn giao theo thỏa thuận với gia đình, Hoshino Maki phân biệt phần được đồng ý chia sẻ với ghi chép riêng. Không đổi tên tác giả hay biến cuốn sổ thành báo cáo của TPO.'],1,['char-1-3','char-1-7','char-1-19','arc-1-8'])
]:
    id,title,cat,summary,body,part,related=row
    add(id,title,cat,summary,part=part,origin='Bổ sung biên tập V11.6',sections=[sec('Diễn biến đã xuất bản',body)],related=related)
for e in entries:
    if e['id']=='arc-1-7':
        e['summary']='Chương 106–132 · Đại thảm họa Lục địa Đen; đã hoàn thành toàn bộ arc.'
        e['sections'].append(sec('Chương 126–132 đã xuất bản',['126–128: Setsuna và Ryuga đối đầu, các khả thể ký ức hiện ra; Setsuna không chấp nhận thế giới thay thế.','129–130: Ryuga thất bại và qua đời. Setsuna dùng phần ma lực cuối để sống sót, quyền năng biến mất.','131–132: Setsuna tỉnh lại; giai đoạn lan rộng của đại thảm họa chấm dứt, các cộng đồng tiếp tục phục hồi.']))
        e['related']=list(dict.fromkeys(e['related']+['ryuga-final','arc-1-8']))
    if e['id']=='arc-1-8':
        e['summary']='Chương 133–139 · Hậu chiến và di sản. Đã viết 133–135, còn 136–139 ở dạng đề cương.'
        e['related']=list(dict.fromkeys(e['related']+['tto-hearing','yuuto-diary','char-1-9','char-1-5']))
    if e['id']=='char-1-1':e['sections'].append(sec('Chương 126–135','Đánh bại Ryuga, dùng ma lực cuối của Nhẫn Kết Giới để giữ lại sự sống và mất quyền năng. Tỉnh lại ở ch. 131, hồi phục và chuẩn bị lựa chọn hành trình tiếp theo; chưa rời thủ đô.'))
    if e['id']=='char-1-8':e['sections'].append(sec('Kết cục ch. 129','Ryuga từ chối dừng ý định áp đặt tương lai. Setsuna ngăn được hắn, Ryuga không qua khỏi cuộc đối đầu. Không khẳng định hắn đã từ bỏ lý tưởng trước khi qua đời.'))
    if e['id']=='ring':e['sections'].append(sec('Chương 127–130','Chiếc nhẫn phản chiếu ký ức về những người đồng đội. Setsuna từ chối khả thể thay thế hiện tại; dùng phần quyền năng cuối để sống sót ở ch. 130. Ma lực biến mất; cơ chế cụ thể chưa được xác nhận đầy đủ.'))
    if e['id']=='char-1-9':e['sections'].append(sec('Chương 134','Akiyama Hajime chính thức kế nhiệm Gotoh Genba. Cam kết tiếp tục xem xét sai phạm và tôn trọng quyền lựa chọn của Hội Thợ Săn Tự Do; không bắt Yuu hay Shinkou gia nhập TPO.'))
    if e['id']=='char-1-5':e['sections'].append(sec('Chương 131–135','Thăm Setsuna và tiếp tục hỗ trợ cộng đồng sau khi Excalibur vỡ. Chương 135, Hiro tổ chức buổi giới thiệu công việc bảo hộ và nhận trách nhiệm quản lý cấp cao, hướng dẫn thế hệ mới.'))
    if e['id']=='char-1-7':e['sections'].append(sec('Chương 135','Kotoha bàn giao nhật ký Yuuto theo thỏa thuận với gia đình và gặp lại Setsuna trong thời gian anh hồi phục.'))
    if e['id']=='char-1-3':e['related']=list(dict.fromkeys(e['related']+['yuuto-diary']))
    if e['id']=='char-1-19':e['sections'].append(sec('Chương 132–135','Maki tổng hợp báo cáo sáu lục địa, hỗ trợ điều trần và lưu giữ nhật ký Yuuto dưới tên người viết với giới hạn truy cập phù hợp.'))
    if e['id'] in ('char-1-10','char-1-11'):e['sections'].append(sec('Chương 133','Bị TPO giữ trong thời gian xem xét các sai phạm. Trình bày lời khai và tiếp tục chờ kết luận; không gán một bản án cuối cùng chưa được viết.'))
    if e['id']=='tto':e['sections'].append(sec('Hậu quả ch. 129–133','Ryuga không qua khỏi cuộc đối đầu, TTO tan rã; Kana và Bando bị giữ. Những người từng tham gia TTO hoặc nhận hỗ trợ không bị coi là một nhóm phải chịu chung trách nhiệm.'))
    if e['id']=='tpo':e['sections'].append(sec('Chương 133–135','Hajime kế nhiệm Genba, Hiro nhận trách nhiệm quản lý cấp cao; quá trình xem xét sai phạm và hỗ trợ cộng đồng tiếp tục.'))
    if e['id']=='black-continent':e['sections'].append(sec('Chương 132','Giai đoạn lan rộng kết thúc theo báo cáo mới nhất; chưa xác nhận đầy đủ số phận thực thể được gọi là Vua Lục địa Đen hay nguyên nhân toàn bộ dị tượng.'))
    if e['id']=='char-4-1':e['related']=list(dict.fromkeys(e['related']+['part-4','char-4-2','char-4-3','char-4-5','char-4-6']))

# V11.7 — end of Part 1 and opening of Part 2.
add('arvenza','Arvenza','Địa lý','Thị trấn vùng biên có kho lưu giữ đồ vật của cư dân, nhiệm vụ đầu tiên của tổ đội Raido.',2,'Bổ sung biên tập V11.7',sections=[sec('Diễn biến ch.5–6',['Ema Lorne và Soren Ilva phối hợp Kido Fumihiro, Hiro, Rin, Garou và Raido.','Dải sáng được quan sát; Huy hiệu Zeus phản ứng ngắn, chưa xác nhận nguồn gốc. Các gia đình được thông báo về kết quả ban đầu.'])],related=['part-2','supernova','zeus'],link='#read/2/5')
for e in entries:
    if e['id']=='arc-1-8':
        e['summary']='Chương 133–139 · Hậu chiến và di sản. Đã hoàn thành cả 7 chương.'
    if e['id'] in ('arc-1-8','part-1','char-1-1'):
        e['sections'].append(sec('Hồi kết đã xuất bản (136–139)',['Setsuna trả nợ quán mì, rời TPO, thăm Kurogawa và lưu bản sao bản đồ. Các năm lãng du được kể qua thư, lời chứng và ghi chép. Qua đời tuổi 69.','Sau hậu ký, truyện trở lại mốc năm năm sau đại thảm họa để mở Part 2; không phải năm năm sau khi Setsuna qua đời.']))
    if e['id'] in ('part-2','arc-2-1','char-2-1','char-2-2','char-2-3','char-2-4','supernova'):
        e['sections'].append(sec('Diễn biến đã viết (Part 2, ch.1–6)',['Raido gia nhập nhóm Hiro cùng Rin và Garou; gặp lại Akemi và Shou, trao đổi với Taira. Ch.4 giới thiệu đủ 12 Siêu Tân Tinh.','Hajime giao nhiệm vụ Arvenza; nhóm khảo sát dải sáng, chưa xác định nguồn gốc. Các Phase và cuộc xâm lược thuộc mốc sau.']))

# V11.8 — Arvenza and the first Kajuran contact.
add('arvenza-archive','Kho lưu giữ Arvenza','Địa lý','Kho địa phương do Ema và Meria gìn giữ, lưu phiến đĩa, bản đồ và thanh nhớ.',2,'Bổ sung biên tập V11.8',sections=[sec('Chương 7–10',['Soren, Ema và bà Meria trao đổi tư liệu với nhóm Hiro. Các hiện vật tạo hình chiếu về thành phố giữa mây; chưa xác định đầy đủ nguồn gốc.','Hồ sơ của Leston và các đời quản thủ được lưu như lời chứng, phân biệt với dữ liệu đo.'])],related=['arvenza','kajuran','zeus'],link='#read/2/10')
add('arvenza-convergence','Giao hội Arvenza','Arc & sự kiện','Cuộc tiếp xúc ngắn với hình ảnh và tên gọi Kajuran tại chương 16.',2,'Bổ sung biên tập V11.8',sections=[sec('Diễn biến',['Raido cảm nhận nhịp qua Zeus. TPO ghi nhận hình chiếu hai người và âm tiết Kajuran; buổi quan sát kết thúc khi không còn phù hợp để duy trì.','Danh tính hai người chưa được khẳng định; chưa kích hoạt Phase hay mở cuộc xâm lược công khai.'])],related=['arvenza','kajuran','arvenza-archive','supernova'],link='#read/2/16')
for e in entries:
    if e['id'] in ('part-2','arc-2-1','char-2-1','char-2-2','char-2-3','char-2-4','supernova','zeus','kajuran','arvenza'):
        e['sections'].append(sec('Diễn biến đã viết (Part 2, ch.7–16)',['Nhóm Hiro điều tra các vòng sáng, phiến đĩa, bản đồ, thanh nhớ và mảnh vật liệu tại Arvenza. Bảo hộ đoàn xe Vale; Taira và Akemi phối hợp với nhóm.','Tìm thấy âm tiết Kajuran ở hang gió. Ch.16 diễn ra giao hội ngắn, chưa xác định danh tính các bóng người và chưa kích hoạt Phase của Raido.']))
        e['related']=list(dict.fromkeys(e['related']+['arvenza','arvenza-convergence']))
    if e['id']=='char-6-1': e['related']=list(dict.fromkeys(e['related']+['part-6','char-6-2','char-6-3','kajuran']))

# V11.9 — close the first arc, open the Elnor signal investigation.
add('elnor','Elnor','Địa lý','Thị trấn ven biển phía bắc, nơi nhóm Daichi và Hiro đối chiếu dị tượng sau Arvenza.',2,'Bổ sung biên tập V11.9',sections=[sec('Diễn biến ch.23–26',['Natsuki Fuyuno và Kido Fumihiro trực tại trạm quan sát. Kana và Bando hỗ trợ bảo tồn cùng Adela Voss.','Neria cho phép quan sát hiện vật ba đường cong; Orelan kể về đường chân trời hai lớp. Ch.26 có hình chiếu ngắn chưa xác định danh tính.'])],related=['part-2','arc-2-2','arvenza','char-2-18'],link='#read/2/23')
add('tidal-archive-elnor','Nhà lưu dấu thủy triều Elnor','Địa lý','Công trình ghi dấu mùa nước, nay lưu giữ ký ức của người đi biển.',2,'Bổ sung biên tập V11.9',sections=[sec('Công việc bảo tồn',['Adela Voss phụ trách. Các bản sao và hiện vật có điều kiện sử dụng riêng; Kana và Bando đối chiếu ký ức Ordel với dữ liệu Elnor.','Nguồn gốc các ký hiệu vẫn chưa xác định.'])],related=['elnor','arvenza-archive'],link='#read/2/24')
for e in entries:
    if e['id'] in ('part-2','arc-2-1','char-2-1','char-2-2','char-2-3','char-2-4','supernova'):
        e['sections'].append(sec('Diễn biến đã viết (Part 2, ch.17–22)',['Bàn giao Arvenza, đánh giá nhiệm vụ, cuộc gặp mười hai Siêu Tân Tinh và ngày hội học viện. Kenzan mời Daichi đối chiếu dữ liệu phía bắc.','Arc Siêu Tân Tinh đã hoàn thành 22 chương.']))
    if e['id'] in ('part-2','arc-2-2','char-2-18','char-2-12','kajuran','zeus'):
        e['sections'].append(sec('Diễn biến đã viết (Part 2, ch.23–26)',['Daichi và đội Hiro tới Elnor. Kana/Bando trở lại trong vai trò thợ săn theo thỏa thuận bảo tồn. Nhiều trạm ghi nhận dị tượng; chưa xác định nguyên nhân.','Faust xuất hiện từ góc nhìn Kajuran ở ch.26, chưa được tổ đội nhận diện; Larkan và Cross chưa trực tiếp đối đầu.']))
        e['related']=list(dict.fromkeys(e['related']+['elnor','tidal-archive-elnor']))
    if e['id'] in ('char-2-24','char-2-25','char-1-10','char-1-11'):
        e['sections'].append(sec('Trở lại ở Part 2','Ch.24–26: tham gia đối chiếu hiện vật Elnor theo thỏa thuận với hội đồng. Trở lại nghề không xóa trách nhiệm quá khứ.'))
    if e['id']=='char-7-1':e['related']=list(dict.fromkeys(e['related']+['part-7','iron-wall','apocalypse','char-7-2']))

# V12.0: verified revision scenes, with cross-links and source boundaries.
for e in entries:
    if e['id']=='char-2-28':
        e['sections'].append(sec('Lần xuất hiện trong văn xuôi V12.0','Ch.26: Sena đối chiếu ký hiệu với Faust ở gian lưu trữ Kajuran, nhắc rằng hình dạng giống nhau chưa đủ để xác nhận ý nghĩa. Tổ đội Raido chưa biết danh tính Sena.'))
        e['related']=list(dict.fromkeys(e['related']+['char-2-12','kajuran','apollo']))
    if e['id']=='char-2-12':
        e['related']=list(dict.fromkeys(e['related']+['char-2-28','char-6-9','apollo','kajuran']))
    if e['id']=='char-8-1':
        e['related']=list(dict.fromkeys(e['related']+['char-8-2','char-8-6','char-8-7','arc-8-5','arc-8-6','reset']))
    if e['id']=='part-8':
        e['sections'].append(sec('Bìa V12.0','Ảnh Mikage Seijin do người sáng tác cung cấp, được nhúng trong HTML ở trang chủ, thư viện và chi tiết Part 8. Bìa không thay đổi trạng thái xuất bản các chương.'))
        e['related']=list(dict.fromkeys(e['related']+['char-8-1']))
    if e['id'] in ('part-2','arc-2-1','arc-2-2'):
        e['sections'].append(sec('Bản biên tập V12.0','Chương 17–26 được bổ sung cảnh mới về lời chứng của cư dân Arvenza, lịch sử Ordel, sinh hoạt học viện, quyền bảo quản hiện vật Elnor và việc đối chiếu ký hiệu ở Kajuran. Giữ nguyên các mốc và kết thúc của V11.9. Chương 27–36 được viết mới ở V12.1.'))

# V12.1 — Veldran, Keral and Neralis.
add('veldran','Veldran','Địa lý','Thị trấn vùng đồi bên kia vịnh Elnor; thư viện trường học lưu bản đồ và lời chứng về dị tượng.',2,'Bổ sung biên tập V12.1',sections=[sec('Ch.27–30',['Iven Sol nhận bản đồ Elnor không khớp hiện tại. Avel và Lenne đối chiếu hình ảnh trong thư viện; thung lũng xuất hiện hình ảnh mặt hồ và cây cầu chồng lên cỏ khô.','Nhóm Hiro và Chiharu cung cấp thông tin cho cư dân; chưa xác định đây là cổng ổn định.'])],related=['elnor','arvenza-convergence','arc-2-2'],link='#read/2/27')
add('keral','Bờ vực Keral','Địa lý','Di tích gần Asten; Neral Dorn từng ghi nhận hiện tượng ánh sáng trong một lá thư cũ.',2,'Bổ sung biên tập V12.1',sections=[sec('Ch.31–33',['Maki tìm lại hồ sơ, Neral và Tavia cung cấp lời chứng riêng. Nhóm bảo tồn đánh giá di tích.','Dị tượng tiếng chuông xuất hiện cùng các báo cáo từ trạm xa, gây chồng hình cảnh vật; tổ đội hỗ trợ cư dân. Chưa xác định nguyên nhân.'])],related=['veldran','elnor','arc-2-2'],link='#read/2/32')
add('neralis','Trạm quan sát Neralis','Địa lý','Trạm cao nguyên do Celin Varo phụ trách, nơi ghi nhận trao đổi tên gọi giữa Raido và Sena.',2,'Bổ sung biên tập V12.1',sections=[sec('Ch.35–36',['Hiro, Daichi, Kenzan, Taira và nhóm Raido phối hợp với nhân viên trạm. Các quan sát có hình ảnh và âm thanh.','Raido nghe tên Sena và từ Kajuran, lặp lại qua hình chiếu. Chưa hình thành bản dịch chung hoặc xác nhận lối đi vật lý.'])],related=['keral','char-2-28','char-2-12','kajuran'],link='#read/2/35')
for e in entries:
    if e['id'] in ('part-2','arc-2-2','char-2-1','char-2-12','char-2-28','char-2-6','kajuran','apollo'):
        e['sections'].append(sec('Diễn biến V12.1 (ch.27–36)',['Từ Elnor, nhóm tới Veldran và Keral; các hiện tượng chồng hình xuất hiện ở nhiều địa điểm.','Larkan thảo luận với hội đồng Kajuran ở ch.34. Tại Neralis, Sena và Raido bước đầu trao đổi tên qua hình chiếu ở ch.36; chưa có cuộc xâm lược hay Phase.']))
        e['related']=list(dict.fromkeys(e['related']+['veldran','keral','neralis']))
    if e['id']=='part-9':
        e['sections'].append(sec('Bìa V12.1','Bìa Hize Yuuma do người sáng tác cung cấp; giữ tỷ lệ dọc và nhúng trong trang thư viện. Part 9 chưa được hoàn thiện văn xuôi.'))
        e['related']=list(dict.fromkeys(e['related']+['char-9-1']))
    if e['id']=='char-9-1':
        e['related']=list(dict.fromkeys(e['related']+['part-9','char-9-2','char-9-3','char-9-4','reset']))

# V12.2: cập nhật diễn biến đã được viết, giữ nguyên ID Wiki cũ.
for e in entries:
    if e['id'] in ('part-2','arc-2-2','arc-2-3','char-2-1','char-2-8','char-2-9','char-2-28','neralis','kajuran','apollo'):
        e['sections'].append(sec('Diễn biến V12.2 (ch.37–46)',['Các cuộc trao đổi ở Neralis mở rộng từ tên gọi sang quyền sở hữu và sự đồng thuận; Gemoe tham dự quan sát. Dị tượng xuất hiện ở cả hai thế giới khi liên lạc tạm dừng.','Ch.44 xác nhận đoàn Kajuran xuất hiện vật lý, dù TPO chưa chấp thuận chuyến thăm; arc 2 khép lại. Ch.45–46 Gemoe và Rossa xuất hiện, nhưng Raido và Rin chưa chấp nhận so tài. Chưa có Phase hoặc cuộc đối đầu với Cross.']))
        e['related']=list(dict.fromkeys(e['related']+['neralis','arc-2-3']))
    if e['id']=='part-10':
        e['sections'].append(sec('Bìa V12.2','Ảnh Ayakashi Koyomi do người sáng tác cung cấp. Bìa nền trăng đỏ và London, nhúng trực tiếp trong HTML; 112 chương vẫn ở dạng đề cương.'))
        e['related']=list(dict.fromkeys(e['related']+['char-10-1']))

# V12.3: verified chapter 47–56 details and related entries.
add('neralis-overlap','Dị tượng chồng lấn 47–56','Arc & sự kiện','Các hình ảnh Kajuran và sáu lục địa xuất hiện ở nhiều nơi, chưa xác định một nguyên nhân duy nhất.',2,'Bổ sung biên tập V12.3',sections=[sec('Mốc diễn biến',['Ch.47 Homura phản ứng gần Zeus; ch.48 Demian xuất hiện tại Elnor ngoài dự định.','Ch.49–53 hình ảnh công trình cũ và lời chứng Hida gợi ý hiện tượng đã tồn tại trước các cuộc liên lạc gần đây.','Ch.55 ghi bốn vùng sáng, không xác nhận cả bốn là cổng vật lý. Ch.56 đoàn Veyran và Lethis tới Neralis theo quyết định hội đồng.'])],related=['neralis','veldran','apollo','arc-2-3'])
add('rin-rossa-exchange','Giao lưu Phong Kiếm tại Neralis','Arc & sự kiện','Buổi giao lưu tự nguyện ch.50 giữa Tomaru Rin và Rossa, kết thúc sớm khi xuất hiện dị tượng.',2,'Bổ sung biên tập V12.3',sections=[sec('Kết quả',['Hai người biểu hiện ma lực, quan sát dải sáng màu lam; một hành lang trắng xuất hiện ngoài dự kiến.','Cả hai chủ động dừng. Không có kết quả thắng thua hoặc xác nhận nguồn gốc hiện tượng.'])],related=['char-2-2','char-2-9','neralis','arc-2-3'])
updates123={
'part-2':'Ch.47–56: Rokuso tới Neralis, Demian xuất hiện ở Elnor, Tengen liên lạc qua hình chiếu. Rin/Rossa giao lưu có giới hạn, Raido/Gemoe chưa đấu; Kenzan tìm thấy lời chứng về dị tượng cũ. Larkan tiếp tục hiện diện. Đoàn Veyran/Lethis xuất hiện ch.56, Cross chỉ xuất hiện ở Kajuran; chưa kích hoạt Phase.',
'arc-2-3':'Ch.47–56 mở rộng Thất Tinh, xung đột hội đồng và các địa phương chịu dị tượng. Cross chưa đối đầu trực tiếp Raido.',
'char-2-1':'Ch.47–56: Raido nhận diện thêm Thất Tinh, từ chối bị xem như vật mẫu; Zeus có phản ứng chưa rõ nguyên nhân. Cậu chưa có Phase, chưa gặp Cross.',
'char-2-2':'Ch.50: giao lưu với Rossa, cả hai dừng khi thấy hành lang dị tượng. Ch.56 hỗ trợ nhân viên Neralis, không có kết quả đấu thắng thua.',
'char-2-3':'Ch.53: cùng Kenzan và Maki xem tài liệu từ thời Genba, phỏng vấn Hida, sửa giả thuyết về ký hiệu. Ch.55–56 phối hợp Celin và Hiro.',
'char-2-5':'Ch.49,54 Cross được nhắc tới nhưng không tham dự cuộc họp; ch.56 có cảnh riêng ở Kajuran với văn kiện hội đồng và ký ức Maru. Chưa gặp Raido.',
'char-2-6':'Ch.54: không chấp nhận tạm dừng toàn bộ việc tiếp xúc dù có bất đồng. Ch.56 duy trì hiện diện đoàn Kajuran tại Neralis.',
'char-2-12':'Ch.47–56: Faust (nữ theo concept) duy trì Apollo, ghi nhận Demian xuất hiện sai địa điểm và cảnh báo về giới hạn cổng; chưa kết luận nguồn gốc các dị tượng.',
'char-2-20':'Ch.53: Kenzan tìm được lời chứng Hida về Veldran, xác nhận ký hiệu có thể là dấu phân loại tư liệu. Không khẳng định mọi dị tượng do Apollo.',
'char-2-21':'Ch.52: Taira phối hợp Akemi, Daichi, Shou và Demian tại Veldran; không có cuộc đua hay trận thắng thua mới.',
'char-2-28':'Sena chuyển ngữ cuộc họp Thất Tinh và lưu ý kiến bất đồng; ch.56 giữ nguyên nội dung quyết định của Larkan khi gửi TPO.',
'char-2-29':'Orven phối hợp chuyển ngữ tại Neralis, đối diện các yêu cầu mới của hội đồng và đoàn Veyran/Lethis.',
'kajuran':'Ch.47–56: các thành viên Thất Tinh có quan điểm khác nhau; nhiều nơi ở Kajuran cũng ghi nhận hình ảnh chồng lấn. Không quy toàn bộ cư dân về một quan điểm.',
'apollo':'Demian xuất hiện sai địa điểm; một số vùng sáng xuất hiện ngoài hoạt động đang duy trì. Faust cảnh báo, không xác nhận mọi vùng sáng là cổng vật lý.',
'zeus':'Phản ứng với năng lượng Homura, Gemoe và hình ảnh các cột đá chưa rõ nguyên nhân. Chưa kích hoạt Phase.',
'elnor':'Ch.48: Demian xuất hiện ngoài dự định, Daichi/Akemi/Shou hỗ trợ trao đổi; Tera và Adela tham gia ghi nhận.',
'veldran':'Ch.52: Taira cùng đoàn hỗ trợ cư dân khi hình ảnh mặt hồ và kiến trúc Kajuran chồng lên địa hình; ch.53 có lời chứng cũ của Hida.',
'neralis':'Ch.47–56: xuất hiện Rokuso, giao lưu Rin/Rossa, trao đổi Tengen và Gemoe, quan sát vùng sáng mới và tiếp nhận Veyran/Lethis. Chưa xác định nguồn gốc dị tượng.'
}
for e in entries:
    if e['id'] in updates123:
        e['sections'].append(sec('Diễn biến V12.3 (ch.47–56)',updates123[e['id']]))
        e['related']=list(dict.fromkeys(e['related']+['neralis-overlap','arc-2-3']))
    if e['id'] in ['char-2-8','char-2-9','char-2-10','char-2-11','char-2-13']:
        e['related']=list(dict.fromkeys(e['related']+['kajuran','part-6','char-2-6','neralis']))

# V12.4: verified developments in ch.57–66.
add('elnor-exhibition','Triển lãm hiện vật Elnor','Arc & sự kiện','Cuộc rà soát triển lãm của Tatsumi En trong ch.58, phân biệt vật thật, bản sao và giả thuyết.',2,'Bổ sung biên tập V12.4',sections=[sec('Diễn biến',['Chiharu phỏng vấn En; Garou, Akemi và Daichi kiểm tra mô tả hiện vật. Neria phản đối dùng hình ảnh gia đình chưa được phép. Lysa sửa bảng giới thiệu.','Demian nhận ra nét hoa văn tương tự, không xác nhận nguồn gốc mọi hiện vật. Triển lãm tạm hoãn để rà soát.'])],related=['elnor','char-2-3','char-2-18','char-2-31'])
add('bell-corridor','Hành lang của những chiếc chuông','Arc & sự kiện','Dị tượng tại nhà quan sát cổ Neralis cuốn Raido và Cross vào không gian chồng lấn ở ch.65–66.',2,'Bổ sung biên tập V12.4',sections=[sec('Diễn biến',['Hình ảnh khu vườn Kajuran và các địa điểm loài người chồng lấn; Cross nhận ra tiếng chuông và bóng người giống Maru nhưng chưa có căn cứ xác nhận đó là Maru thật.','Raido từ chối sử dụng Zeus theo yêu cầu chưa rõ hậu quả; hai người đối đầu bằng ma lực giả tưởng, Cross bộc lộ sự tiến hóa. Rin, Garou, Rossa, Sena, Hiro, Faust và Tengen duy trì liên lạc. Hai người cùng trở về, chưa phân thắng bại.']),sec('Giới hạn canon','Chưa hợp nhất, chưa Phase 1; nguồn gốc dị tượng còn mở.')],related=['neralis','char-2-1','char-2-5','char-2-7','apollo','zeus','arc-2-3'])
updates124={
'part-2':'Ch.57–66: Cross tới Neralis và gặp Raido, Larkan trực tiếp trao đổi với Hajime, dị tượng Veldran kéo dài. Raido và Cross đối đầu trong hành lang rồi cùng trở về, chưa phân thắng bại, chưa hợp nhất.',
'arc-2-3':'Ch.57–66: Cross và Larkan xuất hiện trực tiếp, tiếp tục bất đồng về Zeus. Ch.65–66 có cuộc đối đầu đầu tiên trong hành lang; chưa có kết quả cuối.',
'char-2-1':'Ch.59 gặp Cross; ch.60 dừng cuộc đua với Gemoe khi dị tượng xuất hiện; ch.62–64 tự quyết định giới hạn khảo sát Zeus; ch.65–66 đối đầu Cross và trở về, chưa kích hoạt Phase.',
'char-2-5':'Ch.57 hồi tưởng Maru; ch.59 đến Neralis; ch.65–66 bộc lộ tiến hóa trong hành lang, cùng Raido trở về; chưa hợp nhất.',
'char-2-6':'Ch.62 đề nghị khảo sát Zeus; ch.64 tới Neralis, gặp Hajime; ch.66 tiếp tục yêu cầu nghiên cứu.',
'char-2-2':'Ch.61 trao đổi với Rossa; ch.65–66 duy trì liên lạc với Raido, đưa cuốn sổ vào hình chiếu.',
'char-2-3':'Ch.58 rà soát triển lãm; ch.61–66 đối chiếu dữ liệu, dùng cuốn sổ Raido như lời nhắn.',
'char-2-4':'Ch.58 hỗ trợ kiểm tra triển lãm; ch.63 cùng Taira, Shou hỗ trợ Veldran và ghi nhận bản vẽ Avel.',
'char-2-7':'Ch.57,61,65–66: xuất hiện trong hồi tưởng hoặc hình ảnh giống ký ức. Không xác nhận Maru còn sống hay hồi sinh.',
'char-2-8':'Ch.60 giao lưu tốc độ với Raido, dừng giữa chừng vì dị tượng, chưa có kết quả chính thức.',
'char-2-9':'Ch.61 trao đổi với Cross, Rin và Akemi; ch.65–66 hỗ trợ liên lạc với Cross.',
'char-2-12':'Ch.57–66 tiếp tục điều phối Apollo, phân biệt dị tượng tự xuất hiện với lần mở cổng; hỗ trợ duy trì liên lạc trong hành lang.',
'char-2-13':'Ch.57–61 cho Cross xem tài liệu khu vườn cũ, phân biệt ký ức với chứng cứ; ch.66 gọi Cross trở lại với hiện tại.',
'zeus':'Ch.65–66 phản ứng trong hành lang chồng lấn khi tiếp xúc ma lực Cross, chưa xác định nguyên nhân, chưa Phase.',
'neralis':'Ch.59–64 tiếp nhận Cross và Larkan; ch.65–66 hai người bị cuốn vào dị tượng rồi trở về.',
'elnor':'Ch.58 rà soát triển lãm, Neria xác nhận chưa cho phép sử dụng hình ảnh; Demian cung cấp bản vẽ.',
'veldran':'Ch.63 hai mùa xuất hiện kéo dài, Taira và Akemi phối hợp cư dân và phía Kajuran.'}
for e in entries:
    if e['id'] in updates124:
        e['sections'].append(sec('Diễn biến V12.4 (ch.57–66)',updates124[e['id']]))
        e['related']=list(dict.fromkeys(e['related']+['bell-corridor','arc-2-3']))

# V12.5: narrative changes, separately identified from concept spoilers.
add('shorai-tai','Shorai-Tai — Phase 1','Hệ thống','Hình thái đầu tiên của Raido sau khi Cross tồn tại trong cậu; xuất hiện ở ch.72.',2,'Concept gốc · Bổ sung biên tập V12.5',sections=[sec('Trạng thái hiện tại','Ch.72: xuất hiện đầy đủ lần đầu tại Neralis; ch.74–76 chỉ ghi nhận dấu hiệu một phần. Raido vẫn tự kiểm soát, chưa kích hoạt Phase 2–4.')],related=['raido-phases','zeus','char-2-1','char-2-5','arc-2-4'],link='#read/2/72')
add('minoa','Minoa','Địa lý','Khu dân cư ngoài thủ đô; xuất hiện ở chương 75 với dị tượng mái vòm.',2,'Bổ sung biên tập V12.5',sections=[sec('Đời sống','Khu chợ, nhà sinh hoạt chung và các gia đình từ vùng khác chuyển tới sau đại thảm họa. Sumi phụ trách nhà sinh hoạt chung; Harun và Umi cung cấp các góc nhìn khác nhau.'),sec('Dị tượng','Akemi, Kyou và Kazui ghi nhận mái vòm lạ. Garou và Raido hỗ trợ từ trụ sở; Cross nhận ra nét giống kiến trúc Kajuran, chưa xác nhận nguồn gốc.')],related=['part-2','arc-2-4','char-2-4'],link='#read/2/75')
add('cross-coexistence','Sự hợp nhất Raido – Cross','Arc & sự kiện','Bước ngoặt ch.69–70: Cross thất bại rồi tồn tại trong Raido.',2,'Concept gốc · Bổ sung biên tập V12.5',sections=[sec('Sự kiện','Raido đánh bại Cross trong vùng chồng lấn ch.69. Ch.70 Cross xác nhận dùng tiến hóa để tồn tại trong Raido; hai người có thể trò chuyện trong nhận thức. Không xác định cơ chế tách ra.'),sec('Phân biệt','Không phải sự kiện bản ngã bóng tối của Yuuto. Raido vẫn kiểm soát cơ thể trong ch.70–76.')],related=['char-2-1','char-2-5','arc-2-4','shorai-tai'],link='#read/2/70')
updates125={
'part-2':'Ch.67–69 Raido đánh bại Cross trong dị tượng, kết arc 3. Ch.70–76 mở arc 4: Cross tồn tại trong Raido; Shorai-Tai xuất hiện ở ch.72, chưa tái hiện hoàn chỉnh sau đó.',
'arc-2-3':'Ch.67–69 giao lưu Raido–Cross chuyển thành biến cố không gian; Raido thắng, Cross biến mất, kết thúc arc.',
'arc-2-4':'Ch.70–76: hai ý chí cùng tồn tại, Shorai-Tai thức tỉnh, tổ đội trở về thủ đô và đối diện yêu cầu mới của Kajuran. Tại V12.5, ch.77–91 chưa có văn xuôi; xem cập nhật V12.6 bên dưới.',
'char-2-1':'Ch.69 thắng Cross; ch.70 biết Cross tồn tại trong nhận thức. Ch.72 kích hoạt Shorai-Tai lần đầu. Ch.74–76 mới ghi nhận hoa văn một phần, tiếp tục giữ quyền kiểm soát.',
'char-2-5':'Ch.69 thất bại, ch.70 thừa nhận đã dùng năng lực tiến hóa để tồn tại trong Raido. Ch.71–76 trò chuyện và gửi lời tới bạn cũ, hỗ trợ nhận biết một số nét kiến trúc; chưa tự kiểm soát cơ thể Raido.',
'char-2-6':'Ch.69–72 muốn khảo sát tình trạng mới. Ch.76 yêu cầu đại diện và quyền tiếp cận dữ liệu, TPO từ chối phạm vi không giới hạn.',
'char-2-2':'Ch.72 nhận ra dấu hiệu Shorai-Tai; ch.74 cùng Hiro và Garou theo dõi buổi đánh giá.',
'char-2-3':'Ch.70–76 lưu ghi chép về hai ý chí và hoa văn; phối hợp Nao và Kenzan, hỗ trợ nhóm Minoa.',
'char-2-4':'Ch.75 dẫn tuyến khảo sát Minoa cùng Kyou và Kazui; phối hợp từ xa với Garou và Raido.',
'char-2-8':'Ch.71 nói chuyện với Cross qua Raido; chưa có kết quả mới cho cuộc đua Gemoe–Raido.',
'char-2-9':'Ch.69 yêu cầu dừng giao lưu khi dị tượng xảy ra; ch.71 nhận lời giữ bản vẽ Cross; ch.76 phản đối coi TPO là người quyết định thay Raido.',
'char-2-12':'Ch.69 duy trì liên lạc qua Apollo; ch.70–76 chưa xác định cách tách Cross hoặc tác động của việc đi qua Apollo.',
'char-2-13':'Ch.70 xác minh lời Cross về bản vẽ; ch.73 trở về Kajuran; ch.76 yêu cầu tôn trọng quyền quyết định của cả hai.',
'zeus':'Ch.72 xuất hiện Phase 1 với hoa văn xanh trắng; những dấu hiệu sau đó chưa tái hiện hoàn chỉnh, không xác định mức tăng sức mạnh.',
'raido-phases':'Ch.72 xác nhận Phase 1 xuất hiện; Phase 2–4 vẫn là spoiler concept, chưa diễn ra đến ch.76.',
'neralis':'Ch.67–69 tổ chức giao lưu; dị tượng mặt trời giả và biến cố Raido–Cross. Ch.70–73 chăm sóc Raido rồi đội Hiro trở về thủ đô.',
'kajuran':'Ch.76 chương trình nghiên cứu mới của Larkan gặp phản đối về phạm vi quyền hạn; chưa có thỏa thuận mới với TPO.'}
for e in entries:
    if e['id'] in updates125:
        e['sections'].append(sec('Diễn biến V12.5 (ch.67–76)',updates125[e['id']]))
        e['related']=list(dict.fromkeys(e['related']+['shorai-tai','cross-coexistence','arc-2-4']))

# V12.6: narrative changes and new localities.
add('selencao','Đồng cỏ Selen','Địa lý','Khu vực nối các cộng đồng với Veldran, nơi xuất hiện dị tượng trắng ở ch.84.',2,'Bổ sung biên tập V12.6',sections=[sec('Sự kiện','Hình ảnh giống tuyết trắng xuất hiện dù không có tuyết thật; các đoàn xe tạm dừng, Kido Fumihiro cùng Taira, Rin và Raido hỗ trợ trao đổi thông tin. Faust ghi nhận một vùng đồng cỏ Kajuran cùng xuất hiện hình ảnh đoàn xe. Chưa rõ nguyên nhân.'),sec('Nhân vật','Leni Hart, Barto và các nhóm hỗ trợ địa phương góp phần vào việc tiếp nhận và trao đổi thông tin.')],related=['part-2','arc-2-4','char-2-21','char-2-27'],link='#read/2/84')
add('kajuran-lower-ruin','Công trình tầng thấp Kajuran','Địa lý','Công trình cổ có mái vòm, bậc thềm và chiếc chuông, được rà soát ở ch.82–86.',2,'Bổ sung biên tập V12.6',sections=[sec('Lịch sử chưa đầy đủ','Chương trình bảo tồn từng tạm ngừng; Navel, Riven, Velora và Tengen tìm lại danh sách và bản vẽ của Sael. Chưa xác nhận nguồn gốc mảnh đá TPO đang giữ.'),sec('Dị tượng','Ch.86 ghi nhận mái vòm và hình khối giống sinh vật bằng đá xuất hiện ở cả công trình lẫn học viện TPO. Apollo không mở cổng; chưa xác định bản chất hình ảnh.'),sec('Manh mối','Cuối ch.86 Velora tìm bản vẽ có chuông và hai đường cong; chú thích còn đọc được một phần nói về những con đường không gặp nhau vẫn có thể nghe thấy nhau.')],related=['kajuran','bell-echoes','arc-2-4','char-2-13','char-2-12'],link='#read/2/82')
add('starlight-collection','Bộ sưu tập ánh sao','Arc & sự kiện','Tatsumi En quảng bá các hộp hiện vật tại thủ đô, một hộp chưa có hồ sơ đầy đủ xuất hiện trong sự cố ch.80.',2,'Bổ sung biên tập V12.6',sections=[sec('Điều tra','Daichi, Kuyou, Shou, Fumi Arai và Chiharu thu thập lời chứng. Một số hiện vật được xác nhận là đồ trang trí; nguồn gốc mảnh đá hình bầu dục chưa được xác định.'),sec('Trạng thái','Mảnh đá được giữ tại kho bảo tồn TPO theo thỏa thuận. Ch.82 và 86 ghi nhận âm thanh, thay đổi màu sắc và hình chiếu. Chưa kết luận En gây ra dị tượng hoặc toàn bộ bộ sưu tập là giả.')],related=['char-2-31','char-2-30','char-2-19','kajuran-lower-ruin'],link='#read/2/80')
add('bell-echoes','Dị tượng tiếng chuông hai thế giới','Arc & sự kiện','Biến cố ch.86 đồng thời tại TPO và Kajuran, có mái vòm và hình khối đá.',2,'Bổ sung biên tập V12.6',sections=[sec('Diễn biến','Hình ảnh mái vòm xuất hiện trên bầu trời, kho bảo tồn và khu vườn học viện. Rin/Akemi phối hợp hỗ trợ; Rossa/Rokuso ghi nhận phía Kajuran. Hoa văn Shorai-Tai xuất hiện khi Raido và Cross nghe tiếng chuông, thấy cánh cửa tâm trí nhưng không mở.'),sec('Giới hạn thông tin','Đến hết chương 86 chưa xác nhận vật thể là sinh vật thật, ký ức hoặc hiện tượng ma lực; chưa xác định mảnh đá hoặc Zeus là nguyên nhân; Phase 2–4 chưa xuất hiện.')],related=['kajuran-lower-ruin','cross-coexistence','shorai-tai','arc-2-4'],link='#read/2/86')
updates126={
'part-2':'Ch.77–86 tiếp nối arc 4: Shorai-Tai tái hiện tự nguyện ch.79, điều tra thương hội, giao lưu Rin–Rossa, đối chiếu công trình tầng thấp, hỗ trợ Selen, hội nghị Hajime–Larkan và dị tượng tiếng chuông. Tại V12.6, Part 2 có 86 chương văn xuôi; xem cập nhật V12.7 bên dưới.',
'arc-2-4':'Ch.77–86: xác lập cách chuyển lời Cross, khảo sát Minoa, Shorai-Tai tái hiện, điều tra hiện vật, ký ức Maru, hỗ trợ Selen, bất đồng hội đồng và dị tượng tiếng chuông. Tại V12.6 có 17/22 chương arc; xem cập nhật V12.7 bên dưới.',
'char-2-1':'Ch.79 tái hiện Shorai-Tai ngoài vùng chồng lấn và tự kết thúc. Ch.84 hỗ trợ Selen không gọi hình thái; ch.86 Shorai-Tai tái hiện khi có dị tượng, Raido giữ quyền kiểm soát.',
'char-2-2':'Ch.81 hoàn thành giao lưu với Rossa, tự chọn kết thúc, không xác định người thắng. Ch.84 hỗ trợ Selen; ch.86 phối hợp Akemi ở học viện.',
'char-2-3':'Ch.79 và 86 ghi nhận hai lần biểu hiện Phase 1 trong điều kiện khác nhau; ch.82 cùng Kenzan đối chiếu mảnh đá và tài liệu Kajuran, chưa kết luận nguyên nhân.',
'char-2-4':'Ch.78 trở lại Minoa; ch.81 trao đổi về Phong Kiếm; ch.85 trình bày ý kiến cư dân, ch.86 hỗ trợ học viện cùng Rin.',
'char-2-5':'Ch.77 tự chọn phần muốn chuyển lời. Ch.83 kể ký ức về Maru và Doki, không xác nhận giấc mơ là ký ức chính xác. Ch.86 nhận thấy cánh cửa tâm trí, không mở; chưa kiểm soát thân thể Raido.',
'char-2-6':'Ch.85 tiếp tục đề nghị mở rộng khảo sát Zeus, chưa được TPO chấp thuận. Ch.86 ghi nhận dị tượng tại công trình tầng thấp, không xác định nguyên nhân.',
'char-2-9':'Ch.81 kết thúc cuộc giao lưu với Rin không có kết quả phân hạng; ch.85–86 nêu lập trường riêng, hỗ trợ công trình tầng thấp.',
'char-2-12':'Ch.78–86 ghi nhận hiện tượng ở Kajuran tương ứng về hình ảnh hoặc thời điểm với các báo cáo TPO; Apollo không mở cổng trong những sự kiện được mô tả.',
'char-2-13':'Ch.78 về khu vườn cũ; ch.82–86 đối chiếu hồ sơ công trình, nhắc giữ riêng lời chứng và giả thuyết.',
'char-2-19':'Ch.80 tham gia kiểm tra hiện vật cùng Daichi và Shou; không dùng Bản Sao Hoàn Hảo với vật chưa rõ tính chất.',
'char-2-20':'Ch.82 đối chiếu hồ sơ Keral và các bản ghi cũ, ch.84–86 cùng Garou tổng hợp dữ liệu.',
'char-2-21':'Ch.84 đánh giá nhận biết dấu hiệu khi di chuyển cùng Raido; hỗ trợ Selen, không xác định người thắng tốc độ.',
'char-2-22':'Ch.85 hội nghị với Larkan; đồng ý trao đổi thông tin ở các địa điểm đã liên lạc, chưa thông qua khảo sát rộng hơn. Ch.86 điều phối TPO.',
'char-2-30':'Ch.80 thu thập lời chứng về bộ sưu tập ánh sao và ghi nhận lời giải thích của En.',
'char-2-31':'Ch.80 mở bộ sưu tập ánh sao, một hộp không hồ sơ đầy đủ xuất hiện khi dị tượng xảy ra. Điều tra vẫn tiếp tục đến ch.86.',
'zeus':'Ch.79 Shorai-Tai xuất hiện đầy đủ tự nguyện, ch.86 tái hiện khi dị tượng xảy ra. Chưa xác nhận nguồn gốc hoặc mức tăng sức mạnh cố định.',
'raido-phases':'Đến ch.86 chỉ có Phase 1, lần đầu ch.72, tái hiện ở ch.79 và trong dị tượng ch.86. Phase 2–4 chưa xuất hiện.',
'shorai-tai':'Ch.79 hình thái tái hiện đầy đủ ngoài dị tượng, Raido/Cross cùng chọn kết thúc; ch.86 hoa văn tái hiện trong biến cố tiếng chuông. Raido vẫn kiểm soát cơ thể.',
'minoa':'Ch.78 Umi, Sumi, Harun và Mera Fenn hỗ trợ khảo sát mái kính; hình ảnh khu vườn và ghế đá xuất hiện. Faust ghi nhận hình ảnh mái kính tại Kajuran.',
'cross-coexistence':'Ch.77 thống nhất hình thức chuyển lời tự nguyện; ch.79 cùng lựa chọn quan sát Phase 1; ch.83 Cross tự kể ký ức riêng; ch.86 chưa mở cánh cửa tâm trí.',
'kajuran':'Ch.85 chương trình khảo sát mới chưa được thông qua toàn bộ. Ch.86 dị tượng tiếng chuông tại công trình tầng thấp xuất hiện cùng hình ảnh ở TPO.'}
for e in entries:
    if e['id'] in updates126:
        e['sections'].append(sec('Diễn biến V12.6 (ch.77–86)',updates126[e['id']]))
        e['related']=list(dict.fromkeys(e['related']+['bell-echoes','kajuran-lower-ruin']))

# V12.7: complete arc 4 and begin arc 5.
add('jinsoku-raijin','Jinsoku Raijin — Phase 2','Hệ thống','Hình thái thứ hai của Raido, lần đầu xuất hiện chương 95 tại Asterin.',2,'Concept gốc · Bổ sung biên tập V12.7',sections=[sec('Trạng thái hiện tại','Đã xuất hiện, Raido giữ quyền kiểm soát, chưa làm chủ; Phase 3–4 chưa xuất hiện.')],related=['shorai-tai','raido-phases','zeus','char-2-1','char-2-5','asterin','arc-2-5'],link='#read/2/95')
add('asterin','Đồng bằng Asterin','Địa lý','Địa phương có trạm quan sát và sân sinh hoạt, bối cảnh ch.92–96 và lần thức tỉnh Phase 2.',2,'Bổ sung biên tập V12.7',sections=[sec('Địa điểm','Đồng bằng, các tuyến vận chuyển nông sản, trạm quan sát, nhà sinh hoạt và lớp học. Chưa có tọa độ chính thức.')],related=['ashel','jinsoku-raijin','arc-2-5','char-2-21','echo-phenomena'],link='#read/2/92')
add('lorn-station','Ga Lorn','Địa lý','Nhà ga cũ được cộng đồng tái sử dụng, có mái vòm và các bức ảnh lịch sử.',2,'Bổ sung biên tập V12.7',sections=[sec('Lịch sử','Elna Voss quản lý khu sinh hoạt; Oren Hal cung cấp lời chứng. Ảnh Genba tại ga ghi nhận nhiều người cùng hỗ trợ cư dân, không xác nhận toàn bộ hoạt động do Genba thực hiện.'),sec('Dị tượng','Ch.88–90 ghi nhận tiếng chuông và dải sáng; hình ảnh có điểm giống Ashel nhưng chưa chứng minh liên hệ lịch sử. Mael Rinn từng vẽ biểu tượng tại ga, nguồn cảm hứng chưa rõ.')],related=['ashel','echo-phenomena','bell-echoes'],link='#read/2/88')
add('ashel','Ashel','Địa lý','Tên khu vực Kajuran cũ xuất hiện trên tấm thẻ Lumea lưu giữ.',2,'Bổ sung biên tập V12.7',sections=[sec('Lịch sử chưa xác nhận','Talis và Emon lưu giữ các lời kể về mái vòm và nơi chờ đợi. Không khẳng định tất cả lời kể mô tả một công trình thật.'),sec('Sự kiện','Ch.94–95 Rossa/Rokuso hỗ trợ cư dân; hình ảnh đồng bằng xuất hiện, chưa xác định nguồn gốc.')],related=['lorn-station','asterin','kajuran-lower-ruin','echo-phenomena'],link='#read/2/94')
add('echo-phenomena','Hiện tượng hồi âm','Hệ thống','Tên tạm cho nhóm dấu hiệu liên quan tới chuông, mái vòm và hình ảnh chồng lấn.',2,'Bổ sung biên tập V12.7',sections=[sec('Quy ước','Tengen đề xuất tên hồi âm ở ch.91. Không xác nhận các hiện tượng có chung nguyên nhân hoặc cánh cửa tâm trí là một lối đi thật.'),sec('Tiến triển','Ch.87–90 tìm tấm thẻ Ashel và khảo sát Lorn. Ch.91 không mở cánh cửa; ch.92–96 khảo sát Asterin, ghi nhận vệt tối và hai mái vòm. Chưa kết luận Zeus hoặc Cross gây ra dị tượng.')],related=['bell-echoes','lorn-station','ashel','asterin','cross-coexistence'],link='#read/2/91')
updates127={
'part-2':'Ch.87–91 khép arc 4; ch.92–96 mở arc 5 tại Asterin. Jinsoku Raijin lần đầu xuất hiện ch.95. Tại V12.7, Part 2 có 96/189 chương văn xuôi; xem diễn biến V12.8 bên dưới.',
'arc-2-4':'Ch.87–90 khảo sát Lorn và Ashel, đủ 12 Siêu Tân Tinh gặp lại; ch.91 Raido và Cross cùng chọn không mở cửa tâm trí. Arc đã hoàn thành 22/22 chương.',
'arc-2-5':'Ch.92–93 khảo sát Asterin, Taira và Raido đối chiếu cảm nhận tốc độ; ch.94 Rossa/Rokuso phản đối đề nghị khảo sát thiếu giới hạn; ch.95 Phase 2 thức tỉnh; ch.96 lời mời Kajuran chưa nhận lời. Đã có 5/24 chương văn xuôi.',
'char-2-1':'Ch.90 tái hiện Shorai-Tai tự nguyện. Ch.95 Jinsoku Raijin xuất hiện ngoài dự định, Raido vẫn kiểm soát và tự kết thúc. Ch.96 chưa xác định mức tăng tốc hoặc quyền năng mới, chưa nhận lời đi Kajuran.',
'char-2-5':'Ch.87–91 cùng Raido giữ cánh cửa tâm trí chưa mở; không xác nhận bóng người là Maru. Ch.95 chứng kiến Phase 2, không kiểm soát cơ thể; ch.96 muốn thăm khu vườn Kajuran nhưng chưa có quyết định đi.',
'char-2-6':'Ch.94 không đạt đồng thuận về phạm vi khảo sát; ch.96 gửi lời mời gặp tại thành phố nổi, có quyền từ chối. Raido/Cross chưa chấp nhận.',
'char-2-9':'Ch.94 phản đối phạm vi quyền hạn không rõ, hỗ trợ cư dân Ashel cùng Rokuso, Gemoe và Demian; ch.95 tiếp tục hỗ trợ khi xuất hiện dị tượng.',
'char-2-10':'Ch.94 cùng Rossa nêu ý kiến và hỗ trợ Ashel; ch.95 phối hợp người phụ trách, chưa đối đầu Larkan trực tiếp.',
'char-2-21':'Ch.89 gặp 12 Siêu Tân Tinh; ch.90 và 93 giao lưu không phân hạng; ch.95 hỗ trợ nhóm học viên cùng Rin; chưa thi tốc độ với Phase 2.',
'char-2-3':'Ch.87–93 đối chiếu các ghi chép hồi âm; ch.95 chứng kiến lần đầu Jinsoku Raijin; ch.96 tách lời chứng và các giả thuyết, không xác định mức sức mạnh.',
'char-2-2':'Ch.87–91 hỗ trợ Raido/Cross, ch.95 phối hợp Taira và cư dân Asterin, ch.96 góp ý nội dung công bố.',
'char-2-4':'Ch.87 hỗ trợ thư viện, ch.88–91 tham gia khảo sát Lorn và phối hợp tổ đội, chưa thay đổi năng lực Phong Kiếm.',
'char-2-12':'Ch.88–95 phối hợp xác minh các bản ghi Ashel/Asterin, Apollo chưa được xác nhận là nguyên nhân; ch.96 góp ý lời mời Kajuran.',
'char-2-13':'Ch.87–91 giải nghĩa hồi âm tạm thời, không xác nhận bóng người; ch.92–96 đối chiếu tài liệu và hai mái vòm, vẫn chưa có lời giải.',
'char-2-30':'Ch.96 xác minh bức tranh có sừng và đuôi là hình minh họa bị mất chú thích, không phải thiết kế Phase 2.',
'char-2-31':'Ch.96 yêu cầu xem lại các bản ghi ánh sáng tối của thương hội, chưa xác định liên quan trực tiếp đến Asterin.',
'raido-phases':'Phase 1: ch.72; Phase 2: ch.95, Raido vẫn kiểm soát; Phase 3–4 chưa xuất hiện đến ch.96.',
'shorai-tai':'Ch.90 tái hiện ngoài dị tượng; ch.95 xuất hiện trước Jinsoku Raijin, không xác định cơ chế chuyển Phase.',
'zeus':'Ch.95 xuất hiện sét đen cùng hoa văn Shorai-Tai. Chưa có kết luận Zeus gây ra hiện tượng hồi âm.',
'cross-coexistence':'Ch.91 hai ý chí thống nhất không mở cửa; ch.95 Raido vẫn kiểm soát trong Phase 2, Cross tiếp tục tồn tại độc lập.',
'bell-echoes':'Ch.87–96 bổ sung nhóm hiện tượng hồi âm tại Lorn, Ashel, Asterin. Chưa xác định chung nguyên nhân hoặc bản chất cánh cửa.'}
for e in entries:
    if e['id'] in updates127:
        e['sections'].append(sec('Diễn biến V12.7 (ch.87–96)',updates127[e['id']]))
        e['related']=list(dict.fromkeys(e['related']+['jinsoku-raijin','echo-phenomena','asterin']))

# V12.8: first physical visit to Kajuran, Ashel and second appearance of Phase 2.
add('kajuran-floating-city','Thành phố nổi Kajuran','Địa lý','Nơi đoàn Hiro đến thăm trong ch.98–106 qua Apollo; tên riêng và tọa độ chưa xác nhận.',2,'Bổ sung biên tập V12.8',sections=[sec('Khu vực','Khu tiếp nhận, khu vườn Lumea, hội đồng, các khu mái vòm cổ Ashel và những tầng công trình. Không có bản đồ hoặc thông số chính thức trong concept.')],related=['kajuran','ashel','apollo','char-2-5','char-2-6','kajuran-lower-ruin'],link='#read/2/98')
add('ashel-archive','Kho lưu trữ phía đông Ashel','Địa lý','Kho do Sirel phụ trách, nơi ghi nhận dị tượng ch.103–104.',2,'Bổ sung biên tập V12.8',sections=[sec('Tài liệu','Hình hai mái vòm, dấu giống chiếc lá tách đôi và văn bản kể việc nghe âm thanh quen thuộc nhưng không tìm thấy người. Chưa xác định thời kỳ và nguồn gốc.'),sec('Sự cố','Kẻ Canh Vòm xuất hiện dưới dạng hình bóng ma lực. Nhóm Hiro phối hợp cùng Faust, Tengen, Harven, Sirel, Emon, Rossa và Rokuso; Jinsoku Raijin tái hiện ch.104. Kho tạm đóng, chưa có kết luận nguyên nhân.')],related=['ashel','arch-guardian','jinsoku-raijin','echo-phenomena'],link='#read/2/103')
add('arch-guardian','Kẻ Canh Vòm','Hệ thống','Hình tượng sinh vật bốn chân có cánh mỏng của Ashel; chưa xác nhận sinh vật thật hoặc báu vật.',2,'Bổ sung biên tập V12.8',sections=[sec('Biểu tượng','Bức tượng nhỏ ở lối vào gian trưng bày cũ. Các lời kể liên quan tới việc gìn giữ kho và người đi xa, chưa xác định niên đại.'),sec('Hình chiếu ch.103–104','Hình bóng bằng đường vân xanh bạc, di chuyển giữa các vùng sáng, phân thành hai hình, tan thành dải ma lực. Chưa xác nhận bản chất, ý thức hoặc chủ sở hữu.')],related=['ashel','ashel-archive','echo-phenomena'],link='#read/2/103')
add('kajuran-visit','Chuyến thăm Kajuran (ch.97–106)','Arc & sự kiện','Đoàn Hiro thăm quê Cross, khảo sát Ashel, trở về Neralis và đối diện yêu cầu nghiên cứu mới của Larkan.',2,'Bổ sung biên tập V12.8',sections=[sec('Diễn biến','Ch.97 thỏa thuận có giới hạn; ch.98 sang Kajuran qua Apollo; ch.99 thăm khu vườn; ch.100 hội nghị; ch.101–104 khảo sát Ashel. Ch.102 tuyến thương hội song song ở thủ đô loài người; ch.105 bất đồng về yêu cầu bắt buộc; ch.106 trở về Neralis.'),sec('Tình trạng','Raido vẫn kiểm soát trong Phase 2, Cross không mở cửa tâm trí; chưa xác định nguồn gốc hồi âm. Larkan muốn mở rộng hiện diện tại thế giới loài người, TPO chưa chấp thuận.')],related=['kajuran-floating-city','ashel','jinsoku-raijin','arc-2-5','char-2-6','char-2-5'],link='#read/2/97')
updates128={
'part-2':'Ch.97–106: đoàn Hiro tới Kajuran, thăm Lumea, khảo sát Ashel, Phase 2 tái hiện ch.104; bất đồng Larkan về chương trình bắt buộc và trở về Neralis. Part 2 có 106/189 chương văn xuôi; ch.107 trở đi là đề cương.',
'arc-2-5':'Ch.97–106 phát triển chuyến thăm Kajuran, khảo sát Ashel, lần hai Phase 2 và mâu thuẫn chính trị với Larkan. Có 15/24 chương hoàn chỉnh (92–106). Phase 3–4 chưa xuất hiện.',
'char-2-1':'Ch.97–106 nhận lời có giới hạn, sang Kajuran, giúp Cross gặp Lumea; ch.104 Jinsoku Raijin tái hiện, giữ quyền điều khiển và tự kết thúc, chưa làm chủ hoàn toàn. Ch.105 từ chối chương trình bắt buộc, ch.106 trở lại Neralis.',
'char-2-5':'Ch.99 gặp Lumea, nhận thẻ hình lá qua Raido; ch.100 và 105 tự chuyển lời về mong muốn và giới hạn. Ch.103–104 không đi theo hình bóng, phối hợp Raido; ch.106 nghe tên Kuro chan nhưng không xác nhận Doki, không mở cửa tâm trí.',
'char-2-6':'Ch.97 chấp thuận chuyến thăm có giới hạn; ch.100 đề nghị khảo sát; ch.105 yêu cầu chương trình nghiên cứu bắt buộc, Solomon xuất hiện rồi tắt, không tấn công đoàn. Ch.106 không ngăn đoàn trở về, muốn mở rộng hiện diện ở thế giới loài người; TPO chưa chấp thuận.',
'char-2-2':'Ch.97–106 sang Kajuran cùng nhóm, phối hợp Akemi tại cầu, kho và khu tiếp nhận; chưa thay đổi năng lực hoặc xếp hạng.',
'char-2-3':'Ch.97–106 đối chiếu bản ghi, hỗ trợ nhóm Ashel, phối hợp Faust và Kenzan; ghi nhận lần tái hiện Phase 2, không xác định mức tăng tốc hay nguyên nhân hồi âm.',
'char-2-4':'Ch.97–106 tham gia chuyến đi, hỗ trợ Cross/Lumea và phối hợp Phong Kiếm cùng Rin tại Ashel và khu tiếp nhận.',
'char-2-8':'Ch.104 lần đầu trực tiếp quan sát Jinsoku Raijin, ch.105 đề xuất giao lưu tự nguyện; chưa có kết quả so tài mới với Raido.',
'char-2-9':'Ch.101–104 hỗ trợ Ashel; ch.105 phản đối ép Raido sử dụng quyền năng; ch.106 hỗ trợ cư dân và tiễn đoàn.',
'char-2-10':'Ch.101–104 và 106 dùng Homura hỗ trợ cư dân và phối hợp tại Ashel, ch.105 ưu tiên người dân trước chương trình bắt buộc.',
'char-2-11':'Ch.98 đón đoàn tại thành phố nổi; ch.105 nêu lo ngại về chương trình nghiên cứu.',
'char-2-12':'Ch.98 mở Apollo đưa đoàn sang Kajuran; ch.103–104 duy trì liên lạc, ch.105 từ chối mở cổng ngoài thỏa thuận; ch.106 đưa đoàn về Neralis. Chưa xác định Apollo gây ra hồi âm.',
'char-2-13':'Ch.99–104 gặp Cross, giới thiệu lịch sử Thất Tinh cũ và đối chiếu ghi chép Ashel; ch.105 phản đối ép buộc, ch.106 chia tay đoàn. Không xác nhận niên đại hay danh tính bóng người.',
'char-2-18':'Ch.102 khảo sát khu trưng bày của En, hỗ trợ người dân, chuyển bản ghi cho Kenzan.',
'char-2-19':'Ch.102 kiểm tra quảng cáo và vật phẩm, không sao chép hiện vật chưa rõ bản chất; hỗ trợ khách cùng tổ đội.',
'char-2-20':'Ch.102–106 đối chiếu dấu hai vòng cung với Garou; chưa xác nhận nguồn gốc.',
'char-2-21':'Ch.98 tiễn đoàn, ch.102 theo dõi Asterin, ch.106 đón Raido tại Neralis; chưa thi tốc độ với Jinsoku Raijin.',
'char-2-22':'Ch.97 thống nhất phạm vi chuyến thăm, ch.105 từ chối chương trình bắt buộc, ch.106 chưa đồng ý mở rộng hiện diện.',
'char-2-23':'Ch.97–106 dẫn đoàn, hỗ trợ Ashel và bảo vệ phạm vi chuyến thăm, đưa đoàn về Neralis.',
'char-2-28':'Ch.97–106 phiên dịch chuyến thăm, giữ nguyên ý nghĩa lời của Cross, Larkan và cư dân; hỗ trợ liên lạc và trở về.',
'char-2-30':'Ch.102 điều tra quảng cáo, kiểm tra thông tin cùng Daichi/Kuyou/Shou/Fumi và ghi nhận dị tượng.',
'char-2-31':'Ch.102 khu trưng bày sử dụng hình Phase 2 chưa được xác nhận, một số nhãn sai; đóng cửa để kiểm tra sau dị tượng. Chưa kết luận lỗi cố ý hoặc nguyên nhân.',
'char-2-97':'Ch.99 gặp Cross qua Raido, kể chuyện quá khứ, tặng thẻ hình lá; ch.105–106 chia tay đoàn, khu vườn vẫn mở.',
'raido-phases':'Ch.104 Phase 2 tái hiện lần hai ở kho Ashel, Raido còn quyền kiểm soát và tự kết thúc. Ch.106 chỉ dấu hiệu Phase 1. Phase 3–4 chưa xuất hiện.',
'jinsoku-raijin':'Ch.104 tái hiện ở Ashel sau hoa văn Phase 1; Raido phối hợp Cross, còn kiểm soát, không xác định mức tăng tốc hay làm chủ hoàn toàn. Ch.105 bất đồng về yêu cầu nghiên cứu, ch.106 không tái hiện.',
'zeus':'Ch.101 và 103 phản ứng ấm, ch.104 Phase 2 tái hiện, ch.106 hoa văn Phase 1 một phần. Không xác định Zeus là nguyên nhân hồi âm.',
'apollo':'Ch.98 và 106 mở tuyến Neralis–Kajuran theo thỏa thuận. Ch.103–104 hỗ trợ liên lạc trong kho Ashel; ch.105 Faust từ chối mở cổng ngoài thỏa thuận. Dị tượng có lúc xuất hiện khi Apollo chưa mở.',
'cross-coexistence':'Ch.99 Cross nhìn quê hương qua mắt Raido; ch.104 hai ý chí phối hợp, Raido giữ quyền điều khiển. Ch.106 Cross nghe Kuro chan nhưng không mở cửa tâm trí.',
'ashel':'Ch.101 khảo sát cây cầu, bệ đá; ch.103–104 kho phía đông và hình bóng Kẻ Canh Vòm; ch.106 Emon nhận hai ký hiệu chưa giải mã. Chưa xác định nguồn gốc chung hồi âm.',
'echo-phenomena':'Ch.99–106 xuất hiện ở khu vườn, cầu/kho Ashel, khu trưng bày loài người, công trình tầng thấp và khu tiếp nhận/Neralis. Bản chép Ashel mô tả hiện tượng tương tự từ trước, chưa xác định niên đại hoặc nguyên nhân; không xác nhận các bóng người là Maru/Doki.',
'kajuran-lower-ruin':'Ch.100–106 Navel tiếp tục ghi nhận hình hai mái vòm và tiếng ngân, rời vùng bất ổn. Larkan yêu cầu chương trình tập trung, chưa xác định liên hệ nhân quả.',
'starlight-collection':'Ch.102 một khu trưng bày mới của thương hội En dùng hình Phase 2 chưa xác nhận; xuất hiện sai nhãn và dị tượng, tạm đóng cửa; không kết luận liên quan trực tiếp đến Zeus.',
'kajuran':'Ch.98–106 mở rộng bối cảnh thành phố nổi, Ashel, đời sống cư dân, khu vườn và các lập trường khác nhau trong Thất Tinh. Không coi mọi người Kajuran cùng quan điểm với Larkan.',
'seven-stars':'Ch.100 Tengen nhắc tới thế hệ cũ thời Zett; ch.105 các thành viên bất đồng về nghiên cứu bắt buộc. Cross vẫn là ý chí tồn tại trong Raido, không có cơ thể độc lập.',
'solomon':'Ch.105 ánh vàng Solomon xuất hiện trong cuộc đối thoại, sau đó Larkan tự kết thúc; chưa có trận chiến hoặc thông tin sức mạnh mới.',
'asterin':'Ch.97–106 nối bản ghi Asterin với Ashel và chuyến thăm Kajuran. Ch.104 Phase 2 tái hiện ở Ashel; chưa kết luận Asterin là nguồn gốc.',
'lorn-station':'Ch.100–103 bản vẽ Lorn được đối chiếu với Ashel, chưa xác nhận lịch sử chung.'}
for e in entries:
    if e['id'] in updates128:
        e['sections'].append(sec('Diễn biến V12.8 (ch.97–106)',updates128[e['id']]))
        e['related']=list(dict.fromkeys(e['related']+['kajuran-visit','ashel','kajuran-floating-city']))
        e['related']=[x for x in e['related'] if x!=e['id']]

# Detailed articles are written independently, not repeated to inflate word counts.
long_dir=root/'wiki_long'
for e in entries:
    file=long_dir/(e['id']+'.txt')
    if not file.exists():continue
    for block in file.read_text(encoding='utf-8').strip().split('\n## '):
        block=block.removeprefix('## '); heading,_,body=block.partition('\n')
        paragraphs=[b.strip() for b in body.strip().split('\n\n') if b.strip()]
        if heading.strip() and paragraphs:e['sections'].append(sec(heading.strip(),paragraphs))
    e['origin'] += ' · Phân tích biên tập'
(root/'wiki.json').write_text(json.dumps(entries,ensure_ascii=False,indent=2),encoding='utf-8')
print('Wiki:',len(entries),'bài viết')
