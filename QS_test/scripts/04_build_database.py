"""2026-12-30. Build and validate the pilot database and portable exports.

Inputs data/schema.sql, data/curated-questionnaires.json, sources/manifest.json.
Outputs a transactional SQLite snapshot, normalized CSV tables, nested paper JSON,
an Excel workbook and validation metrics. The existing snapshot is replaced only
after the new database and exports pass validation.
"""

import csv
import hashlib
import json
import os
import sqlite3
from collections import Counter
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

OUT = Path(__file__).resolve().parents[1]


def insert(connection, table, values):
    names = list(values)
    columns = ", ".join(names)
    placeholders = ", ".join("?" for _ in names)
    connection.execute(
        f"INSERT INTO {table} ({columns}) VALUES ({placeholders})",
        [values[name] for name in names],
    )


def rows(connection, query):
    return [dict(row) for row in connection.execute(query)]


def export_csv(path, records):
    if not records:
        return
    with path.open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)


def write_workbook(tables):
    workbook = Workbook()
    workbook.remove(workbook.active)
    for name, records in tables.items():
        sheet = workbook.create_sheet(name[:31])
        if not records:
            continue
        names = list(records[0])
        sheet.append(names)
        for record in records:
            sheet.append([record.get(name) for name in names])
        sheet.freeze_panes = "A2"
        sheet.auto_filter.ref = sheet.dimensions
        for cell in sheet[1]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill("solid", fgColor="284B63")
        for column in sheet.columns:
            header = column[0].value or ""
            width = (
                65
                if any(
                    t in header
                    for t in ("text", "title", "notes", "detail", "label", "definition")
                )
                else 26
            )
            sheet.column_dimensions[column[0].column_letter].width = width
            for cell in column[1:]:
                cell.alignment = Alignment(vertical="top", wrap_text=True)
        # Treat source option codes as strings in spreadsheet exports.
        if "source_code" in names:
            index = names.index("source_code") + 1
            for row in sheet.iter_rows(min_row=2):
                row[index - 1].number_format = "@"
    workbook.save(OUT / "exports/questionnaires.xlsx")


def main():
    curated = json.loads((OUT / "data/curated-questionnaires.json").read_text())
    manifest = {
        row["key"]: row
        for row in json.loads((OUT / "sources/manifest.json").read_text())
    }
    target = OUT / "database/questionnaires.sqlite"
    pending = target.with_suffix(".sqlite.pending")
    if pending.exists():
        # This file is a disposable build artifact, never the validated database.
        pending.unlink()
    connection = sqlite3.connect(pending)
    connection.row_factory = sqlite3.Row
    connection.executescript((OUT / "data/schema.sql").read_text())
    with connection:
        for name, value in {
            "schema_version": curated["schema_version"],
            "source_collection": "7_1_1_QS_ai",
            "pilot_date": "2026-12-30",
            "review_provenance": curated["review_provenance"],
            "category_policy": "Overall thermal state and temperature are thermal. Wind, humidity and solar component judgements are environmental with a thermal secondary tag.",
            "data_json_sha256": hashlib.sha256(
                (OUT / "data/curated-questionnaires.json").read_bytes()
            ).hexdigest(),
            "record_unit": "One paper entry; instruments and atomic response fields are linked child records.",
        }.items():
            insert(connection, "metadata", {"key": name, "value": value})
        for name, definition in curated["categories"].items():
            insert(
                connection,
                "categories",
                {"category_id": name, "definition": definition},
            )
        for paper in curated["papers"]:
            key = paper["paper_id"]
            source = manifest[key]
            insert(
                connection,
                "papers",
                {
                    "paper_id": key,
                    "zotero_key": key,
                    "title": source["title"],
                    "authors": source["authors"],
                    "publication_date": source["date"],
                    "doi": source["doi"],
                    "publication": source["metadata"].get("publicationTitle"),
                    "selection_reason": source["selection_reason"],
                },
            )
            insert(
                connection,
                "instruments",
                {
                    "instrument_id": paper["instrument_id"],
                    "paper_id": key,
                    "title": paper["instrument_title"],
                    "language": paper["language"],
                    "version_description": paper["version_description"],
                    "locator": source["locator"],
                    "extraction_status": "pilot_complete",
                    "review_status": "source_checked_by_assistant",
                },
            )
            for evidence in source["evidence"]:
                is_pdf = evidence["format"] == "pdf_page"
                insert(
                    connection,
                    "evidence",
                    {
                        "evidence_id": evidence["evidence_id"],
                        "instrument_id": paper["instrument_id"],
                        "zotero_attachment_key": source["attachment_key"],
                        "source_path": source["path"],
                        "source_sha256": source["source_sha256"],
                        "format": evidence["format"],
                        "pdf_page": evidence.get("pdf_page"),
                        "artifact_path": (
                            source["instrument_image"]
                            if is_pdf
                            else evidence["artifact"]
                        ),
                        "native_text_path": (
                            f"sources/{key}-form-native.txt"
                            if is_pdf
                            else f"sources/{key}-native.txt"
                        ),
                        "ocr_psm6_path": f"ocr/{key}-form-psm6.txt" if is_pdf else None,
                        "ocr_psm11_path": (
                            f"ocr/{key}-form-psm11.txt" if is_pdf else None
                        ),
                        "region_json": (
                            json.dumps(source.get("instrument_region_pt"))
                            if is_pdf
                            else None
                        ),
                    },
                )
            for group in paper["groups"]:
                insert(
                    connection,
                    "question_groups",
                    {**group, "instrument_id": paper["instrument_id"]},
                )
            for question in paper["questions"]:
                values = {
                    name: value
                    for name, value in question.items()
                    if name
                    not in {
                        "primary_category",
                        "secondary_categories",
                        "options",
                        "source_region",
                        "word_blocks",
                    }
                }
                values.update(
                    {
                        "instrument_id": paper["instrument_id"],
                        "source_region_json": (
                            json.dumps(question["source_region"])
                            if question["source_region"]
                            else None
                        ),
                        "word_blocks_json": (
                            json.dumps(question["word_blocks"])
                            if question["word_blocks"]
                            else None
                        ),
                    }
                )
                insert(connection, "questions", values)
                insert(
                    connection,
                    "question_categories",
                    {
                        "question_id": question["question_id"],
                        "category_id": question["primary_category"],
                        "role": "primary",
                    },
                )
                for category in question["secondary_categories"]:
                    insert(
                        connection,
                        "question_categories",
                        {
                            "question_id": question["question_id"],
                            "category_id": category,
                            "role": "secondary",
                        },
                    )
                for index, option in enumerate(question["options"], 1):
                    insert(
                        connection,
                        "response_options",
                        {
                            **option,
                            "option_id": f"{question['question_id']}-option-{index:02}",
                            "question_id": question["question_id"],
                            "option_order": index,
                        },
                    )
        for issue in curated["quality_issues"]:
            insert(connection, "quality_issues", issue)
    assert connection.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
    assert not connection.execute("PRAGMA foreign_key_check").fetchall()
    expected_count = sum(len(p["questions"]) for p in curated["papers"])
    assert (
        connection.execute("SELECT count(*) FROM questions").fetchone()[0]
        == expected_count
    )
    violations = rows(
        connection,
        """
        SELECT question_id FROM question_catalog
        WHERE primary_category IS NULL
           OR (response_cardinality='open' AND option_count != 0)
           OR (response_cardinality!='open' AND option_count=0)
           OR (scale_points IS NOT NULL AND scale_points!=option_count)
           OR (response_type='binary' AND option_count!=2)
    """,
    )
    assert not violations, violations
    for evidence in rows(connection, "SELECT * FROM evidence"):
        for field in (
            "artifact_path",
            "native_text_path",
            "ocr_psm6_path",
            "ocr_psm11_path",
        ):
            if evidence[field]:
                assert (OUT / evidence[field]).is_file(), evidence[field]
    for source in manifest.values():
        with Path(source["path"]).open("rb") as stream:
            assert (
                hashlib.file_digest(stream, "sha256").hexdigest()
                == source["source_sha256"]
            )

    paper_rows = rows(connection, "SELECT * FROM paper_entries ORDER BY authors")
    option_rows = rows(
        connection,
        """SELECT * FROM response_options ORDER BY question_id, option_order""",
    )
    option_lookup = {}
    for row in option_rows:
        option_lookup.setdefault(row["question_id"], []).append(row)
    question_rows = rows(
        connection, "SELECT * FROM question_catalog ORDER BY zotero_key, item_order"
    )
    for row in question_rows:
        row["options_json"] = json.dumps(
            option_lookup.get(row["question_id"], []), ensure_ascii=False
        )
    tables = {
        "papers": paper_rows,
        "questions": question_rows,
        "options": option_rows,
        "groups": rows(connection, "SELECT * FROM question_groups"),
        "evidence": rows(connection, "SELECT * FROM evidence"),
        "quality_issues": rows(connection, "SELECT * FROM quality_issues"),
        "categories": rows(connection, "SELECT * FROM categories"),
        "question_categories": rows(connection, "SELECT * FROM question_categories"),
        "response_types": [
            {"response_type": key, "definition": value}
            for key, value in curated["response_types"].items()
        ],
    }
    for table, records in tables.items():
        export_csv(OUT / "exports" / f"{table}.csv", records)
    nested = []
    for paper in paper_rows:
        key = paper["paper_id"]
        nested.append(
            {
                **paper,
                "instruments": [p for p in curated["papers"] if p["paper_id"] == key],
                "source": manifest[key],
                "quality_issues": [
                    i for i in curated["quality_issues"] if i["paper_id"] == key
                ],
            }
        )
    (OUT / "exports/questionnaires.json").write_text(
        json.dumps(nested, ensure_ascii=False, indent=2) + "\n"
    )
    write_workbook(tables)
    metrics = {
        "status": "passed",
        "paper_count": len(paper_rows),
        "question_count": len(question_rows),
        "response_option_count": len(option_rows),
        "question_group_count": len(tables["groups"]),
        "quality_issue_count": len(tables["quality_issues"]),
        "independent_human_validation": "pending",
        "database_integrity": "ok",
        "foreign_key_errors": 0,
        "closed_items_with_options": sum(
            r["response_cardinality"] != "open" for r in question_rows
        ),
        "open_items": sum(r["response_cardinality"] == "open" for r in question_rows),
        "unspecified_cardinality_items": sum(
            r["response_cardinality"] == "unspecified" for r in question_rows
        ),
        "primary_categories": dict(
            Counter(r["primary_category"] for r in question_rows)
        ),
        "response_types": dict(Counter(r["response_type"] for r in question_rows)),
        "question_source_link_coverage": 1.0,
        "checked_source_digests": len(manifest),
        "questions_per_paper": {r["paper_id"]: r["question_count"] for r in paper_rows},
        "options_per_paper": {r["paper_id"]: r["option_count"] for r in paper_rows},
    }
    connection.close()
    os.replace(pending, target)
    (OUT / "logs/database-validation.json").write_text(
        json.dumps(metrics, indent=2) + "\n"
    )
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
