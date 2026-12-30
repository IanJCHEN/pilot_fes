"""2026-12-30. Extract new PDFs and rank form/appendix pages for visual inspection.

Reads MCP-resolved local PDFs. Writes evidence-pages.json and temporary page cache.
"""
import json
import re
from pathlib import Path

import pymupdf

OUT = Path(__file__).resolve().parents[1]
CACHE = Path("/private/tmp/pilot-fes-questionnaire-screen")
data = json.loads((OUT / "search-results.json").read_text())
attachments = json.loads((OUT / "attachments.json").read_text())
records = []
for key, entry in attachments.items():
    item = data["items"].get(key, {}).get("data", {})
    for attachment in entry.get("attachments", []):
        path = attachment.get("path")
        if not path or not path.lower().endswith(".pdf"):
            continue
        cached = CACHE / f"{attachment['attachmentKey']}.json"
        if not cached.exists():
            try:
                with pymupdf.open(path) as doc:
                    pages = [{"page": page.number+1, "text": page.get_text(sort=True)} for page in doc]
                cached.write_text(json.dumps(pages, ensure_ascii=False))
            except Exception as error:
                print("EXTRACTION_ERROR", key, str(error))
                continue
        pages = json.loads(cached.read_text())
        for page in pages:
            text = page["text"]
            flat = re.sub(r"\s+", " ", text)
            lines = [line.strip() for line in text.splitlines() if line.strip()]
            captions = []
            for i, line in enumerate(lines):
                context = " ".join(lines[i:i+3])[:400]
                if re.match(r"^(?:fig(?:ure)?\.?|appendi[xc](?:es)?|table)\s*[A-Z\d.]", line, re.I) and re.search(r"questionnair|survey form|survey sheet|survey content|survey questions|interview form", context, re.I):
                    captions.append(context)
            tail = page["page"] > len(pages)*0.6
            appendix = any(re.match(r"^appendi[xc](?:es)?\b", line, re.I) for line in lines)
            formword = re.search(r"(?:how (?:do|would|are|satisfied)|what (?:is your|are you|do you)|your (?:age|gender)|please (?:select|tick|choose)|questionnaire form|survey form|gender.{0,20}male.{0,20}female)", flat, re.I)
            if captions or (tail and appendix) or (formword and ("thermal" in flat.lower())):
                records.append({"key": key, "attachment_key": attachment["attachmentKey"], "path": path,
                    "page": page["page"], "page_count": len(pages), "title": item.get("title", ""),
                    "item_type": item.get("itemType", ""), "captions": captions,
                    "tail_appendix": bool(tail and appendix), "form_words": bool(formword)})
(OUT / "evidence-pages.json").write_text(json.dumps(records, ensure_ascii=False, indent=2))
print("EVIDENCE_PAGES", len(records), "UNIQUE_ITEMS", len({r['key'] for r in records}))
for row in records:
    if row["captions"]:
        print(row['key'], row['page'],row['title'], json.dumps(row['captions'], ensure_ascii=False))
