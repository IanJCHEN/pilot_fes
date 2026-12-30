"""2026-12-30. Independently reopen exports, check consistency and inventory files.

Inputs published full-set outputs. Outputs final validation, complete SHA-256
inventory and a content-addressed archive of execution scripts and SQL schema.
"""

import csv
import hashlib
import json
import re
import shutil
import sqlite3
from datetime import UTC, datetime
from pathlib import Path

from openpyxl import load_workbook

OUT = Path(__file__).resolve().parents[1]


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def main():
    connection = sqlite3.connect(
        f'file:{OUT / "database/questionnaires.sqlite"}?mode=ro', uri=True
    )
    connection.row_factory = sqlite3.Row
    assert connection.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
    assert not connection.execute("PRAGMA foreign_key_check").fetchall()
    tables = [
        row[0]
        for row in connection.execute(
            "SELECT name FROM sqlite_master WHERE type IN ('table','view') ORDER BY name"
        )
    ]
    workbook = load_workbook(
        OUT / "exports/questionnaires.xlsx", read_only=True, data_only=False
    )
    for table in tables:
        records = [dict(row) for row in connection.execute(f"SELECT * FROM {table}")]
        fields = [row[1] for row in connection.execute(f"PRAGMA table_info({table})")]
        with (OUT / "exports/csv" / f"{table}.csv").open(
            encoding="utf-8-sig", newline=""
        ) as stream:
            csv_rows = list(csv.DictReader(stream))
        assert len(records) == len(csv_rows)
        for left, right in zip(records, csv_rows, strict=True):
            assert all(
                right[field] == ("" if left[field] is None else str(left[field]))
                for field in fields
            )
        excel_rows = list(workbook[table[:31]].iter_rows())
        assert [cell.value for cell in excel_rows[0]] == fields
        assert len(excel_rows) == len(records) + 1
        for record, cells in zip(records, excel_rows[1:], strict=True):
            for field, cell in zip(fields, cells, strict=True):
                assert (cell.value if cell.value is not None else "") == (
                    record[field] if record[field] is not None else ""
                ), (table, field)
                if isinstance(cell.value, str):
                    assert cell.data_type != "f", (
                        table,
                        field,
                        "unexpected Excel formula",
                    )
    workbook.close()
    nested = json.loads((OUT / "exports/questionnaires.json").read_text())
    db_keys = {row[0] for row in connection.execute("SELECT paper_id FROM papers")}
    assert len(nested["papers"]) == len(db_keys) == 66
    assert {p["paper_id"] for p in nested["papers"]} == db_keys
    question_count = option_count = 0
    for paper in nested["papers"]:
        for question in paper["questions"]:
            db = dict(
                connection.execute(
                    "SELECT * FROM questions WHERE question_id=?",
                    (question["question_id"],),
                ).fetchone()
            )
            assert db["text_transcribed"] == question["text_transcribed"]
            assert db["evidence_id"] == question["evidence_id"]
            assert db["paper_id"] == paper["paper_id"]
            question_count += 1
            alternatives = connection.execute(
                "SELECT * FROM response_options WHERE question_id=? ORDER BY option_order",
                (question["question_id"],),
            ).fetchall()
            assert len(alternatives) == len(question["options"])
            for sql, obj in zip(alternatives, question["options"], strict=True):
                assert sql["label_transcribed"] == obj["label"]
                assert sql["source_code"] == obj["source_code"]
                assert sql["label_origin"] == obj["label_origin"]
                option_count += 1
    manifest = {
        p["paper_id"]: p
        for p in json.loads((OUT / "sources/manifest.json").read_text())
    }
    for paper in nested["papers"]:
        s = paper["study"]
        source = next(
            row
            for row in manifest[paper["paper_id"]]["sources"]
            if row["attachmentKey"] == s["source_attachment_key"]
        )
        assert all(1 <= n <= source["page_count"] for n in s["evidence_pages"]), paper[
            "paper_id"
        ]
    links_checked = 0
    for path in list((OUT / "reports").glob("*.md")) + [OUT / "README.md"]:
        for link in re.findall(r"\]\(([^)]+)\)", path.read_text()):
            if link.startswith(("http://", "https://", "#")):
                continue
            target = (path.parent / link.split("#")[0]).resolve()
            assert target.is_file(), (str(path), link)
            links_checked += 1
    membership = json.loads((OUT / "logs/collection-verification.json").read_text())
    assert membership["exact_membership_match"]
    build = json.loads((OUT / "logs/build-validation.json").read_text())
    assert build["counts"]["questions"] == question_count
    assert build["counts"]["response_options"] == option_count
    connection.close()
    archive = OUT / "logs/script-archive/final"
    archive.mkdir(parents=True, exist_ok=True)
    archived = []
    for script in sorted((OUT / "scripts").glob("*.py")) + [OUT / "data/schema.sql"]:
        checksum = digest(script)
        target = archive / f"{script.stem}-{checksum[:12]}{script.suffix}"
        if not target.exists():
            shutil.copyfile(script, target)
        assert digest(target) == checksum
        archived.append(
            {
                "source": str(script.relative_to(OUT)),
                "archive": str(target.relative_to(OUT)),
                "sha256": checksum,
            }
        )
    (OUT / "logs/script-archive/index.json").write_text(
        json.dumps(archived, indent=2) + "\n"
    )
    report = {
        "checked_at": datetime.now(UTC).isoformat(),
        "papers": 66,
        "question_fields": question_count,
        "response_options": option_count,
        "csv_all_values_match": True,
        "excel_all_values_match": True,
        "excel_source_strings_preserved": True,
        "nested_json_fields_options_match": True,
        "study_evidence_pages_in_range": True,
        "report_local_links_checked": links_checked,
        "collection_membership_match": True,
        "execution_files_archived": len(archived),
        "independent_source_accuracy": "unmeasured",
    }
    (OUT / "logs/final-verification.json").write_text(
        json.dumps(report, indent=2) + "\n"
    )
    inventory = []
    for path in sorted(OUT.rglob("*")):
        if (
            not path.is_file()
            or "__pycache__" in path.parts
            or path.name == "artifact-inventory.json"
        ):
            continue
        inventory.append(
            {
                "path": str(path.relative_to(OUT)),
                "bytes": path.stat().st_size,
                "sha256": digest(path),
            }
        )
    (OUT / "logs/artifact-inventory.json").write_text(
        json.dumps(
            {
                "files": inventory,
                "file_count": len(inventory),
                "total_bytes": sum(p["bytes"] for p in inventory),
                "excluded": ["artifact-inventory.json", "__pycache__"],
            },
            indent=2,
        )
        + "\n"
    )
    print(json.dumps({**report, "inventory_files": len(inventory)}))


if __name__ == "__main__":
    main()
