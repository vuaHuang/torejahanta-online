from pathlib import Path
import json,subprocess,sys,base64
root=Path(__file__).resolve().parent
subprocess.run([sys.executable,str(root/'wiki_data.py')],check=True)
def jsdata(path):return json.dumps(json.loads(path.read_text(encoding='utf-8')),ensure_ascii=False,indent=2).replace('</','<\\/')
template=(root/'index.template.html').read_text(encoding='utf-8')
for marker,content in {'__PART7_COVER_IMG__':'data:image/jpeg;base64,'+base64.b64encode((root/'part7-cover.jpg').read_bytes()).decode(),'__PART6_COVER_IMG__':'data:image/jpeg;base64,'+base64.b64encode((root/'part6-cover.jpg').read_bytes()).decode(),'__PART5_COVER_IMG__':'data:image/jpeg;base64,'+base64.b64encode((root/'part5-cover.jpg').read_bytes()).decode(),'__PART4_COVER_IMG__':'data:image/jpeg;base64,'+base64.b64encode((root/'part4-cover.jpg').read_bytes()).decode(),'__PART3_COVER_IMG__':'data:image/jpeg;base64,'+base64.b64encode((root/'part3-cover.jpg').read_bytes()).decode(),'__PART2_COVER_IMG__':'data:image/jpeg;base64,'+base64.b64encode((root/'part2-cover.jpg').read_bytes()).decode(),'__PART1_COVER_IMG__':'data:image/jpeg;base64,'+base64.b64encode((root/'part1-cover.jpg').read_bytes()).decode(),'__COVER_IMG__':'data:image/jpeg;base64,'+base64.b64encode((root/'anniversary-cover.jpg').read_bytes()).decode(),'__LOGO_IMG__':'data:image/jpeg;base64,'+base64.b64encode((root/'anniversary-logo.jpg').read_bytes()).decode(),'__STORY_DATA__':jsdata(root/'story.json'),'__WIKI_DATA__':jsdata(root/'wiki.json'),'__PART_CSS__':(root/'part_themes.css').read_text(encoding='utf-8'),'__WIKI_CSS__':(root/'wiki.css').read_text(encoding='utf-8'),'__WIKI_UI__':(root/'wiki_ui.js').read_text(encoding='utf-8'),'__ONLINE_UI__':(root/'online_ui.js').read_text(encoding='utf-8'),'__ONLINE_CSS__':(root/'online.css').read_text(encoding='utf-8'),'__WIKI_COVER_IMG__':'data:image/jpeg;base64,'+base64.b64encode((root/'wiki-cover.jpg').read_bytes()).decode()}.items():
    assert template.count(marker)==1,marker
    template=template.replace(marker,content)
(root/'index.html').write_text(template,encoding='utf-8')
print('Built index.html')
