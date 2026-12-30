"""2026-12-30. Validate pilot exports and diagnose raw OCR against reviewed labels.

Inputs SQLite database, normalized CSVs, Excel workbook, nested JSON, source text
and curated transcription. Outputs validation results and label-recovery diagnostics.
The OCR reference is the assistant-reviewed pilot transcription. It is not an
independently annotated benchmark or a population accuracy estimate.
"""

import csv
import hashlib
import json
import re
import sqlite3
from collections import defaultdict
from pathlib import Path

from openpyxl import load_workbook

OUT = Path(__file__).resolve().parents[1]


def normalized(value):
    return " ".join(re.findall(r"[a-z0-9]+", value.lower()))


def phrase_recovery(text, labels):
    text = f" {normalized(text)} "
    recovered = [label for label in labels if f" {normalized(label)} " in text]
    missed = [label for label in labels if f" {normalized(label)} " not in text]
    return {
        "total_labels": len(labels),
        "recovered_labels": len(recovered),
        "recovery_fraction": round(len(recovered) / len(labels), 4) if labels else None,
        "missed_labels": missed,
    }


def main():
    data = json.loads((OUT / "data/curated-questionnaires.json").read_text())
    manifest = json.loads((OUT / "sources/manifest.json").read_text())
    database = sqlite3.connect(
        (OUT / "database/questionnaires.sqlite").as_uri() + "?mode=ro", uri=True
    )
    database.row_factory = sqlite3.Row
    checks = []

    def check(name, condition):
        assert condition, name
        checks.append({"name": name, "passed": True})

    check(
        "SQLite integrity",
        database.execute("PRAGMA integrity_check").fetchone()[0] == "ok",
    )
    check(
        "SQLite foreign keys",
        not database.execute("PRAGMA foreign_key_check").fetchall(),
    )
    paper_ids = {r[0] for r in database.execute("SELECT paper_id FROM papers")}
    check(
        "Exactly five unique paper entries",
        paper_ids == {row["paper_id"] for row in data["papers"]}
        and len(paper_ids) == 5,
    )
    table_names = [
        "papers",
        "questions",
        "response_options",
        "question_groups",
        "evidence",
        "quality_issues",
        "categories",
        "question_categories",
    ]
    counts = {
        name: database.execute(f"SELECT COUNT(*) FROM {name}").fetchone()[0]
        for name in table_names
    }
    for name, count in counts.items():
        filename = {"response_options": "options", "question_groups": "groups"}.get(
            name, name
        )
        with (OUT / "exports" / f"{filename}.csv").open(
            encoding="utf-8-sig", newline=""
        ) as stream:
            csv_rows = list(csv.DictReader(stream))
        check(f"CSV row count for {name}", len(csv_rows) == count)
    workbook = load_workbook(
        OUT / "exports/questionnaires.xlsx", read_only=True, data_only=False
    )
    for name, count in counts.items():
        sheetname = {"response_options": "options", "question_groups": "groups"}.get(
            name, name
        )
        check(f"Excel row count for {name}", workbook[sheetname].max_row - 1 == count)
    workbook.close()
    nested = json.loads((OUT / "exports/questionnaires.json").read_text())
    check(
        "Nested JSON one object per paper",
        len(nested) == 5 and {p["paper_id"] for p in nested} == paper_ids,
    )
    all_questions = [q for paper in data["papers"] for q in paper["questions"]]
    check(
        "Nested JSON question count",
        sum(len(i["questions"]) for p in nested for i in p["instruments"])
        == counts["questions"],
    )
    check(
        "Question count equals curated input", len(all_questions) == counts["questions"]
    )
    for paper in data["papers"]:
        for q in paper["questions"]:
            actual = database.execute(
                "SELECT * FROM questions WHERE question_id=?", (q["question_id"],)
            ).fetchone()
            check(
                f"Question wording and type {q['question_id']}",
                actual["text_verbatim"] == q["text_verbatim"]
                and actual["response_type"] == q["response_type"],
            )
            options = database.execute(
                "SELECT * FROM response_options WHERE question_id=? ORDER BY option_order",
                (q["question_id"],),
            ).fetchall()
            check(
                f"Option text/order/codes {q['question_id']}",
                [
                    (o["label_verbatim"], o["source_code"], o["numeric_code"])
                    for o in options
                ]
                == [
                    (o["label_verbatim"], o["source_code"], o["numeric_code"])
                    for o in q["options"]
                ],
            )
    check(
        "Printed Cold code preserved",
        database.execute(
            "SELECT source_code FROM response_options WHERE question_id='WJIG5IUR-part2.sensation' AND label_verbatim='Cold'"
        ).fetchone()[0]
        == "3",
    )
    check(
        "Humidity Weak label preserved",
        database.execute(
            "SELECT label_verbatim FROM response_options WHERE question_id='NTXF2JYZ-perception.humidity_sensation' AND option_order=2"
        ).fetchone()[0]
        == "Weak",
    )
    check(
        "Unprinted sensation codes remain null",
        database.execute(
            "SELECT COUNT(*) FROM response_options WHERE question_id='NTXF2JYZ-thermal_sensation' AND source_code IS NOT NULL"
        ).fetchone()[0]
        == 0,
    )
    check(
        "Graphic scale point counts remain unconfirmed",
        database.execute(
            "SELECT COUNT(*) FROM questions WHERE response_type='graphic_rating_scale' AND scale_points IS NOT NULL"
        ).fetchone()[0]
        == 0,
    )
    check(
        "No None response fabricated for disease checklist",
        database.execute(
            "SELECT COUNT(*) FROM response_options WHERE question_id='XD6VK9K3-9' AND lower(label_verbatim)='none'"
        ).fetchone()[0]
        == 0,
    )
    check(
        "Wind preference environmental and thermal-linked",
        database.execute(
            "SELECT COUNT(*) FROM question_categories WHERE question_id='XD6VK9K3-5.wind_preference' AND ((category_id='environmental' AND role='primary') OR (category_id='thermal' AND role='secondary'))"
        ).fetchone()[0]
        == 2,
    )
    check(
        "All closed items have alternatives",
        database.execute(
            "SELECT COUNT(*) FROM question_catalog WHERE response_cardinality != 'open' AND option_count=0"
        ).fetchone()[0]
        == 0,
    )
    check(
        "Open fields do not have closed options",
        database.execute(
            "SELECT COUNT(*) FROM question_catalog WHERE response_cardinality='open' AND option_count!=0"
        ).fetchone()[0]
        == 0,
    )
    check(
        "All questions have primary categories",
        database.execute(
            "SELECT COUNT(*) FROM question_catalog WHERE primary_category IS NULL"
        ).fetchone()[0]
        == 0,
    )
    check(
        "All options have source-code status",
        database.execute(
            "SELECT COUNT(*) FROM response_options WHERE code_status NOT IN ('printed','not_printed')"
        ).fetchone()[0]
        == 0,
    )
    check(
        "All Word items have XML block locators",
        database.execute(
            "SELECT COUNT(*) FROM questions WHERE instrument_id='WJIG5IUR-instrument' AND word_blocks_json IS NULL"
        ).fetchone()[0]
        == 0,
    )
    check(
        "All PDF items have region locators",
        database.execute(
            "SELECT COUNT(*) FROM questions WHERE instrument_id!='WJIG5IUR-instrument' AND source_region_json IS NULL"
        ).fetchone()[0]
        == 0,
    )
    check(
        "No partial database build published",
        not (OUT / "database/questionnaires.sqlite.pending").exists(),
    )
    for row in manifest:
        with Path(row["path"]).open("rb") as stream:
            check(
                f"Source file hash {row['key']}",
                hashlib.file_digest(stream, "sha256").hexdigest()
                == row["source_sha256"],
            )
    records = []
    per_paper = {p["paper_id"]: p for p in data["papers"]}
    for source in manifest:
        key = source["key"]
        paper = per_paper[key]
        # Repeated matrix labels count separately by question, matching the database.
        labels = [o["label_verbatim"] for q in paper["questions"] for o in q["options"]]
        native_path = (
            OUT
            / "sources"
            / (
                f"{key}-native.txt"
                if source["path"].endswith(".docx")
                else f"{key}-form-native.txt"
            )
        )
        result = {
            "paper_id": key,
            "option_label_count": len(labels),
            "native_text": phrase_recovery(native_path.read_text(), labels),
        }
        if source["path"].endswith(".pdf"):
            for mode in (6, 11):
                text = (OUT / "ocr" / f"{key}-form-psm{mode}.txt").read_text()
                result[f"ocr_psm{mode}"] = phrase_recovery(text, labels)
        records.append(result)
    by_type = defaultdict(list)
    for q in all_questions:
        by_type[q["response_type"]].append(q["question_id"])
    report = {
        "status": "passed",
        "check_count": len(checks),
        "checks": checks,
        "row_counts": counts,
        "response_type_item_ids": dict(by_type),
        "independent_human_validation": "pending",
    }
    (OUT / "logs/validation-checks.json").write_text(
        json.dumps(report, indent=2) + "\n"
    )
    diagnostics = {
        "metric": "Whitespace/punctuation/case-normalized contiguous option-label recovery",
        "reference": "Assistant-reviewed source transcription from the same five-paper purposive pilot",
        "limitations": "Label recovery checks character sequence presence only. It cannot establish row/column association, code correctness, source-question completeness or independent validity.",
        "papers": records,
    }
    (OUT / "logs/ocr-diagnostics.json").write_text(
        json.dumps(diagnostics, ensure_ascii=False, indent=2) + "\n"
    )
    database.close()
    print(
        json.dumps(
            {
                "checks_passed": len(checks),
                "row_counts": counts,
                "label_recovery": [
                    {
                        k: v
                        for k, v in r.items()
                        if k in ("paper_id", "option_label_count")
                        or k.startswith("ocr_")
                        or k == "native_text"
                    }
                    for r in records
                ],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
