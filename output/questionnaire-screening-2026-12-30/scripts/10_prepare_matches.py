"""2026-12-30. Record page-verified questionnaire matches for Zotero filing.

Inputs archived metadata, attachment inventory and direct visual inspection.
Output confirmed-matches.json and confirmed-matches.csv with source locators.
"""

import csv
import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]
items = json.loads((OUT / 'search-results.json').read_text())['items']
attachments = json.loads((OUT / 'attachments.json').read_text())

# These locators were checked against locally attached source documents.
matches = {
    'DLMGBCJP': ([11], 'Appendix 1', 'questionnaire form'),
    'XD6VK9K3': ([6], 'Figure 4', 'questionnaire form'),
    'L4CRHQIN': ([9], 'Figure 4', 'questionnaire form'),
    'NFQMQDD9': ([5], 'Figure 2', 'questionnaire form'),
    'BFVKR4WF': ([5], 'Table 3', 'questionnaire reproduced in table'),
    'NE3BD523': ([5], 'Table 2', 'questionnaire items and response options'),
    'NUCF9HM4': ([14, 15], 'Appendix A1, form continues on PDF page 15', 'questionnaire form'),
    'QTSARLNB': ([5], 'Table 3', 'questionnaire items and response options'),
    'YA4ANBW5': ([17], 'Appendix A', 'questionnaire form'),
    'UCA28PGZ': ([6], 'Figure 4', 'questionnaire form'),
    'A62F8D7S': ([5], 'Table 1', 'thermal sensation and comfort questionnaire items'),
    'Q8KKBM33': ([13], 'Appendix A, Figure S1', 'questionnaire form'),
    '5U2TNVMD': ([13], 'Appendix A', 'questionnaire items and response options'),
    'V5E54HRQ': ([5], 'Figure 3', 'questionnaire form'),
    'NTXF2JYZ': ([4], 'Figure 2', 'questionnaire form'),
    'FLT3RHNW': ([5], 'Figure 4', 'questionnaire form'),
    'QIJ4G3DE': ([5, 6], 'Figures 4 and 5, parts 1–4', 'questionnaire form'),
    'X9W76WKA': ([7], 'Appendix', 'questionnaire form'),
    'LVTFCN9Z': ([6], 'Figure 5; simulated semi-outdoor VR experiment', 'questionnaire form'),
    'LXTM3BQY': ([3], 'Figure 2', 'questionnaire form'),
    'FHQ3AUJ7': ([9], 'Figure 2', 'questionnaire form'),
    '3YEBNH4R': ([7], 'Figure 5', 'questionnaire form'),
    'IGG4EA8G': ([4], 'Figure 2, digital questionnaire screenshot and English copy', 'questionnaire form'),
    'XLQJEM3W': ([5], 'Table 4', 'questionnaire items and response options'),
    'V4LYLRC6': ([6], 'Table 1', 'questionnaire form'),
    'GTDJZRWB': ([27, 28], 'Appendix A, form on PDF page 28', 'questionnaire form'),
    'M7BHCHPC': ([20], 'Appendix A', 'questionnaire form'),
    'KNMHEVS8': ([20], 'Appendix C, Figure A13', 'questionnaire form'),
    '8IIMRKJE': ([5], 'Figure 4; park-visiting questionnaire in a thermal comfort study', 'related study questionnaire form'),
    'JZ6MMJE2': ([4], 'Figure 3', 'questionnaire form'),
    'XAHVYPMQ': ([20, 21], 'Appendix B', 'questionnaire form'),
    'X2HIMTTW': ([15], 'Table 11', 'questionnaire form'),
    'N6KIE29K': ([5], 'Figure 2', 'questionnaire form'),
    'UK8GPTH2': ([9, 10], 'Table 3 and continuation', 'questionnaire form'),
    'N7YM6PD7': ([12, 13], 'Appendix 1', 'questionnaire form'),
    'IKB6U5XZ': ([6], 'Table 4', 'questionnaire form'),
    'FWIPXB9T': ([6], 'Figure 4', 'questionnaire form'),
    '2FYB6QCC': ([7], 'Figure 4', 'questionnaire form'),
    'K22ZCYRE': ([6], 'Figure 3', 'questionnaire form'),
    'ZHC3RAQL': ([5, 8], 'Tables 2 and 5, questionnaire parts 1 and 2', 'questionnaire form'),
    'KCN2BXUJ': ([16], 'Appendix A', 'questionnaire items and response options'),
    'UIWKUGWW': ([5], 'Table 2', 'questionnaire items and response options'),
    'GRYPZX57': ([6], 'Table 3', 'questionnaire form'),
    'PDXNPVZY': ([17, 18], 'Appendix A, form on PDF page 18', 'questionnaire form'),
    'PJB2LSFL': ([15], 'Appendix B', 'questionnaire form'),
    'GV8ZSGQL': ([14], 'Appendix 1', 'questionnaire form'),
    'QKMDGZCD': ([4], 'Table 2, dynamic thermal-walk questions', 'thermal questionnaire extract'),
    'L36BH58M': ([6, 7], 'Table 7, actual questions and answer choices with response statistics', 'questionnaire reproduced in results table'),
    'R25P482S': ([7], 'Table 2', 'questionnaire items and response options'),
    '32D8Q5SH': ([18], 'Appendix', 'questionnaire form'),
    'GWB283AN': ([4], 'Figure 3', 'questionnaire form'),
    'M3QDAIJD': ([4], 'Figure 3', 'questionnaire form'),
    'DLE68VCC': ([4], 'Figure 3', 'questionnaire form, selected part'),
    'CQI7SZB4': ([17], 'Appendix', 'questionnaire form'),
    'YDVVCGZX': ([3, 4], 'Section 2.3, numbered questions, answer choices and survey rationale', 'questionnaire reproduced as numbered text'),
    'XAFTYKTR': ([1, 2, 3, 4], 'Attached four-page thermal comfort survey', 'separately attached questionnaire form'),
    'XVYZA4G3': ([5], 'Table 2', 'questionnaire items and response options'),
    'SHNGCXEE': ([3], 'Table 1, extract related to thermal environment', 'thermal questionnaire extract'),
    'B2IM6DEP': ([4], 'Table 2, questions 20 and 22', 'thermal questionnaire extract'),
    'ARWBQYRG': ([17], 'Appendix 3; simulated outdoor waterfront VR experiment', 'questionnaire form'),
}
supplement_matches = {
    'KGNEW4RS': ('QCY4GJ8P', 'Supplement, Thermal comfort questionnaire, questions 1–17', 'questionnaire form'),
    'MES3FGQF': ('5DDSXSJG', 'Supplement Appendix A, Figure A', 'questionnaire form embedded as image'),
    '7L43E6XI': ('P4MM4XCZ', 'Supplement Appendix C, Melbourne and Guangzhou/Zhuhai surveys', 'questionnaire forms'),
    'WJIG5IUR': ('V37QNIZW', 'Supplement Appendix I, parts 1–3', 'questionnaire form'),
    'KS9Q7E4P': ('DYICI3DV', 'Supplement Online Resource 1; embedded EMF questionnaire image', 'questionnaire form embedded as image'),
    'T9W5V9HG': ('QR9675XW', 'Supplement Appendix 4, online biometeorological survey', 'questionnaire form'),
}
rows = []
for key, (pages, locator, kind) in matches.items():
    files = [a for a in attachments[key]['attachments'] if (a.get('path') or '').lower().endswith('.pdf')]
    if key == 'XAFTYKTR':
        # Its first attachment is the four-page survey, independently checked visually.
        attachment = files[0]
    else:
        attachment = files[0]
    rows.append({'key': key, 'attachment_key': attachment['attachmentKey'], 'pdf_pages': pages,
                 'locator': locator, 'evidence_type': kind, 'path': attachment['path']})
for key, (attachment_key, locator, kind) in supplement_matches.items():
    attachment = next(a for a in attachments[key]['attachments'] if a['attachmentKey'] == attachment_key)
    rows.append({'key': key, 'attachment_key': attachment_key, 'pdf_pages': [],
                 'locator': locator, 'evidence_type': kind, 'path': attachment['path']})
for row in rows:
    item = items[row['key']]['data']
    row.update({'title': item.get('title'), 'date': item.get('date'), 'doi': item.get('DOI', ''),
                'authors': '; '.join((c.get('lastName', c.get('name', '')) + ', ' + c.get('firstName', '')).strip(', ') for c in item.get('creators', [])),
                'zotero_link': f"zotero://select/library/items/{row['key']}"})
rows.sort(key=lambda r: (r['authors'], r['date'] or ''))
(OUT/'confirmed-matches.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2))
fields = ['key','authors','date','title','doi','attachment_key','pdf_pages','locator','evidence_type','zotero_link']
with (OUT/'confirmed-matches.csv').open('w',newline='') as stream:
    writer=csv.DictWriter(stream,fieldnames=fields,extrasaction='ignore');writer.writeheader();writer.writerows(rows)
print('CONFIRMED', len(rows))
for row in rows: print(row['key'],row['date'],row['title'],row['locator'])
