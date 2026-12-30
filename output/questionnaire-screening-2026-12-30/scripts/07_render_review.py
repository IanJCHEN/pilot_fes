"""2026-12-30. Render identified questionnaire pages into temporary review sheets.

Input evidence-pages.json and manually identified form pages. Output temporary PNGs.
"""
import json
from pathlib import Path
import pymupdf
from PIL import Image, ImageDraw

OUT=Path(__file__).resolve().parents[1]
TMP=Path('/private/tmp/pilot-fes-questionnaire-review'); TMP.mkdir(exist_ok=True)
attachments=json.loads((OUT/'attachments.json').read_text())
choices={
'NFQMQDD9':[5], 'BFVKR4WF':[5], 'NE3BD523':[5], 'NUCF9HM4':[14],
'QTSARLNB':[5], 'YA4ANBW5':[17], 'UCA28PGZ':[6], 'A62F8D7S':[5],
'Q8KKBM33':[13], '5U2TNVMD':[13], 'V5E54HRQ':[5], 'NTXF2JYZ':[4],
'FLT3RHNW':[5], 'QIJ4G3DE':[5,6], 'X9W76WKA':[7], 'LVTFCN9Z':[6],
'LXTM3BQY':[3], 'DLMGBCJP':[11], 'FHQ3AUJ7':[9], '3YEBNH4R':[7],
'IGG4EA8G':[4], 'XLQJEM3W':[5], 'V4LYLRC6':[6], 'L4CRHQIN':[9],
'GTDJZRWB':[27], 'M7BHCHPC':[20], 'KNMHEVS8':[20], '8IIMRKJE':[5],
'JZ6MMJE2':[4], 'XAHVYPMQ':[20], 'X2HIMTTW':[15], 'N6KIE29K':[5],
'XD6VK9K3':[6], 'UK8GPTH2':[9], 'N7YM6PD7':[12,13], 'IKB6U5XZ':[6],
'FWIPXB9T':[6], '2FYB6QCC':[7], 'K22ZCYRE':[6], 'ZHC3RAQL':[5,8],
'KCN2BXUJ':[16], 'UIWKUGWW':[5], 'GRYPZX57':[6], 'PDXNPVZY':[17],
'PJB2LSFL':[15], 'GV8ZSGQL':[14], 'QKMDGZCD':[4], 'L36BH58M':[6],
'R25P482S':[7], 'DIGSTYUU':[3], 'Z7RPRSEQ':[19], 'X2A6KFAL':[18],
'32D8Q5SH':[17,18], 'FC4WQAXY':[16,17], 'U8MHR6GK':[15,16],
}
records=[]
for key,pages in choices.items():
    pdf=next((a for a in attachments.get(key,{}).get('attachments',[]) if (a.get('path') or '').lower().endswith('.pdf')),None)
    if not pdf:continue
    with pymupdf.open(pdf['path']) as doc:
        for page in pages:
            if page>len(doc):continue
            png=TMP/f'{key}-{page}.png'; doc[page-1].get_pixmap(matrix=pymupdf.Matrix(1.5,1.5)).save(png)
            records.append({'key':key,'page':page,'attachment_key':pdf['attachmentKey'],'path':pdf['path'],'image':str(png)})
(OUT/'visual-review-pages.json').write_text(json.dumps(records,indent=2))
for start in range(0,len(records),6):
    batch=records[start:start+6]; sheet=Image.new('RGB',(1800,2540),'#cccccc'); draw=ImageDraw.Draw(sheet)
    for j,r in enumerate(batch):
        im=Image.open(r['image']).convert('RGB');im.thumbnail((590,1200))
        x=(j%3)*600;y=(j//3)*1270
        sheet.paste(im,(x+(600-im.width)//2,y+30))
        draw.text((x+8,y+8),f'{start+j+1} {r["key"]} PDF p.{r["page"]}',fill='black')
    dest=TMP/f'sheet-{start//6+1:02}.png';sheet.save(dest);print(dest)
