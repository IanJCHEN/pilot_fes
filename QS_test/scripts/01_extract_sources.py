"""Questionnaire pilot source extraction, 2026-12-30.

Input five verified questionnaire attachments from the prior Zotero screening.
Output source manifests, source-page crops, native text, OCR text and token boxes.
Runs local PyMuPDF and Tesseract. Re-running preserves completed OCR artifacts.
"""

import csv
import hashlib
import json
import platform
import subprocess
import time
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "QS_test"
SCREEN = ROOT / "output/questionnaire-screening-2026-12-30"
SELECTION = {
    "DLMGBCJP": {
        "pages": [11],
        "reason": "Raster appendix with environmental and thermal items",
    },
    "XD6VK9K3": {
        "pages": [6],
        "reason": "Raster multi-part form, matrix questions and health checklist",
    },
    "NTXF2JYZ": {
        "pages": [4],
        "reason": "Tiled raster questionnaire with multiple response matrices",
    },
    "BFVKR4WF": {
        "pages": [5],
        "reason": "Table-form questionnaire with embedded response options",
    },
    "WJIG5IUR": {
        "pages": [],
        "reason": "Separate Word supplement with explicit multi-section questionnaire",
    },
}
NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def main():
    start = time.monotonic()
    for directory in (
        "sources",
        "ocr",
        "data",
        "database",
        "exports",
        "logs",
        "reports",
    ):
        (OUT / directory).mkdir(parents=True, exist_ok=True)
    matches = {
        row["key"]: row
        for row in json.loads((SCREEN / "confirmed-matches.json").read_text())
    }
    all_metadata = json.loads((SCREEN / "search-results.json").read_text())["items"]
    manifest = []
    for key, specification in SELECTION.items():
        row = matches[key]
        path = Path(row["path"])
        record = {
            **row,
            "selection_reason": specification["reason"],
            "source_sha256": digest(path),
            "metadata": all_metadata[key]["data"],
            "safety_status": "CLEARED",
            "safety_basis": "Published paper and blank questionnaire instrument from authorized local library",
            "evidence": [],
        }
        if path.suffix.lower() == ".docx":
            with zipfile.ZipFile(path) as archive:
                xml = archive.read("word/document.xml")
                document = ET.fromstring(xml)
                blocks = []
                for index, child in enumerate(document.find("w:body", NS), 1):
                    text = "".join(
                        node.text or "" for node in child.findall(".//w:t", NS)
                    )
                    if text.strip():
                        blocks.append(
                            {
                                "block": index,
                                "tag": child.tag.rsplit("}", 1)[-1],
                                "text": text,
                            }
                        )
                destination = OUT / "sources" / f"{key}-word-blocks.json"
                write_json(destination, blocks)
                (OUT / "sources" / f"{key}-native.txt").write_text(
                    "\n".join(b["text"] for b in blocks)
                )
                (OUT / "sources" / f"{key}-document.xml").write_bytes(xml)
                record["evidence"].append(
                    {
                        "evidence_id": f"{key}-word",
                        "format": "docx_xml",
                        "artifact": str(destination.relative_to(OUT)),
                        "block_count": len(blocks),
                    }
                )
        else:
            with pymupdf.open(path) as document:
                for page_number in specification["pages"]:
                    page = document[page_number - 1]
                    # Store original page and native token boxes. Source region selection
                    # is documented separately so an auditor can inspect the full page.
                    stem = f"{key}-p{page_number}"
                    image_path = OUT / "sources" / f"{stem}.png"
                    if not image_path.exists():
                        page.get_pixmap(dpi=300).save(image_path)
                    native = page.get_text(sort=True)
                    (OUT / "sources" / f"{stem}-native.txt").write_text(native)
                    write_json(
                        OUT / "sources" / f"{stem}-native-words.json",
                        page.get_text("words", sort=True),
                    )
                    modes = []
                    for mode in (6, 11):
                        prefix = OUT / "ocr" / f"{stem}-psm{mode}"
                        if not prefix.with_suffix(".tsv").exists():
                            subprocess.run(
                                [
                                    "tesseract",
                                    str(image_path),
                                    str(prefix),
                                    "-l",
                                    "eng",
                                    "--psm",
                                    str(mode),
                                    "txt",
                                    "tsv",
                                ],
                                check=True,
                                capture_output=True,
                                text=True,
                            )
                        with prefix.with_suffix(".tsv").open() as stream:
                            tokens = [
                                r
                                for r in csv.DictReader(stream, delimiter="\t")
                                if r.get("text", "").strip()
                            ]
                        confidences = [
                            float(t["conf"]) for t in tokens if float(t["conf"]) >= 0
                        ]
                        modes.append(
                            {
                                "psm": mode,
                                "tokens": len(tokens),
                                "mean_token_confidence": (
                                    round(sum(confidences) / len(confidences), 2)
                                    if confidences
                                    else None
                                ),
                                "low_confidence_tokens": sum(
                                    c < 60 for c in confidences
                                ),
                                "text": str(
                                    prefix.with_suffix(".txt").relative_to(OUT)
                                ),
                                "boxes": str(
                                    prefix.with_suffix(".tsv").relative_to(OUT)
                                ),
                            }
                        )
                    record["evidence"].append(
                        {
                            "evidence_id": stem,
                            "format": "pdf_page",
                            "pdf_page": page_number,
                            "page_width_pt": page.rect.width,
                            "page_height_pt": page.rect.height,
                            "image": str(image_path.relative_to(OUT)),
                            "dpi": 300,
                            "native_text": f"sources/{stem}-native.txt",
                            "native_characters": len(native),
                            "ocr": modes,
                        }
                    )
        manifest.append(record)
        print("EXTRACTED", key, len(record["evidence"]), flush=True)
    write_json(OUT / "sources" / "manifest.json", manifest)
    versions = {
        "python": platform.python_version(),
        "pymupdf": pymupdf.VersionBind,
        "tesseract": subprocess.run(
            ["tesseract", "--version"], capture_output=True, text=True, check=True
        ).stdout.splitlines()[0],
        "elapsed_seconds": round(time.monotonic() - start, 2),
        "paper_count": len(manifest),
        "pdf_pages": sum(
            len(s["evidence"]) for s in manifest if s["path"].endswith(".pdf")
        ),
        "sample_design": "Purposive five-paper workflow test with image figures, a vector form, a table-form instrument and a Word supplement",
    }
    write_json(OUT / "logs" / "extraction-run.json", versions)
    print(json.dumps(versions, indent=2))


if __name__ == "__main__":
    main()
