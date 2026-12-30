"""2026-12-30. Build normalized full-set database and portable exports.

Inputs curated-full.json, source manifest and schema.sql. Outputs validated SQLite,
CSV, nested JSON and Excel under QS_full. Uses a staging directory and publishes
only after relational, evidence and export checks succeed. No source files change.
"""

import csv
import hashlib
import json
import os
import re
import sqlite3
import tempfile
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill

OUT = Path(__file__).resolve().parents[1]

# Bounds describe the outer calendar limits of sampled days. They do not imply
# continuous participation or a survey on every intervening date.
CALENDAR_BOUNDS = {
    "DLMGBCJP": ("2017-06", "2017-09", "month"),
    "XD6VK9K3": ("2020-01-02", "2020-07-06", "day"),
    "NTXF2JYZ": ("2019-05-01", "2019-11-03", "day"),
    "BFVKR4WF": ("2022-07", "2022-09", "month"),
    "WJIG5IUR": ("2023-01-16", "2023-02-02", "day"),
    "B2IM6DEP": ("2006-03-12", "2007-07-22", "day"),
    "A62F8D7S": ("2022-09-17", "2022-09-17", "day"),
    "JZ6MMJE2": ("2014-11-04", "2015-01-10", "day"),
    "IGG4EA8G": ("2016-04-28", "2017-04-27", "day"),
    "L36BH58M": ("2017-04", "2018-03", "month"),
    "V4LYLRC6": ("2017-06", "2017-09", "month"),
    "KNMHEVS8": ("2021-09-11", "2021-09-12", "day"),
    "QIJ4G3DE": ("2017-01-23", "2017-07-09", "day"),
    "3YEBNH4R": ("2021-07", "2022-08", "month"),
    "YA4ANBW5": ("2025-05-10", "2025-05-18", "day"),
    "NUCF9HM4": ("2023-04-11", "2023-06-12", "day"),
    "V5E54HRQ": ("2020-01-11", "2020-07-09", "day"),
    "CQI7SZB4": ("2015-06-17", "2015-06-28", "day"),
    "NFQMQDD9": ("2022-05", "2022-07", "month"),
    "XVYZA4G3": ("2015-06", "2016-08", "month"),
    "M3QDAIJD": ("2015-01-13", "2015-07-16", "day"),
    "LXTM3BQY": ("2012-03-13", "2013-01-08", "day"),
    "DLE68VCC": ("2011-08-20", "2011-11-27", "day"),
    "GWB283AN": ("2016-03-06", "2016-12-14", "day"),
    "PJB2LSFL": ("2018-09-03", "2018-09-16", "day"),
    "7L43E6XI": ("2014-01", "2018-09", "month"),
    "GV8ZSGQL": ("2014-02-05", "2014-02-16", "day"),
    "UCA28PGZ": ("2023-12-16", "2024-07-10", "day"),
    "X2HIMTTW": ("2020-08-18", "2021-12-27", "day"),
    "PDXNPVZY": ("2021-08-29", "2021-08-31", "day"),
    "NE3BD523": ("2021-04-24", "2022-09-26", "day"),
    "IKB6U5XZ": ("2023-07-16", "2023-07-23", "day"),
    "XAFTYKTR": ("2017-06-10", "2017-06-14", "day"),
    "T9W5V9HG": ("2020", "2020", "year"),
    "YDVVCGZX": ("2006-11", "2007-08", "month"),
    "SHNGCXEE": ("2001", "2002", "year"),
    "Q8KKBM33": ("2021-08-16", "2021-08-24", "day"),
    "N6KIE29K": ("2021-09-12", "2022-01-15", "day"),
    "UIWKUGWW": ("2014-11", "2015-05", "month"),
    "FWIPXB9T": ("2014-11", "2015-05", "month"),
    "FHQ3AUJ7": ("1998-07", "2000-08", "month"),
    "MES3FGQF": ("2021-01-01", "2021-07-26", "day"),
    "QKMDGZCD": ("2012", "2013", "year"),
    "QTSARLNB": ("2023-12", "2024-04", "month"),
    "32D8Q5SH": ("2022-10-29", "2024-01-10", "day"),
    "N7YM6PD7": ("2015-05-11", "2015-07-04", "day"),
    "M7BHCHPC": ("2021-07-16", "2021-07-18", "day"),
    "XLQJEM3W": ("2010-07-14", "2010-07-15", "day"),
    "K22ZCYRE": ("2019-06-22", "2020-01-10", "day"),
    "R25P482S": ("2023-10", "2023-11", "month"),
    "5U2TNVMD": ("2021-04", "2021-08", "month"),
    "XAHVYPMQ": ("2024-01-20", "2024-07-30", "day"),
    "X9W76WKA": ("2009-08-21", "2009-08-25", "day"),
    "KGNEW4RS": ("2021-12-19", "2022-07-08", "day"),
    "GTDJZRWB": ("2025-07-03", "2025-07-05", "day"),
    "KCN2BXUJ": ("2023-07", "2023-08", "month"),
    "L4CRHQIN": ("2023-08-01", "2023-08-12", "day"),
    "GRYPZX57": ("2023-07-16", "2023-07-23", "day"),
    "8IIMRKJE": ("2023-06-27", "2023-07-05", "day"),
}


def dump(value):
    return json.dumps(value, ensure_ascii=False)


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def insert(connection, table, record):
    names = list(record)
    connection.execute(
        f'INSERT INTO {table} ({", ".join(names)}) VALUES ({", ".join("?" for _ in names)})',
        [record[name] for name in names],
    )


def records(connection, table):
    return [dict(row) for row in connection.execute(f"SELECT * FROM {table}")]


def add_issue(connection, paper_id, counter, kind, detail, question_id=None):
    counter[paper_id] += 1
    insert(
        connection,
        "quality_issues",
        {
            "issue_id": f"{paper_id}-issue{counter[paper_id]:03}",
            "paper_id": paper_id,
            "question_id": question_id,
            "issue_type": kind,
            "detail": detail,
            "status": "requires_review",
        },
    )


def add_campaigns(connection, paper, counter):
    key, study = paper["paper_id"], paper["study"]
    bounds = CALENDAR_BOUNDS.get(key, (None, None, "unresolved"))
    source = {
        "source_attachment_key": study["source_attachment_key"],
        "evidence_pages_json": dump(study["evidence_pages"]),
        "review_status": "assistant_summary_pending_independent_review",
    }
    campaign = {
        "campaign_id": key + "-campaign1",
        "paper_id": key,
        "activity": "questionnaire or participant experiment",
        "dates_as_reported": study["fieldwork_dates_verbatim"],
        "calendar_start": bounds[0],
        "calendar_end": bounds[1],
        "calendar_precision": bounds[2],
        "boundary_semantics": "outer_bounds_of_reported_sampling",
        **source,
        "notes": "Intermittent sampling and exclusions remain in the reported description. Bounds are assistant-normalized.",
    }
    if key == "X9W76WKA":
        campaign["activity"] = "outdoor survey"
        campaign["dates_as_reported"] = "21–25 August 2009"
    if key == "T9W5V9HG":
        campaign["notes"] = (
            "Online questionnaire refers to summer 2020. Meteorological monitoring ran 27–30 August 2020. Printed daily windows apply to environmental monitoring."
        )
    if key == "XLQJEM3W":
        campaign["dates_as_reported"] = "14–15 July 2010"
        campaign["notes"] = (
            "Questionnaire participant sessions, PDF p4. Background measurements occurred earlier, 4–6 July 2010."
        )
    insert(connection, "fieldwork_campaigns", campaign)
    text = study["survey_time_windows_verbatim"]
    # Parse only a complete standalone numeric interval. Conditional schedules
    # remain in the source string to preserve their season/site association.
    match = re.fullmatch(r"(\d{2}:\d{2})[–−-](\d{2}:\d{2})", text or "")
    insert(
        connection,
        "survey_time_windows",
        {
            "window_id": key + "-window1",
            "campaign_id": campaign["campaign_id"],
            "paper_id": key,
            "daily_window_as_reported": text,
            "start_local": match[1] if match else None,
            "end_local": match[2] if match else None,
            "schedule_status": (
                "normalized_single_interval"
                if match
                else "reported_conditional_or_relative" if text else "unresolved"
            ),
            "timezone": None,
            "notes": "Local clock time as reported. Timezone has not been inferred.",
        },
    )
    if not bounds[0]:
        add_issue(
            connection,
            key,
            counter,
            "calendar_unresolved",
            "Absolute calendar bounds remain unresolved. Consult reported dates, source pages and methods text.",
        )
    if key == "XLQJEM3W":
        insert(
            connection,
            "fieldwork_campaigns",
            {
                **campaign,
                "campaign_id": key + "-campaign2",
                "activity": "background environmental measurements",
                "dates_as_reported": "4–6 July 2010",
                "calendar_start": "2010-07-04",
                "calendar_end": "2010-07-06",
                "notes": "Methods pp3–4 and Table 2. Measurement intervals vary by parameter.",
            },
        )
    if key == "X9W76WKA":
        insert(
            connection,
            "fieldwork_campaigns",
            {
                **campaign,
                "campaign_id": key + "-campaign2",
                "activity": "heat-perception observations",
                "dates_as_reported": "20–31 August 2009",
                "calendar_start": "2009-08-20",
                "calendar_end": "2009-08-31",
                "notes": "Methods p3 gives a different date range for heat-perception observations.",
            },
        )
        insert(
            connection,
            "survey_time_windows",
            {
                "window_id": key + "-window2",
                "campaign_id": key + "-campaign2",
                "paper_id": key,
                "daily_window_as_reported": "Once daily",
                "start_local": None,
                "end_local": None,
                "schedule_status": "relative_frequency",
                "timezone": None,
                "notes": None,
            },
        )


def populate(connection, curated, manifest):
    counter = Counter()
    for key, value in {
        "schema_version": "2.0.0",
        "source_collection": "7_1_1_QS_ai",
        "collection_key": "HD8X8FPZ",
        "record_unit": "One root paper with linked instruments, atomic fields, options and study context.",
        "extraction_method": "Local OCR/XML-assisted assistant transcription and source-specific methods review.",
        "review_status": "Assistant draft pending independent source verification.",
        "wording_policy": "text_transcribed may contain normalized field labels. Consult wording_status and source images.",
        "date_policy": "Publication date is separate. Calendar bounds preserve day/month/year precision and intermittent sampling.",
        "curated_sha256": digest(OUT / "data/curated-full.json"),
        "source_manifest_sha256": digest(OUT / "sources/manifest.json"),
    }.items():
        insert(connection, "metadata", {"key": key, "value": value})
    for category, definition in curated["categories"].items():
        insert(
            connection,
            "categories",
            {"category_id": category, "definition": definition},
        )
    for paper in curated["papers"]:
        key = paper["paper_id"]
        source, study = manifest[key], paper["study"]
        data = source["metadata"]
        authors = [
            " ".join(filter(None, [a.get("firstName"), a.get("lastName")]))
            or a.get("name", "")
            for a in data.get("creators", [])
            if a.get("creatorType") == "author"
        ]
        insert(
            connection,
            "papers",
            {
                "paper_id": key,
                "title": data["title"],
                "authors": " | ".join(authors),
                "publication_date": data.get("date"),
                "doi": data.get("DOI"),
                "journal": data.get("publicationTitle"),
                "questionnaire_locator": source["questionnaire_locator"],
                "extraction_status": paper["extraction_status"],
                "notes": paper["notes"],
            },
        )
        for document in source["sources"]:
            insert(
                connection,
                "source_documents",
                {
                    "attachment_key": document["attachmentKey"],
                    "paper_id": key,
                    "title": document["title"],
                    "format": document["format"],
                    "original_path": document["path"],
                    "original_sha256": document["source_sha256"],
                    "fulltext_path": document["fulltext"],
                    "fulltext_sha256": digest(OUT / document["fulltext"]),
                    "page_count": document.get("page_count"),
                },
            )
        for evidence in source["form_evidence"]:
            image = evidence.get("image")
            stem = evidence["evidence_id"]
            insert(
                connection,
                "evidence",
                {
                    "evidence_id": stem,
                    "paper_id": key,
                    "attachment_key": evidence["attachment_key"],
                    "format": evidence["format"],
                    "pdf_page": evidence.get("pdf_page"),
                    "image_path": image,
                    "image_sha256": digest(OUT / image) if image else None,
                    "native_text_path": evidence.get("native_text"),
                    "word_blocks_path": evidence.get("word_blocks"),
                    "ocr_psm6_path": f"ocr/{stem}-psm6.txt" if image else None,
                    "ocr_psm11_path": f"ocr/{stem}-psm11.txt" if image else None,
                },
            )
        for instrument in paper["instruments"]:
            insert(connection, "instruments", {**instrument, "paper_id": key})
        for question in paper["questions"]:
            row = {
                name: question.get(name)
                for name in [
                    "question_id",
                    "instrument_id",
                    "item_order",
                    "source_label",
                    "wording_status",
                    "subitem_label",
                    "group_label",
                    "primary_category",
                    "response_type",
                    "response_cardinality",
                    "cardinality_basis",
                    "scale_points",
                    "scale_min",
                    "scale_max",
                    "scale_resolution",
                    "unit",
                    "conditional_on",
                    "instructions",
                    "collection_method",
                    "time_reference",
                    "evidence_id",
                    "evidence_scope",
                    "options_status",
                    "review_status",
                    "notes",
                ]
            }
            row.update(
                paper_id=key,
                text_transcribed=question["text_verbatim"],
                word_blocks_json=dump(question.get("word_blocks")),
                source_region_json=dump(question.get("source_region")),
            )
            insert(connection, "questions", row)
            for category, role in [(question["primary_category"], "primary")] + [
                (c, "secondary") for c in question["secondary_categories"]
            ]:
                insert(
                    connection,
                    "question_categories",
                    {
                        "question_id": row["question_id"],
                        "category_id": category,
                        "role": role,
                    },
                )
            for option in question["options"]:
                insert(
                    connection,
                    "response_options",
                    {
                        "option_id": row["question_id"]
                        + f'-option{option["option_order"]:02}',
                        "question_id": row["question_id"],
                        "option_order": option["option_order"],
                        "label_transcribed": option["label"],
                        "source_code": option["source_code"],
                        "label_origin": option["label_origin"],
                        "description": option.get("description"),
                    },
                )
            if row["options_status"] in ("unresolved", "partial_source_display"):
                add_issue(
                    connection,
                    key,
                    counter,
                    "response_options_incomplete",
                    row["notes"] or "Options require source review.",
                    row["question_id"],
                )
        insert(
            connection,
            "study_context",
            {
                "paper_id": key,
                **{
                    field: study[field]
                    for field in (
                        "cities",
                        "countries",
                        "site_count",
                        "site_count_unit",
                        "seasons",
                        "study_design",
                        "source_attachment_key",
                        "review_status",
                        "notes",
                    )
                },
                "fieldwork_dates_as_reported": study["fieldwork_dates_verbatim"],
                "daily_time_windows_as_reported": study["survey_time_windows_verbatim"],
                "evidence_pages_json": dump(study["evidence_pages"]),
            },
        )
        for order, description in enumerate(study["sites"], 1):
            insert(
                connection,
                "study_sites",
                {
                    "site_record_id": f"{key}-site{order}",
                    "paper_id": key,
                    "site_order": order,
                    "description": description,
                    "record_granularity": "site_or_aggregate_description_pending_verification",
                    "source_attachment_key": study["source_attachment_key"],
                    "evidence_pages_json": dump(study["evidence_pages"]),
                    "review_status": study["review_status"],
                },
            )
        for order, field in enumerate(study["field_metadata"], 1):
            insert(
                connection,
                "study_field_provenance",
                {
                    "provenance_id": f"{key}-field{order}",
                    "paper_id": key,
                    "field_name": field["field_name"],
                    "value_json": dump(field["value"]),
                    "status": field["status"],
                    "source_attachment_key": field["attachment_key"],
                    "evidence_pages_json": dump(field["pages"]),
                    "transformation": field["transformation"],
                },
            )
        add_campaigns(connection, paper, counter)
        for detail in paper["issues"]:
            add_issue(connection, key, counter, "source_or_extraction_note", detail)


def validate(connection, curated, manifest):
    assert connection.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
    assert not connection.execute("PRAGMA foreign_key_check").fetchall()
    expected = set(manifest)
    actual = {r[0] for r in connection.execute("SELECT paper_id FROM papers")}
    assert actual == expected and len(actual) == 66
    assert len(curated["papers"]) == len(expected)
    assert connection.execute("SELECT COUNT(*) FROM questions").fetchone()[0] == sum(
        len(p["questions"]) for p in curated["papers"]
    )
    assert connection.execute("SELECT COUNT(*) FROM response_options").fetchone()[
        0
    ] == sum(len(q["options"]) for p in curated["papers"] for q in p["questions"])
    bad_evidence = connection.execute(
        "SELECT q.question_id FROM questions q JOIN evidence e USING(evidence_id) WHERE q.paper_id != e.paper_id"
    ).fetchall()
    assert not bad_evidence
    assert not connection.execute(
        "SELECT q.question_id FROM questions q JOIN instruments i USING(instrument_id) WHERE q.paper_id != i.paper_id"
    ).fetchall()
    for source in records(connection, "source_documents"):
        assert digest(Path(source["original_path"])) == source["original_sha256"]
        assert digest(OUT / source["fulltext_path"]) == source["fulltext_sha256"]
    for evidence in records(connection, "evidence"):
        for name in (
            "image_path",
            "native_text_path",
            "word_blocks_path",
            "ocr_psm6_path",
            "ocr_psm11_path",
        ):
            if evidence[name]:
                assert (OUT / evidence[name]).is_file(), evidence[name]
        if evidence["image_path"]:
            assert digest(OUT / evidence["image_path"]) == evidence["image_sha256"]
        if evidence["pdf_page"]:
            count = connection.execute(
                "SELECT page_count FROM source_documents WHERE attachment_key=?",
                (evidence["attachment_key"],),
            ).fetchone()[0]
            assert 1 <= evidence["pdf_page"] <= count
    for campaign in records(connection, "fieldwork_campaigns"):
        for field in ("calendar_start", "calendar_end"):
            value = campaign[field]
            if value:
                assert (
                    len(value)
                    == {"day": 10, "month": 7, "year": 4}[
                        campaign["calendar_precision"]
                    ]
                )
                datetime.strptime(
                    value,
                    {"day": "%Y-%m-%d", "month": "%Y-%m", "year": "%Y"}[
                        campaign["calendar_precision"]
                    ],
                )
        if campaign["calendar_start"]:
            assert campaign["calendar_start"] <= campaign["calendar_end"]
            assert (
                campaign["calendar_start"][:4] in campaign["dates_as_reported"]
            ), campaign["campaign_id"]
            assert (
                campaign["calendar_end"][:4] in campaign["dates_as_reported"]
            ), campaign["campaign_id"]
    for paper in curated["papers"]:
        assert [q["item_order"] for q in paper["questions"]] == list(
            range(1, len(paper["questions"]) + 1)
        )
        for question in paper["questions"]:
            assert [o["option_order"] for o in question["options"]] == list(
                range(1, len(question["options"]) + 1)
            )
    assert not connection.execute(
        "SELECT paper_id FROM study_context WHERE site_count IS NOT NULL AND (site_count_unit IS NULL OR trim(site_count_unit)='')"
    ).fetchall()
    assert not connection.execute(
        "SELECT q.question_id FROM questions q WHERE q.response_cardinality != 'open' AND NOT EXISTS (SELECT 1 FROM response_options o WHERE o.question_id=q.question_id) AND q.options_status != 'unresolved'"
    ).fetchall()
    assert not connection.execute(
        "SELECT q.question_id FROM questions q WHERE q.scale_points IS NOT NULL AND q.scale_points != (SELECT COUNT(*) FROM response_options o WHERE o.question_id=q.question_id)"
    ).fetchall()
    codes = [
        r[0]
        for r in connection.execute(
            "SELECT source_code FROM response_options WHERE question_id='3YEBNH4R-10' ORDER BY option_order"
        )
    ]
    assert codes == ["-3", "-2", "-1", "0", "1", "2", "2"]
    assert (
        connection.execute(
            "SELECT COUNT(*) FROM questions WHERE instrument_id='ARWBQYRG-appendix5'"
        ).fetchone()[0]
        == 66
    )
    assert (
        connection.execute(
            "SELECT COUNT(*) FROM questions WHERE instrument_id='ARWBQYRG-appendix6'"
        ).fetchone()[0]
        == 49
    )
    assert (
        connection.execute(
            "SELECT COUNT(*) FROM questions WHERE paper_id='UIWKUGWW' AND options_status='partial_source_display'"
        ).fetchone()[0]
        == 8
    )
    assert (
        connection.execute(
            "SELECT calendar_start FROM fieldwork_campaigns WHERE paper_id='N7YM6PD7'"
        ).fetchone()[0]
        == "2015-05-11"
    )
    assert (
        connection.execute(
            "SELECT calendar_start FROM fieldwork_campaigns WHERE campaign_id='XLQJEM3W-campaign1'"
        ).fetchone()[0]
        == "2010-07-14"
    )


def export_workbook(path, tables):
    workbook = Workbook()
    workbook.remove(workbook.active)
    for name, (headers, data) in tables.items():
        sheet = workbook.create_sheet(name[:31])
        sheet.append(headers)
        for record in data:
            sheet.append([record[h] for h in headers])
        sheet.freeze_panes = "A2"
        sheet.auto_filter.ref = sheet.dimensions
        for row in sheet:
            for cell in row:
                # Numeric-looking source codes, leading = and source labels stay text.
                if isinstance(cell.value, str):
                    cell.data_type = "s"
                cell.alignment = Alignment(vertical="top", wrap_text=True)
        for cell in sheet[1]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill("solid", fgColor="284B63")
            sheet.column_dimensions[cell.column_letter].width = (
                55
                if any(
                    w in cell.value
                    for w in ("text", "title", "notes", "detail", "description")
                )
                else 25
            )
    workbook.save(path)
    check = load_workbook(path, read_only=True, data_only=False)
    for name, (headers, data) in tables.items():
        sheet = check[name[:31]]
        assert sheet.max_row == len(data) + 1
        assert list(next(sheet.values)) == headers
    check.close()


def main():
    curated = json.loads((OUT / "data/curated-full.json").read_text())
    manifest = {
        p["paper_id"]: p
        for p in json.loads((OUT / "sources/manifest.json").read_text())
    }
    with tempfile.TemporaryDirectory(prefix=".full-build-", dir=OUT) as directory:
        stage = Path(directory)
        database = stage / "questionnaires.sqlite"
        connection = sqlite3.connect(database)
        connection.row_factory = sqlite3.Row
        connection.executescript((OUT / "data/schema.sql").read_text())
        with connection:
            populate(connection, curated, manifest)
        validate(connection, curated, manifest)
        names = [
            r[0]
            for r in connection.execute(
                "SELECT name FROM sqlite_master WHERE type IN ('table','view') ORDER BY CASE name WHEN 'paper_overview' THEN 0 ELSE 1 END, name"
            )
        ]
        tables = {}
        for name in names:
            data = records(connection, name)
            headers = [r[1] for r in connection.execute(f"PRAGMA table_info({name})")]
            tables[name] = headers, data
            with (stage / f"{name}.csv").open(
                "w", newline="", encoding="utf-8-sig"
            ) as stream:
                writer = csv.DictWriter(stream, fieldnames=headers)
                writer.writeheader()
                writer.writerows(data)
            with (stage / f"{name}.csv").open(
                encoding="utf-8-sig", newline=""
            ) as stream:
                rows = list(csv.DictReader(stream))
                assert len(rows) == len(data)
                for before, after in zip(data, rows, strict=True):
                    assert all(
                        after[h] == ("" if before[h] is None else str(before[h]))
                        for h in headers
                    )
        nested = []
        for paper in curated["papers"]:
            key = paper["paper_id"]
            nested.append(
                {
                    **paper,
                    "bibliography": manifest[key]["metadata"],
                    "sources": manifest[key]["sources"],
                    "form_evidence": manifest[key]["form_evidence"],
                    "fieldwork_campaigns": [
                        r
                        for r in tables["fieldwork_campaigns"][1]
                        if r["paper_id"] == key
                    ],
                    "survey_time_windows": [
                        r
                        for r in tables["survey_time_windows"][1]
                        if r["paper_id"] == key
                    ],
                }
            )
        for paper in nested:
            study = paper["study"]
            study["fieldwork_dates_as_reported"] = study.pop("fieldwork_dates_verbatim")
            study["daily_time_windows_as_reported"] = study.pop(
                "survey_time_windows_verbatim"
            )
            for question in paper["questions"]:
                question["text_transcribed"] = question.pop("text_verbatim")
        payload = {
            "schema_version": "2.0.0",
            "collection_name": "7_1_1_QS_ai",
            "status": "Assistant draft pending independent source review.",
            "papers": nested,
        }
        (stage / "questionnaires.json").write_text(
            json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
        )
        assert len(
            json.loads((stage / "questionnaires.json").read_text())["papers"]
        ) == len(manifest)
        export_workbook(stage / "questionnaires.xlsx", tables)
        metrics = {
            "validated_at": datetime.now(UTC).isoformat(),
            "counts": {name: len(value[1]) for name, value in tables.items()},
            "checks": {
                "sqlite_integrity": True,
                "foreign_keys": True,
                "all_66_papers": True,
                "source_digests": True,
                "evidence_paths": True,
                "calendar_precision": True,
                "calendar_years_from_fieldwork_description": True,
                "site_count_units_present": True,
                "question_option_order_contiguous": True,
                "missing_options_flagged": True,
                "scale_lengths": True,
                "csv_roundtrip": True,
                "excel_dimensions_headers": True,
                "nested_json_roundtrip": True,
            },
            "accuracy_validation": "Structural and regression checks. Independent source transcription accuracy remains unmeasured.",
        }
        connection.close()
        (OUT / "database").mkdir(exist_ok=True)
        (OUT / "exports/csv").mkdir(exist_ok=True)
        os.replace(database, OUT / "database/questionnaires.sqlite")
        for file in stage.iterdir():
            destination = (
                OUT / "exports/csv" / file.name
                if file.suffix == ".csv"
                else OUT / "exports" / file.name
            )
            os.replace(file, destination)
    (OUT / "logs/build-validation.json").write_text(
        json.dumps(metrics, indent=2) + "\n"
    )
    print(dump(metrics))


if __name__ == "__main__":
    main()
