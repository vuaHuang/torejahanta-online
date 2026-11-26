"""Optional local chapter writing pipeline. Uses Ollama on loopback only.
Each accepted draft is checkpointed to story.json. Never overwrites a long chapter
unless --replace is explicitly supplied. Generated text requires editorial review.
"""
import argparse,json,math,os,subprocess,sys,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parent
DATA=ROOT/'story.json'
STAGES=['Mở nút thắt','Dấu hiệu đầu tiên','Cuộc đối thoại','Những lựa chọn','Xung đột','Bước ngoặt','Cái giá','Hệ quả','Điểm chuyển tiếp']
def plan(p,n):
    a=next(a for a in p['arcs'] if a['start']<=n<=a['end']); size=a['end']-a['start']+1; k=len(a['beats']); idx=n-a['start']; i=min(k-1,idx*k//size); lo=math.ceil(i*size/k); hi=math.ceil((i+1)*size/k)-1
    phase=5 if hi==lo else math.floor((idx-lo)/(hi-lo)*8+0.5)
    return a,i,idx-lo+1,hi-lo+1,STAGES[phase]
def get(p,n):
    return p.get('chapters',{}).get(str(n),p['opening'] if n==1 else {})
def wc(t):return len(t.split())
def prompt(p,n,ledger=''):
    a,i,step,group,phase=plan(p,n); old=get(p,n); previous=get(p,n-1) if n>1 else {}; nxt=a['beats'][i+1] if i+1<len(a['beats']) else 'Khép lại arc; không tự ý tiết lộ arc sau.'
    individual=p.get('chapterPlans',{}).get(str(n)); following=p.get('chapterPlans',{}).get(str(n+1)); current='; '.join(individual['scenes']) if individual else a['beats'][i]; nxt='; '.join(following['scenes']) if following else nxt
    pacing='Triển khai đầy đủ các phân cảnh riêng của chương này, không dùng nhịp chung để bỏ qua cảnh.' if individual else f'Triển khai nhịp {step}/{group} – {phase}.'
    cast='\n'.join(f"{c['name']} — {c['role']}: {c['bio']}" for c in p['characters'] if not c.get('arcs') or p['arcs'].index(a) in c['arcs'])
    return f'''Viết light novel tiếng Việt nguyên bản Torejāhantā no Nikki, Part {p['id']} – {p['title']}, chương {n}/{p['total']}.
Bối cảnh: {p['era']}. {p['desc']}
Quy tắc liên tục: {p['continuity']}
Arc: {a['name']} ({a['start']}–{a['end']}). Trục chủ đề: {a['stakes']}.
Tên chương dự kiến: {individual['title'] if individual else 'Tự đặt phù hợp'}. Mốc hiện tại: {current}. {pacing} Mốc sau (chỉ gieo gợi ý nếu phù hợp): {nxt}.
Các nhân vật liên quan, không bắt buộc đưa hết vào chương:\n{cast}
Tóm tắt liên tục do biên tập viên cung cấp: {ledger or 'Chưa có ghi chú ngoài mạch arc.'}
Đoạn kết chương ngay trước (nếu có):\n{previous.get('text','')[-4500:]}
Bản ngắn/bản cũ của chương này nếu có (dùng như gợi ý, không chép lặp):\n{old.get('text','')[:3000]}
Yêu cầu: viết một chương văn xuôi liền mạch, 2.000–5.000 đơn vị đếm theo khoảng trắng (mục tiêu 2.600–3.600); 4–6 cảnh có chức năng riêng, thoại tự nhiên, nội tâm ngôi ba, hài hước vừa phải, bí ẩn, hệ quả thực tế trong thế giới giả tưởng. Cho nhân vật phụ hành động có mục tiêu và phản diện nền có động cơ; không thay vai trò nhân vật chính hoặc kết thúc đã chốt. Không kéo dài bằng tóm tắt, lặp cảnh, danh sách hoặc lời bình tác giả. Viết phù hợp độc giả tuổi thiếu niên: không chi tiết bạo lực ghê rợn, tình dục, tự hại hoặc hướng dẫn nguy hiểm. Nếu có xung đột, dùng mô tả giả tưởng không mang tính hướng dẫn. Kết thúc ở một nút chuyển hợp lý, không giải quyết toàn bộ mốc trước nhịp cuối. Trả về DUY NHẤT JSON hợp lệ với hai trường title (tên chương tiếng Việt) và text (toàn bộ văn xuôi, đoạn cách nhau hai xuống dòng). Không dùng markdown.'''
def generate(model,prompt_text):
    req=urllib.request.Request('http://127.0.0.1:11434/api/generate',data=json.dumps({'model':model,'prompt':prompt_text,'stream':False,'format':'json','options':{'temperature':0.75,'num_ctx':32768,'num_predict':14500}}).encode(),headers={'Content-Type':'application/json'})
    with urllib.request.urlopen(req,timeout=1800) as r: data=json.load(r)
    if data.get('error'):raise RuntimeError(data['error'])
    out=json.loads(data['response']); title=out.get('title'); text=out.get('text')
    if not isinstance(title,str) or not title.strip() or not isinstance(text,str):raise ValueError('JSON thiếu title/text hợp lệ')
    return {'title':title.strip(),'text':text.strip(),'status':'ai-draft'}
def save(parts):
    tmp=DATA.with_suffix('.tmp');tmp.write_text(json.dumps(parts,ensure_ascii=False,indent=2),encoding='utf-8');os.replace(tmp,DATA)
def main():
    ap=argparse.ArgumentParser(description='Viết chương dài bằng Ollama cục bộ; bản AI cần duyệt.')
    ap.add_argument('--model',help='Tên model đã cài trong Ollama');ap.add_argument('--part',type=int,choices=range(1,11));ap.add_argument('--start',type=int,default=1);ap.add_argument('--end',type=int);ap.add_argument('--all',action='store_true',help='Xử lý mọi Part');ap.add_argument('--replace',action='store_true');ap.add_argument('--prompt-only',action='store_true');ap.add_argument('--notes',type=Path,help='Tệp ghi chú liên tục tùy chọn');args=ap.parse_args()
    if args.all==bool(args.part):ap.error('Chọn đúng một trong --part hoặc --all')
    if not args.prompt_only and not args.model:ap.error('Cần --model với tên model đã cài')
    if args.all and (args.start!=1 or args.end is not None):ap.error('--all không dùng --start/--end')
    parts=json.loads(DATA.read_text()); ledger=args.notes.read_text(encoding='utf-8') if args.notes else ''
    for p in parts:
        if not args.all and p['id']!=args.part:continue
        end=args.end if args.end is not None else p['total']
        if not 1<=args.start<=end<=p['total']:ap.error('Khoảng chương không hợp lệ')
        for n in range(args.start,end+1):
            pr=prompt(p,n,ledger)
            if args.prompt_only:
                print(pr);return
            if not args.replace and 2000<=wc(get(p,n).get('text',''))<=5000:print(f"Bỏ qua Part {p['id']} chương {n}: đã đủ độ dài.",flush=True);continue
            reason=''
            for attempt in range(3):
                try:
                    draft=generate(args.model,pr+('\nLần trước không đạt: '+reason+' Hãy viết lại đầy đủ.' if reason else '')); count=wc(draft['text'])
                    if not 2000<=count<=5000:raise ValueError(f'{count} chữ, yêu cầu 2000–5000')
                    # Reject repeated paragraphs (basic duplication check, not a quality guarantee).
                    paragraphs=[x.strip() for x in draft['text'].split('\n\n') if len(x.strip())>100]
                    if len(paragraphs)!=len(set(paragraphs)):raise ValueError('Có đoạn văn trùng nguyên văn')
                    p.setdefault('chapters',{})[str(n)]=draft;save(parts);subprocess.run([sys.executable,str(ROOT/'build.py')],check=True);print(f"Part {p['id']} / Chương {n}: {count} chữ – bản AI chờ duyệt",flush=True);break
                except Exception as e:reason=str(e);print(f'Lần {attempt+1}: {reason}',file=sys.stderr,flush=True)
            else:raise SystemExit('Dừng ở chương chưa đạt. Các chương trước đã lưu; chạy lại để tiếp tục.')
if __name__=='__main__':main()
