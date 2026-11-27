#!/usr/bin/env python3
"""Rebuild V13.0 from an unmodified V12.9 standalone HTML."""
import argparse, json, re, pathlib, hashlib
BASE = pathlib.Path(__file__).parent

def block(html,name):
    m=re.search(r'<script\b(?=[^>]*\bid="'+name+r'")[^>]*>(.*?)</script>',html,re.S)
    if not m: raise ValueError('Missing '+name)
    return m

def replace_block(html,name,data):
    m=block(html,name)
    return html[:m.start(1)]+json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+html[m.end(1):]

def entry(id,title,summary,sections,related,link,category='Arc & sự kiện'):
    return dict(id=id,title=title,category=category,summary=summary,part=2,origin='Bổ sung biên tập V13.0',sections=[dict(title=t,body=b) for t,b in sections],related=related,link=link)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('input',type=pathlib.Path);ap.add_argument('output',type=pathlib.Path);a=ap.parse_args()
    html=a.input.read_text(encoding='utf-8');story=json.loads(block(html,'story-data').group(1));wiki=json.loads(block(html,'wiki-data').group(1));p=next(x for x in story if x['id']==2)
    assert set(p['chapters'])==set(map(str,range(1,117))), 'Expected original V12.9'
    old_chapters=dict(p['chapters']);old_other=json.dumps([x for x in story if x['id']!=2],ensure_ascii=False)
    ed=json.loads((BASE/'editorial.json').read_text());new=[]
    for n in range(117,127):
        title,text=(BASE/'chapters'/f'chapter_{n:03}.txt').read_text(encoding='utf-8').strip().split('\n\n',1)
        count=len(text.split());assert 3000<=count<=5000,(n,count)
        p['chapters'][str(n)]={'title':title,'text':text,'status':'published','release':'13.0'}
        new.append(dict(chapter=n,title=title,words=count))
    p['continuity']=p['continuity'].replace(' Ch.117–189 vẫn là đề cương.','')+' '+ed['continuity']
    byid={x['id']:x for x in wiki};updated=0
    for i,c in enumerate(p['characters'],1):
        note=ed['characters'].get(c['name']);
        if not note:continue
        c['bio']+=' '+note;updated+=1
        e=byid.get(f'char-2-{i}')
        if e and e['title']==c['name']:
            e['summary']+=' '+note;e['sections'].append({'title':'V13.0 · Chương 117–126','body':[note]});e['related']=list(dict.fromkeys(e['related']+['v130-chronicle']))
    assert updated==len(ed['characters'])
    p['arcs'][5]['support']=list(dict.fromkeys(p['arcs'][5]['support']+['Fuyo Kase','Celin Varo','Navel','Rald','Nevia','Misora','Varel Sen','Nia Sen','Maho Iseri','Isshou Kenzan']))
    for id,body in ed['wiki_updates'].items():
        e=byid[id];e['sections'].append({'title':'Diễn biến V13.0 · Chương 117–126','body':body});e['related']=list(dict.fromkeys(e['related']+['v130-chronicle','lorn-two-seasons','seika-consent']))
    byid['seika-tai']['summary']='Phase 3: Cross trực tiếp điều khiển từ ch.116; Raido trở lại ở ch.126, Cross vẫn tồn tại. Chưa làm chủ hình thái.'
    newwiki=[
      entry('v130-chronicle','Nhật ký V13.0 · Chương 117–126','Mười chương văn xuôi mới đạt 3.000–5.000 chữ/chương, tiếp nối arc Seika-Tai.', [('Danh mục chương',[f"Chương {x['chapter']} · {x['title']} · {x['words']:,} chữ" for x in new]),('Cột mốc', [ed['continuity']]),('Tình trạng xuất bản',['Chương 107–116 là bản thảo V12.9 chưa đạt 3.000 chữ; 117–126 đạt chuẩn. Chương 127–189 là đề cương.'])],['part-2','arc-2-6','seika-tai','lorn-belt','v129-chronicle','lorn-two-seasons','seika-consent','cross-notebook'],'#read/2/117'),
      entry('lorn-two-seasons','Dị tượng hai mùa tại Lorn','Ch.124–125: cảnh tuyết, dãy cột và vòng sáng xuất hiện ở Lorn; có ghi nhận tương ứng tại Kajuran.', [('Tư liệu trước sự kiện',['Tấm đá lưu kho có nét khắc chiếc chuông; chưa xác nhận xuất xứ chính xác hoặc là báu vật cấp Thần.']),('Diễn biến',['Nhà bảo tồn ngừng tham quan, nhóm Rin/Kenzan đón Nevia và nhân viên, Rald xác nhận đủ khách và nhân viên. Rossa/Rokuso/Gemoe hỗ trợ dân sự gần Ashel. Cả 12 Siêu Tân Tinh phối hợp từ các địa phương.']),('Giới hạn dữ kiện',['Chưa xác nhận kết nối vật lý, nguyên nhân chung hay mối liên hệ với Zeus; Faust không mở Apollo vào vùng hình chiếu.'])],['lorn-belt','arc-2-6','v130-chronicle'],'#read/2/124'),
      entry('seika-consent','Đối thoại TPO–Kajuran về Seika-Tai','Ch.122: Raido và Cross cùng lên tiếng; duy trì kênh liên lạc dân sự trong phạm vi đã thống nhất.', [('Đề xuất hội đồng',['Orven muốn mở rộng quyền khảo sát và tập trung dữ liệu. TPO bác bỏ quyền tiếp cận bắt buộc; Rossa, Rokuso và Faust chất vấn các điều kiện.']),('Kết quả',['Không có quyền khảo sát bắt buộc mới; tiếp tục kênh liên lạc dân sự. Không có kết luận về cơ chế Phase 3.'])],['char-2-1','char-2-5','char-2-6','seika-tai','v130-chronicle'],'#read/2/122'),
      entry('cross-notebook','Cuốn sổ của Cross','Vật dụng cá nhân Cross nhận từ Nao ở ch.117; lưu lời kể và hình vẽ riêng.', [('Ý nghĩa',['Không phải báu vật hay thiết bị ma lực. Cross lưu tranh mái hiên, thư Lumea và những kỷ niệm; Raido tôn trọng quyền riêng của anh.']),('Mốc ch.126',['Raido lấy lại quyền điều khiển nhưng vẫn coi cuốn sổ thuộc về Cross. Bản đồ Nia được treo trong phòng sinh hoạt.'])],['char-2-5','char-2-7','seika-tai','v130-chronicle'],'#read/2/117','Hiện vật')]
    for e in newwiki:
        assert e['id'] not in byid;wiki.append(e)
    # Preserve embedded art and historic data. Only UI version labels change.
    for name in ['story-data','wiki-data']:html=replace_block(html,name,[])
    html=html.replace('Bản thảo V12.9 · chưa đạt mục tiêu','Bản thảo V12_9 · chưa đạt mục tiêu')
    html=html.replace('V12.9','V13.0').replace('BIG UPDATE 12.9','BIG UPDATE 13.0').replace('chronicle-v129-strip','chronicle-v130-strip').replace('Bản thảo V12_9','Bản thảo V12.9')
    html=html.replace('Winter Edition · Part 2 · Chương 107–116 (bản thảo)','Winter Edition · Part 2 · Chương 117–126')
    html=html.replace('Winter Edition: 10 bản thảo mới chương 107–116 Part 2; khép arc Jinsoku Raijin, mở arc Seika-Tai; bổ sung hồ sơ Wiki. Các bản thảo chưa đạt 3.000 chữ/chương.','Winter Edition: 10 chương mới 117–126 Part 2 đạt 3.000–5.000 chữ/chương. Tiếp nối Seika-Tai, ký ức Maru và biến cố tại Lorn. Wiki được mở rộng.')
    html=html.replace('Từ Jinsoku Raijin đến Seika-Tai','Seika-Tai · Hai ý chí').replace('10 chương văn xuôi mới','10 chương đủ độ dài')
    html=html.replace('Chương 107–116 Part 2 đã có văn xuôi bản thảo, chưa đạt chuẩn 3.000–5.000 chữ. Đọc tiếp hành trình từ Jinsoku Raijin sang Seika-Tai!','Chương 117–126 Part 2 đã đạt chuẩn 3.000–5.000 chữ/chương. Khám phá tiếp arc Seika-Tai! Chương 107–116 vẫn là bản thảo V12.9.')
    html=html.replace('máy chủ V13.0 đang chạy','máy chủ tương thích đang chạy')
    latest='''function latestRelease(){const p=getPart(2),ns=Object.keys(p.chapters||{}).map(Number).filter(n=>chapter(p,n).text).sort((a,b)=>b-a),qualified=ns.filter(n=>{let l=wc(chapter(p,n).text);return l>=3000&&l<=5000}),recent=ns.slice(0,10);return `<section aria-label="Chương mới cập nhật" class="latest-release"><div class="sectionhead"><div><div class="eyebrow">WINTER CHRONICLE · V13.0</div><h2>Hoshi no Shinryakusha</h2><p>${ns.length}/${p.total} chương có văn xuôi · ${qualified.length} đạt 3.000–5.000 chữ · Seika-Tai</p></div><a class="muted-link" href="#part/2">Mục lục →</a></div><div class="notice">117–126: 10 chương mới đạt 3.000–5.000 chữ. 107–116 vẫn là bản thảo V12.9.</div><div>${recent.map(n=>rowChapter(p,n)).join('')}</div><div class="hero-buttons" style="margin:12px 0 28px"><a class="btn primary" href="#read/2/117">Đọc từ chương 117 →</a><a class="btn ghost" href="#read/2/126">Chương mới nhất</a><a class="btn ghost" href="#wiki/article/v130-chronicle">Nhật ký cập nhật</a></div></section>`;}'''
    html,n=re.subn(r'function latestRelease\(\)\{[^\n]*',lambda m:latest,html,count=1);assert n==1
    html=html.replace("editorial:base?.status==='editorial-draft'&&!d", "editorial:base?.status==='editorial-draft'&&!d,release:base?.release||''")
    html=html.replace("${ch.editorial?'3.000–5.000':'2.000–5.000'}", "${ch.editorial||ch.release==='13.0'?'3.000–5.000':'2.000–5.000'}")
    # Add an actual target check for new chapters even if overridden by server publications.
    html=html.replace("ch.editorial?'Bản thảo · chưa đủ 3.000 chữ':wc(ch.text)<2000?", "ch.editorial?'Bản thảo · chưa đủ 3.000 chữ':ch.release==='13.0'&&wc(ch.text)<3000?'Bản ngắn':wc(ch.text)<2000?")
    html=replace_block(html,'story-data',story);html=replace_block(html,'wiki-data',wiki)
    assert all(p['chapters'][n]==c for n,c in old_chapters.items())
    assert json.dumps([x for x in story if x['id']!=2],ensure_ascii=False)==old_other
    a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(html,encoding='utf-8')
    manifest=dict(version='13.0',part=2,total_chapters=p['total'],chapters_with_prose=len(p['chapters']),qualified_chapters=sum(3000<=len(c['text'].split())<=5000 for c in p['chapters'].values()),new_chapters=new,new_words=sum(x['words'] for x in new),wiki_entries=len(wiki),character_updates=updated,html_sha256=hashlib.sha256(a.output.read_bytes()).hexdigest())
    (BASE/'release_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(manifest,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
