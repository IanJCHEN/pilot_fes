"""Build the two-page bilingual questionnaire PDF from its Markdown source.

Inputs questionnaire.md and print.css. Outputs questionnaire.html/.pdf, rendered
page previews, validation receipts, an action log and execution-script archive.
"""

import hashlib
import json
import re
import shutil
import subprocess
import sys
import unicodedata
from datetime import UTC, datetime
from pathlib import Path

import pymupdf
from markdown_it import MarkdownIt

OUT = Path(__file__).resolve().parents[1]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    subprocess.run(
        [sys.executable, str(OUT / "scripts/layout_questionnaire.py")], check=True
    )
    subprocess.run(["node", str(OUT / "scripts/print_pdf.cjs")], check=True)
    markdown = (OUT / "questionnaire.md").read_text()
    numbers = [int(n) for n in re.findall(r"^### (\d+)\.", markdown, re.M)]
    numbers += [int(n) for n in re.findall(r"^\| \*\*(\d+)\.", markdown, re.M)]
    assert sorted(numbers) == list(range(1, 20)), numbers
    clothing = markdown.split("## Clothing checklist")[1]
    clothing_numbers = [int(n) for n in re.findall(r"^- □ (\d+)\.", clothing, re.M)]
    assert clothing_numbers == list(range(1, 18))
    assert markdown.count("<!-- page-break -->") == 1
    pages = []
    with pymupdf.open(OUT / "questionnaire.pdf") as document:
        assert len(document) == 2
        for page in document:
            assert abs(page.rect.width - 595.28) < 1
            assert abs(page.rect.height - 841.89) < 1
            text = page.get_text()
            assert ("戶外熱舒適問卷" in text) == (page.number == 0)
            assert "Survey No." in text
            assert "\ufffd" not in text
            for block in page.get_text("blocks"):
                assert block[0] >= 20 and block[1] >= 15
                assert block[2] <= page.rect.width - 20
                assert block[3] <= page.rect.height - 15
            page.get_pixmap(dpi=120).save(
                OUT / f"process/questionnaire-page-{page.number+1}.png"
            )
            fonts = page.get_fonts()
            for font in fonts:
                if font[2] == "Type3":
                    assert document.xref_get_key(font[0], "CharProcs")[0] in (
                        "dict",
                        "xref",
                    ), "Type3 glyph programs missing"
                else:
                    assert document.extract_font(font[0])[3], "PDF font program missing"
            pages.append(
                {
                    "page": page.number + 1,
                    "width_pt": page.rect.width,
                    "height_pt": page.rect.height,
                    "text_characters": len(text),
                    "embedded_fonts": len(fonts),
                }
            )
        combined = "\n".join(p.get_text() for p in document)
        assert combined.count("Outdoor Thermal Comfort Questionnaire") == 1
        assert combined.count("戶外熱舒適問卷") == 1
        assert len(document[0].get_images()) >= 2
        # Validate the current editable wording so source edits propagate through
        # the build without depending on phrases from an earlier draft.
        normalized_pdf = re.sub(r"\s+", "", unicodedata.normalize("NFKC", combined))
        text_segments = [
            child.content
            for token in MarkdownIt("commonmark", {"html": True})
            .enable("table")
            .parse(markdown)
            for child in token.children or []
            if child.type == "text" and child.content.strip()
        ]
        for segment in text_segments:
            normalized_segment = re.sub(
                r"\s+", "", unicodedata.normalize("NFKC", segment)
            )
            assert (
                normalized_segment in normalized_pdf
            ), f"Markdown text missing from PDF: {segment}"
        assert "17. Sandals/thongs" in combined
    now = datetime.now(UTC).isoformat()
    report = {
        "checked_at": now,
        "page_count": 2,
        "format": "A4 portrait",
        "question_numbers": sorted(numbers),
        "clothing_item_numbers": clothing_numbers,
        "bilingual_text_extracted": True,
        "current_markdown_text_verified": True,
        "fonts_embedded": True,
        "text_bounds_within_page": True,
        "layout_overlap_check": json.loads(
            (OUT / "process/print-layout.json").read_text()
        ),
        "pages": pages,
        "inputs": {
            name: digest(OUT / name)
            for name in ["requirement.md", "questionnaire.md", "print.css"]
        },
        "outputs": {
            name: digest(OUT / name)
            for name in ["questionnaire.html", "questionnaire.pdf"]
        },
        "translation_status": "Assistant-authored English/Cantonese draft. Cantonese cognitive testing has not been performed.",
    }
    (OUT / "process/validation.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    )
    with (OUT / "process/actions.ndjson").open("a") as stream:
        stream.write(
            json.dumps(
                {
                    "timestamp": now,
                    "action": "Render Markdown through print CSS and Chromium, then validate A4 PDF.",
                    "observation": "Two A4 pages. Questions 1–19 and clothing items 1–17 present. Bilingual text, embedded fonts, content bounds and footer separation passed.",
                    "references": [
                        "process/validation.json",
                        "process/print-layout.json",
                    ],
                }
            )
            + "\n"
        )
    archive = OUT / "process/script-archive"
    archive.mkdir(exist_ok=True)
    for script in (OUT / "scripts").iterdir():
        if script.is_file():
            destination = archive / (
                script.stem + "-" + digest(script)[:12] + script.suffix
            )
            if not destination.exists():
                shutil.copyfile(script, destination)
    print(
        json.dumps(
            {
                "page_count": 2,
                "questions": len(numbers),
                "clothing_items": len(clothing_numbers),
                "validation": "passed",
            }
        )
    )


if __name__ == "__main__":
    main()
