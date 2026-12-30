"""2026-12-30. Extract instrument-only regions and OCR each with two layouts.

Input source manifest and original local PDF attachments. Output cropped evidence,
OCR confidence summaries and text. Coordinates use PDF points with a top-left origin.
"""

import csv
import json
import subprocess
import time
from pathlib import Path

import pymupdf

OUT = Path(__file__).resolve().parents[1]
REGIONS = {
    "DLMGBCJP": (88, 135, 502, 701),
    "XD6VK9K3": (125, 52, 470, 593),
    "NTXF2JYZ": (80, 142, 517, 742),
    "BFVKR4WF": (110, 56, 486, 495),
}


def main():
    started = time.monotonic()
    manifest = json.loads((OUT / "sources/manifest.json").read_text())
    metrics = []
    for source in manifest:
        key = source["key"]
        if key == "NTXF2JYZ":
            source["selection_reason"] = (
                "Tiled raster questionnaire with multiple response matrices"
            )
        if key not in REGIONS:
            continue
        page_number = source["evidence"][0]["pdf_page"]
        stem = f"{key}-form"
        with pymupdf.open(source["path"]) as doc:
            page = doc[page_number - 1]
            rect = pymupdf.Rect(REGIONS[key])
            image = OUT / "sources" / f"{stem}.png"
            page.get_pixmap(clip=rect, dpi=300).save(image)
            # A lower-resolution preview keeps visual verification convenient.
            page.get_pixmap(clip=rect, dpi=180).save(
                OUT / "sources" / f"{stem}-preview.png"
            )
            source["instrument_region_pt"] = list(REGIONS[key])
            source["instrument_image"] = str(image.relative_to(OUT))
            source["instrument_native_text"] = page.get_text(clip=rect, sort=True)
            (OUT / "sources" / f"{stem}-native.txt").write_text(
                source["instrument_native_text"]
            )
        for mode in (6, 11):
            prefix = OUT / "ocr" / f"{stem}-psm{mode}"
            subprocess.run(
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
                check=True,
                capture_output=True,
                text=True,
            )
            with prefix.with_suffix(".tsv").open() as stream:
                tokens = [
                    row
                    for row in csv.DictReader(stream, delimiter="\t")
                    if row["text"].strip()
                ]
            confidences = [
                float(row["conf"]) for row in tokens if float(row["conf"]) >= 0
            ]
            metrics.append(
                {
                    "paper_key": key,
                    "psm": mode,
                    "tokens": len(tokens),
                    "mean_confidence": round(sum(confidences) / len(confidences), 2),
                    "low_confidence_tokens": sum(c < 60 for c in confidences),
                    "text": str(prefix.with_suffix(".txt").relative_to(OUT)),
                }
            )
    (OUT / "sources/manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
    )
    (OUT / "logs/crop-ocr-metrics.json").write_text(
        json.dumps(
            {
                "elapsed_seconds": round(time.monotonic() - started, 2),
                "metrics": metrics,
            },
            indent=2,
        )
        + "\n"
    )
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
