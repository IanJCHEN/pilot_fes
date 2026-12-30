"""2026-12-30. Check remaining questionnaire candidates and scanned publications.

Inputs attached local PDFs. Outputs local OCR and temporary visual review sheets.
"""
import json
from pathlib import Path
import subprocess
import pymupdf
from PIL import Image, ImageDraw

OUT=Path(__file__).resolve().parents[1]
TMP=Path('/private/tmp/pilot-fes-questionnaire-review')
attachments=json.loads((OUT/'attachments.json').read_text())
choices={'XAFTYKTR':[1,4],'XVYZA4G3':[4,5],'SHNGCXEE':[3],
 'CYSMLD77':[15],'NMPH3LLM':[14], 'JU9743QF':[18], 'LVTFCN9Z':[5],
 'ARWBQYRG':[17], '8IIMRKJE':[3], 'T6ST248V':[6], 'B2IM6DEP':[4]}
records=[]
for key,pages in choices.items():
 at=next(t for t in attachments[key]['attachments'] if t.get('path','').lower().endswith('.pdf'))
 with pymupdf.open(at['path']) as doc:
  for page in pages:
   if page>len(doc):continue
   dest=TMP/f'{key}-{page}.png';doc[page-1].get_pixmap(matrix=pymupdf.Matrix(1.5,1.5)).save(dest)
   records.append((key,page,dest))
for st in range(0,len(records),6):
 sheet=Image.new('RGB',(1800,2540),'#ccc');draw=ImageDraw.Draw(sheet)
 for j,(key,page,path) in enumerate(records[st:st+6]):
  im=Image.open(path).convert('RGB');im.thumbnail((590,1200));x=(j%3)*600;y=(j//3)*1270
  sheet.paste(im,(x,y+30));draw.text((x+8,y+8),f'{key} p{page}',fill='black')
 dest=TMP/f'last-{st//6+1}.png';sheet.save(dest);print(dest,flush=True)
for key in ('5IR78B8I',):
 at=next(t for t in attachments[key]['attachments'] if t.get('path','').lower().endswith('.pdf'))
 results=[]
 with pymupdf.open(at['path']) as doc:
  for page in doc:
   if len(page.get_text())>=500:continue
   dest=TMP/f'{key}-{page.number+1}.png';page.get_pixmap(matrix=pymupdf.Matrix(2,2)).save(dest)
   result=subprocess.run(['tesseract',str(dest),'stdout'],capture_output=True,text=True,timeout=60)
   results.append({'page':page.number+1,'text':result.stdout})
 (OUT/f'ocr-{key}.json').write_text(json.dumps(results,indent=2))
