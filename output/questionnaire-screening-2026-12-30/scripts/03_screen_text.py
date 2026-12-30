"""Extract questionnaire evidence from resolved local PDFs, including figure captions.

Date 2026-12-30. Inputs search-results.json and attachments.json.
Outputs text-screen.json and disposable full-text caches under /private/tmp.
"""

import json
from pathlib import Path
import re

import pymupdf

OUT = Path(__file__).resolve().parents[1]
CACHE = Path("/private/tmp/pilot-fes-questionnaire-screen")
CACHE.mkdir(exist_ok=True)
items = json.loads((OUT / "search-results.json").read_text())["items"]
resolved = json.loads((OUT / "attachments.json").read_text())
screen = {}
for key, entry in resolved.items():
    evidence = []
    for attachment in entry.get("attachments", []):
        path = attachment.get("path")
        if not path or not Path(path).is_file():
            continue
        if Path(path).suffix.lower() != ".pdf":
            evidence.append({"attachment": attachment, "other_file": True})
            continue
        try:
            doc = pymupdf.open(path)
            pages = []
            for page in doc:
                text = page.get_text(sort=True)
                mentions = []
                for match in re.finditer(r"questionnair\w*|survey form|survey instrument|sample survey|survey sheet|survey question|appendix|appendices|supplementary|supplemental", text, re.I):
                    a, b = max(0, match.start()-180), min(len(text), match.end()+240)
                    mentions.append(re.sub(r"\s+", " ", text[a:b]))
                image_area = sum(abs(pymupdf.Rect(im["bbox"]).get_area()) for im in page.get_image_info())
                pages.append({"page": page.number+1, "text": text})
                if mentions or len(text.strip()) < 100:
                    evidence.append({"attachment_key": attachment["attachmentKey"], "path": path,
                        "page": page.number+1, "mentions": mentions, "chars": len(text),
                        "image_fraction": round(image_area/page.rect.get_area(), 3)})
            (CACHE / f"{attachment['attachmentKey']}.json").write_text(json.dumps(pages, ensure_ascii=False))
            doc.close()
        except Exception as error:
            evidence.append({"path": path, "error": str(error)})
    screen[key] = evidence
(OUT / "text-screen.json").write_text(json.dumps(screen, ensure_ascii=False, indent=2))
print("ITEMS", len(screen), "WITH_MENTIONS", sum(bool(v) for v in screen.values()))
for key in ("DLMGBCJP", "XD6VK9K3"):
    print("SEED", key, json.dumps(screen.get(key), ensure_ascii=False))

