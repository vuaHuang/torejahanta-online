from pathlib import Path
import json,subprocess,sys
root=Path(__file__).resolve().parent
subprocess.run([sys.executable,str(root/'wiki_data.py')],check=True)
def jsdata(path):return json.dumps(json.loads(path.read_text(encoding='utf-8')),ensure_ascii=False,indent=2).replace('</','<\\/')
template=(root/'index.template.html').read_text(encoding='utf-8')
for marker,content in {'__STORY_DATA__':jsdata(root/'story.json'),'__WIKI_DATA__':jsdata(root/'wiki.json'),'__PART_CSS__':(root/'part_themes.css').read_text(encoding='utf-8'),'__WIKI_CSS__':(root/'wiki.css').read_text(encoding='utf-8'),'__WIKI_UI__':(root/'wiki_ui.js').read_text(encoding='utf-8'),'__ONLINE_UI__':(root/'online_ui.js').read_text(encoding='utf-8'),'__ONLINE_CSS__':(root/'online.css').read_text(encoding='utf-8')}.items():
    assert template.count(marker)==1,marker
    template=template.replace(marker,content)
(root/'index.html').write_text(template,encoding='utf-8')
print('Built index.html')
