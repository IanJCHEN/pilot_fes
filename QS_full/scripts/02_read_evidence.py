"""2026-12-30. Print bounded source packets for source-linked extraction review.

Usage keys followed by --study or --forms. Inputs prepared source manifest and
OCR. Study mode preserves PDF content order to reduce two-column interleaving.
"""

import argparse
import json
import re
from pathlib import Path

import pymupdf

OUT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("keys", nargs="+")
    parser.add_argument("--study", action="store_true")
    parser.add_argument("--limit", type=int, default=3800)
    args = parser.parse_args()
    manifest = {
        x["paper_id"]: x
        for x in json.loads((OUT / "sources/manifest.json").read_text())
    }
    for key in args.keys:
        source = manifest[key]
        print("\n###", key, source["metadata"]["title"])
        if args.study:
            main = next(
                s
                for s in source["sources"]
                if s["attachmentKey"] == source["main_attachment_key"]
            )
            dest = OUT / "sources/fulltext" / f'{main["attachmentKey"]}-ordered.json'
            if not dest.exists():
                with pymupdf.open(main["path"]) as doc:
                    pages = [
                        {"page": p.number + 1, "text": p.get_text(sort=False)}
                        for p in doc
                    ]
                dest.write_text(json.dumps(pages, ensure_ascii=False))
            pages = json.loads(dest.read_text())
            candidates = []
            for p in pages:
                if p["page"] > min(10, len(pages) * 0.65 + 1):
                    continue
                text = re.sub(r"\s+", " ", p["text"])
                for pat, weight in [
                    (
                        r"(?:the (?:study|survey|experiment|field)|our (?:study|survey)|field (?:surveys|measurements)|questionnaire surveys?|survey campaign|data collection).{0,100}(?:located|conducted|carried out|performed|began|started|from|between|took place|lasted|selected)",
                        3,
                    ),
                    (
                        r"(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|fourteen|eighteen)\s+(?:study |survey |typical )?(?:sites|parks|locations|squares|spaces|points)\s+(?:were|in|selected)",
                        2,
                    ),
                    (
                        r"(?:January|February|March|April|May|June|July|August|September|October|November|December).{0,35}(?:20\d\d|19\d\d)|\d{1,2}:\d{2}\s*(?:a\.?m\.?|p\.?m\.?)?",
                        1,
                    ),
                ]:
                    for m in re.finditer(pat, text, re.I):
                        if p["page"] == 1 and weight < 3:
                            continue
                        a = max(0, m.start() - 100)
                        b = min(len(text), m.end() + 310)
                        candidates.append((weight, p["page"], a, text[a:b]))
            selected = []
            used = {}
            for weight, page, a, text in sorted(
                candidates, key=lambda x: (-x[0], x[1], x[2])
            ):
                if any(abs(a - v) < 200 for v in used.get(page, [])):
                    continue
                selected.append((page, a, text))
                used.setdefault(page, []).append(a)
                if sum(len(t) for _, _, t in selected) > args.limit:
                    break
            for page, a, text in sorted(selected):
                print("p", page, text)
        else:
            for e in source["form_evidence"]:
                if e["format"] == "docx_xml":
                    blocks = json.loads((OUT / e["word_blocks"]).read_text())
                    print(
                        "WORD",
                        "\n".join(f"B{b['block']} {b['text']}" for b in blocks)[
                            : args.limit
                        ],
                    )
                elif e["format"] in ("pdf_page", "docx_image"):
                    file = OUT / "ocr" / (e["evidence_id"] + "-psm6.txt")
                    print("EVIDENCE", e["evidence_id"])
                    print(file.read_text()[: args.limit])


if __name__ == "__main__":
    main()
