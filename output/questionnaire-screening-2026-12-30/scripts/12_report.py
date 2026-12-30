"""2026-12-30. Summarize verified Zotero filing and retain screening limitations.

Inputs confirmed matches and MCP membership receipt. Outputs screening-report.md.
"""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]
matches = json.loads((OUT / 'confirmed-matches.json').read_text())
receipt = json.loads((OUT / 'collection-write-receipt.json').read_text())
coverage = json.loads((OUT / 'library-coverage.json').read_text())
items = json.loads((OUT / 'search-results.json').read_text())['items']
attachments = json.loads((OUT / 'attachments.json').read_text())
assert receipt['verified_matches_present'] == len(matches)
pending = {
    'XMLG6VB7': 'Questionnaire is referenced in online supplementary material. The local attachment contains the main paper.',
    'YVMPCEWV': 'Appendix Figure A is referenced. The questionnaire supplement is absent from the locally attached main paper.',
    'FC4WQAXY': 'Appendix Figure A is referenced. The local PDF points to online supplementary materials.',
    'U8MHR6GK': 'Full questionnaire is referenced as Appendix B. The local PDF points to online supplementary materials.',
    'NMPH3LLM': 'Appendix A questionnaire is referenced. The local PDF points to online supplementary materials.',
    'JU9743QF': 'Appendix Table A3 is referenced. The local PDF points to online supplementary materials.',
    'CYSMLD77': 'A questionnaire appendix is referenced in methods. A reproduced appendix was unconfirmed in the attached PDF.',
    'RWAEUFVN': 'Questionnaire is referenced in supplementary material. The attached main PDF contains questionnaire descriptions.',
    'D59KAAIJ': 'The full questionnaire is referenced as Supplementary Text S1–4. A local questionnaire supplement was unconfirmed.',
}
pending_rows = [{'key': key, 'title': items[key]['data'].get('title'), 'status': value} for key,value in pending.items()]
(OUT / 'unconfirmed-questionnaire-references.json').write_text(json.dumps(pending_rows, ensure_ascii=False, indent=2))
text = [
    '# Outdoor thermal comfort questionnaire search',
    '',
    '## Verified Zotero update',
    '',
    f"Added {len(matches)} existing paper entries to `7_1_1_QS_ai` through Zotero MCP. The target collection key is `HD8X8FPZ`. The collection contained zero entries before this task. All {receipt['verified_matches_present']} matches were retrieved again from the target collection after filing. Existing collection memberships were also checked against the starting metadata.",
    '',
    '## Search coverage',
    '',
    f"Scanned metadata for {coverage['library_records_scanned']} top-level records in the personal library. Title, creator, tag and abstract searches yielded {coverage['candidate_records']} candidate records. Local attachments were resolved through MCP. PDF text and figure/appendix captions were searched, candidate questionnaire pages were visually inspected, and the six attached Word supplements were inspected for text and embedded questionnaire images. Local OCR supported image inspection. All source documents came from the connected local library.",
    '',
    'Lau and Choi (2021) was confirmed at Appendix 1 on PDF page 11. Ma, Tian et al. (2021) was confirmed at Figure 4 on PDF page 6.',
    '',
    '## Inclusion decisions',
    '',
    'Included reproduced questionnaire forms and actual question wording with response options in figures, appendices, separately attached instruments, tables and numbered text. The list identifies extracts, selected parts and results tables containing actual instrument wording. These broader formats were included to support questionnaire design.',
    '',
    'Two studies use simulated outdoor or semi-outdoor VR settings. Their locators explicitly identify this setting. One field study reproduces its park-visiting questionnaire. Its entry identifies that instrument type. These were included as related outdoor thermal comfort questionnaire sources.',
    '',
    'The search supports the confirmed set within accessible attachments. Papers referring to online supplements require the actual questionnaire file to establish attachment availability. The pending records below preserve this limitation. Image-based screening can also miss forms with unusual labels or poor source quality.',
    '',
    '## Confirmed entries and instrument locations',
    '',
    'PDF page numbers use the file page sequence. Word supplement locations use section or figure labels.',
    '',
    '| Zotero key | Date | Paper | Questionnaire location | PDF pages |',
    '|---|---|---|---|---|',
]
for row in matches:
    title = (row['title'] or '').replace('|','\\|')
    pages = ', '.join(map(str,row['pdf_pages'])) or 'Word supplement'
    text.append(f"| {row['key']} | {row['date']} | {title} | {row['locator']} | {pages} |")
text.extend(['', '## Unconfirmed local questionnaire references', '', '| Zotero key | Paper | Status |', '|---|---|---|'])
for row in pending_rows:
    text.append(f"| {row['key']} | {row['title']} | {row['status']} |")
text.extend(['', '## Evidence files', '',
    '- `confirmed-matches.csv` provides the paper inventory, attachment keys, instrument locators and Zotero item links.',
    '- `collection-write-receipt.json` records the membership operations and final verification.',
    '- `target-collection-before.json` and `target-collection-after.json` preserve membership snapshots.',
    '- Dated execution scripts are archived in `scripts/`. Temporary rendered pages and full-text caches are under `/private/tmp/pilot-fes-questionnaire-review` and `/private/tmp/pilot-fes-questionnaire-screen`.', '',
])
(OUT / 'screening-report.md').write_text('\n'.join(text))
print('REPORT', OUT / 'screening-report.md', 'MATCHES', len(matches), 'PENDING', len(pending_rows))
