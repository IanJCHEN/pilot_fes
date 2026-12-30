"""2026-12-30. Prepare full-set questionnaire and study evidence from local Zotero.

Inputs the 66-item verified screening inventory and authorized local attachments.
Outputs self-contained metadata, PDF/Word text, questionnaire images, OCR and study
reading packets. Each source and artifact carries a content digest or file reference.
"""

import csv
import hashlib
import json
import re
import shutil
import struct
import subprocess
import time
import xml.etree.ElementTree as ET
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "QS_full"
SCREEN = ROOT / "output/questionnaire-screening-2026-12-30"
NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def emf_bitmap(raw, output):
    offset = 0
    while offset + 8 <= len(raw):
        kind, size = struct.unpack_from("<II", raw, offset)
        if size < 8:
            break
        if kind == 81:
            record = raw[offset : offset + size]
            ob, cb, op, cp = struct.unpack_from("<IIII", record, 48)
            dib, pixels = record[ob : ob + cb], record[op : op + cp]
            import io

            bitmap = (
                struct.pack(
                    "<2sIHHI", b"BM", 14 + len(dib) + len(pixels), 0, 0, 14 + len(dib)
                )
                + dib
                + pixels
            )
            Image.open(io.BytesIO(bitmap)).convert("RGB").save(output)
            return True
        offset += size
    return False


def ocr(job):
    image, stem = job
    results = []
    for mode in (6, 11):
        prefix = OUT / "ocr" / f"{stem}-psm{mode}"
        if not prefix.with_suffix(".tsv").exists():
            result = subprocess.run(
                [
                    "tesseract",
                    str(image),
                    str(prefix),
                    "-l",
                    "eng",
                    "--psm",
                    str(mode),
                    "txt",
                    "tsv",
                ],
                capture_output=True,
                text=True,
                timeout=120,
            )
            if result.returncode:
                return {"stem": stem, "error": result.stderr}
        with prefix.with_suffix(".tsv").open() as stream:
            tokens = [
                r for r in csv.DictReader(stream, delimiter="\t") if r["text"].strip()
            ]
        confidence = [float(r["conf"]) for r in tokens if float(r["conf"]) >= 0]
        results.append(
            {
                "psm": mode,
                "token_count": len(tokens),
                "mean_confidence": (
                    round(sum(confidence) / len(confidence), 2) if confidence else None
                ),
                "low_confidence_tokens": sum(x < 60 for x in confidence),
                "text": str(prefix.with_suffix(".txt").relative_to(OUT)),
            }
        )
    return {"stem": stem, "runs": results}


def main():
    start = time.monotonic()
    for name in (
        "sources",
        "sources/forms",
        "sources/fulltext",
        "sources/study_packets",
        "ocr",
        "data",
        "database",
        "exports",
        "reports",
        "logs",
    ):
        (OUT / name).mkdir(parents=True, exist_ok=True)
    matches = json.loads((SCREEN / "confirmed-matches.json").read_text())
    metadata = json.loads((SCREEN / "search-results.json").read_text())["items"]
    attachments = json.loads((SCREEN / "attachments.json").read_text())
    manifest = []
    jobs = []
    for match in matches:
        key = match["key"]
        item = {
            "paper_id": key,
            "metadata": metadata[key]["data"],
            "questionnaire_locator": match["locator"],
            "questionnaire_attachment_key": match["attachment_key"],
            "questionnaire_pdf_pages": match["pdf_pages"],
            "sources": [],
            "form_evidence": [],
            "safety_status": "CLEARED",
            "safety_basis": "Published studies and blank instruments from the authorized local library",
        }
        for attachment in attachments[key]["attachments"]:
            source = Path(attachment.get("path") or "")
            if not source.is_file() or source.suffix.lower() not in (".pdf", ".docx"):
                continue
            source_id = attachment["attachmentKey"]
            record = {**attachment, "source_sha256": sha(source)}
            if source.suffix.lower() == ".pdf":
                output = OUT / "sources/fulltext" / f"{source_id}.json"
                cache = (
                    Path("/private/tmp/pilot-fes-questionnaire-screen")
                    / f"{source_id}.json"
                )
                if not output.exists():
                    if cache.exists():
                        shutil.copyfile(cache, output)
                    else:
                        with pymupdf.open(source) as doc:
                            write(
                                output,
                                [
                                    {
                                        "page": p.number + 1,
                                        "text": p.get_text(sort=True),
                                    }
                                    for p in doc
                                ],
                            )
                pages = json.loads(output.read_text())
                record.update(
                    {
                        "format": "pdf",
                        "page_count": len(pages),
                        "fulltext": str(output.relative_to(OUT)),
                    }
                )
                if source_id == match["attachment_key"]:
                    with pymupdf.open(source) as doc:
                        form_pages = sorted(
                            set(match["pdf_pages"])
                            | ({16, 18} if key == "ARWBQYRG" else set())
                        )
                        for number in form_pages:
                            if number > len(doc):
                                raise ValueError(
                                    f"{key}: questionnaire page {number} exceeds PDF length"
                                )
                            page = doc[number - 1]
                            stem = f"{key}-{source_id}-p{number}"
                            image = OUT / "sources/forms" / f"{stem}.png"
                            if not image.exists():
                                page.get_pixmap(dpi=300).save(image)
                            preview = image.with_name(stem + "-preview.png")
                            if not preview.exists():
                                page.get_pixmap(dpi=120).save(preview)
                            native = OUT / "sources/forms" / f"{stem}-native.txt"
                            native.write_text(page.get_text(sort=True))
                            item["form_evidence"].append(
                                {
                                    "evidence_id": stem,
                                    "attachment_key": source_id,
                                    "pdf_page": number,
                                    "image": str(image.relative_to(OUT)),
                                    "native_text": str(native.relative_to(OUT)),
                                    "format": "pdf_page",
                                }
                            )
                            jobs.append((image, stem))
            else:
                with zipfile.ZipFile(source) as archive:
                    xml = archive.read("word/document.xml")
                    body = ET.fromstring(xml).find("w:body", NS)
                    blocks = []
                    for i, child in enumerate(body, 1):
                        texts = (
                            [
                                "".join(t.text or "" for t in p.findall(".//w:t", NS))
                                for p in child.findall(".//w:p", NS)
                            ]
                            if child.tag.endswith("}tbl")
                            else [
                                "".join(
                                    t.text or "" for t in child.findall(".//w:t", NS)
                                )
                            ]
                        )
                        if any(texts):
                            blocks.append(
                                {
                                    "block": i,
                                    "text": "\n".join(texts),
                                    "tag": child.tag.rsplit("}", 1)[-1],
                                }
                            )
                    output = OUT / "sources/fulltext" / f"{source_id}.json"
                    write(output, blocks)
                    record.update(
                        {"format": "docx", "fulltext": str(output.relative_to(OUT))}
                    )
                    if source_id == match["attachment_key"]:
                        item["form_evidence"].append(
                            {
                                "evidence_id": f"{key}-{source_id}-word",
                                "attachment_key": source_id,
                                "format": "docx_xml",
                                "word_blocks": str(output.relative_to(OUT)),
                            }
                        )
                        for member in archive.namelist():
                            if not member.startswith("word/media/"):
                                continue
                            raw = archive.read(member)
                            dest = OUT / "sources/forms" / f"{key}-{Path(member).name}"
                            if Path(member).suffix.lower() == ".emf":
                                png = dest.with_suffix(".png")
                                if not png.exists() and not emf_bitmap(raw, png):
                                    continue
                                dest = png
                            else:
                                dest.write_bytes(raw)
                            try:
                                with Image.open(dest) as im:
                                    if im.width < 350 or im.height < 250:
                                        continue
                            except OSError:
                                continue
                            item["form_evidence"].append(
                                {
                                    "evidence_id": dest.stem,
                                    "attachment_key": source_id,
                                    "format": "docx_image",
                                    "image": str(dest.relative_to(OUT)),
                                    "member": member,
                                }
                            )
                            jobs.append((dest, dest.stem))
            item["sources"].append(record)
        # Distinguish the survey supplement from the main paper used for study context.
        pdfs = [s for s in item["sources"] if s["format"] == "pdf"]
        main = max(pdfs, key=lambda s: s["page_count"]) if pdfs else None
        if main:
            item["main_attachment_key"] = main["attachmentKey"]
            pages = json.loads((OUT / main["fulltext"]).read_text())
            packet = []
            for p in pages:
                text = p["text"]
                if p["page"] <= 7 or re.search(
                    r"(?:survey|experiment|fieldwork|measurement).{0,65}(?:\d{4}|January|February|March|April|May|June|July|August|September|October|November|December|a\.m\.|p\.m\.)",
                    text,
                    re.I,
                ):
                    if p["page"] <= 7:
                        packet.append(p)
                    else:
                        # Save later date/time evidence with context, preserving page.
                        snippets = []
                        for m in re.finditer(
                            r"(?:survey|experiment|fieldwork|measurement).{0,65}(?:\d{4}|January|February|March|April|May|June|July|August|September|October|November|December|a\.m\.|p\.m\.)",
                            text,
                            re.I,
                        ):
                            snippets.append(
                                text[max(0, m.start() - 120) : m.end() + 250]
                            )
                        packet.append(
                            {"page": p["page"], "text": "\n[...]\n".join(snippets)}
                        )
            write(OUT / "sources/study_packets" / f"{key}.json", packet)
        manifest.append(item)
    write(OUT / "sources/manifest.json", manifest)
    print("PAPERS", len(manifest), "OCR_IMAGES", len(jobs), flush=True)
    results = []
    with ThreadPoolExecutor(max_workers=4) as pool:
        for i, result in enumerate(pool.map(ocr, jobs), 1):
            results.append(result)
            if i % 10 == 0:
                print("OCR", i, "/", len(jobs), flush=True)
    write(OUT / "logs/ocr-runs.json", results)
    write(
        OUT / "logs/preparation.json",
        {
            "papers": len(manifest),
            "ocr_images": len(jobs),
            "errors": sum("error" in r for r in results),
            "seconds": round(time.monotonic() - start, 2),
        },
    )
    print("PREPARED", len(manifest), "papers", flush=True)


if __name__ == "__main__":
    main()
