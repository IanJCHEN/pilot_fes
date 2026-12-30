"""2026-12-30. Inspect local Word supplements and render additional evidence pages.

Inputs attached files already resolved by Zotero MCP. Outputs supplement-screen.json
and temporary review sheets. OCR operates locally on embedded document images.
"""
import json
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ET
import zipfile

import pymupdf
from PIL import Image, ImageDraw

OUT=Path(__file__).resolve().parents[1]
TMP=Path('/private/tmp/pilot-fes-questionnaire-review')
attachments=json.loads((OUT/'attachments.json').read_text())
supplements=[]
for key,entry in attachments.items():
    for at in entry.get('attachments',[]):
        path=at.get('path') or ''
        if not path.lower().endswith('.docx'):continue
        with zipfile.ZipFile(path) as archive:
            xml=ET.fromstring(archive.read('word/document.xml'))
            text='\n'.join(n.text or '' for n in xml.iter() if n.tag.endswith('}t'))
            images=[]
            for name in archive.namelist():
                if name.startswith('word/media/'):
                    imagepath=TMP/f"{key}-{Path(name).name}"
                    imagepath.write_bytes(archive.read(name))
                    try:
                        result=subprocess.run(['tesseract',str(imagepath),'stdout','--psm','11'],capture_output=True,text=True,timeout=60)
                        images.append({'image':str(imagepath),'ocr':result.stdout})
                    except Exception as error:
                        images.append({'image':str(imagepath),'error':str(error)})
            supplements.append({'key':key,'attachment_key':at['attachmentKey'],'path':path,'text':text,'images':images})
            print('SUPPLEMENT',key,at['attachmentKey'],text[:2400],flush=True)
            for image in images:
                if re.search(r'questionnaire|your (?:age|gender)|how do you|thermal sensation|how would you',image.get('ocr',''),re.I):
                    print('IMAGE_FORM',key,image['image'],image['ocr'][:1500],flush=True)
(OUT/'supplement-screen.json').write_text(json.dumps(supplements,ensure_ascii=False,indent=2))
choices={
'NUCF9HM4':[15], 'GTDJZRWB':[28], 'PDXNPVZY':[18], 'XAHVYPMQ':[21],
'GWB283AN':[4], 'M3QDAIJD':[4], 'DLE68VCC':[4], 'B2IM6DEP':[4],
'4TPRD5QN':[4], '34DYFTQ5':[3], 'ARWBQYRG':[17], 'YJ2RXR3M':[7],
'CYSMLD77':[12,13], 'JU9743QF':[19,20], 'FRS2WNCZ':[17,18],
'T6ST248V':[5], 'NMPH3LLM':[18], 'XMLG6VB7':[16], 'KGNEW4RS':[5],
}
records=[]
for key,pages in choices.items():
    pdf=next((a for a in attachments.get(key,{}).get('attachments',[]) if (a.get('path') or '').lower().endswith('.pdf')),None)
    if not pdf:continue
    with pymupdf.open(pdf['path']) as doc:
        for page in pages:
            if page>len(doc):continue
            dest=TMP/f'{key}-{page}.png';doc[page-1].get_pixmap(matrix=pymupdf.Matrix(1.5,1.5)).save(dest)
            records.append({'key':key,'page':page,'attachment_key':pdf['attachmentKey'],'path':pdf['path'],'image':str(dest)})
(OUT/'additional-review-pages.json').write_text(json.dumps(records,indent=2))
for start in range(0,len(records),6):
    sheet=Image.new('RGB',(1800,2540),'#cccccc');draw=ImageDraw.Draw(sheet)
    for j,r in enumerate(records[start:start+6]):
        im=Image.open(r['image']).convert('RGB');im.thumbnail((590,1200));x=(j%3)*600;y=(j//3)*1270
        sheet.paste(im,(x+(600-im.width)//2,y+30));draw.text((x+8,y+8),f'{r["key"]} PDF p.{r["page"]}',fill='black')
    dest=TMP/f'extra-{start//6+1:02}.png';sheet.save(dest);print(dest,flush=True)
