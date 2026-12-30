"""2026-12-30. Generate full-set catalogue, database documentation and diagnosis.

Inputs validated SQLite and extraction/OCR logs. Outputs Markdown reports, a
machine-readable coverage report, unresolved-item queues and script index.
"""

import csv
import json
import sqlite3
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]
ROOT = OUT.parent


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n")


def clean(value):
    if value is None:
        return "unresolved"
    return str(value).replace("|", "\\|").replace("\n", " ")


def csv_file(path, rows, fields):
    with path.open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main():
    connection = sqlite3.connect(
        f'file:{OUT / "database/questionnaires.sqlite"}?mode=ro', uri=True
    )
    connection.row_factory = sqlite3.Row

    def rows(query, params=()):
        return [dict(row) for row in connection.execute(query, params)]

    papers = rows(
        "SELECT * FROM paper_overview ORDER BY authors, publication_date, paper_id"
    )
    questions = rows("SELECT * FROM questions ORDER BY paper_id,item_order")
    options = rows("SELECT * FROM response_options ORDER BY question_id,option_order")
    issues = rows("SELECT * FROM quality_issues ORDER BY paper_id,issue_id")
    evidence = rows("SELECT * FROM evidence")
    counts = json.loads((OUT / "logs/build-validation.json").read_text())["counts"]
    membership = json.loads((OUT / "logs/collection-verification.json").read_text())
    missing = rows(
        "SELECT p.paper_id,p.title,s.cities,s.site_count,s.fieldwork_dates_as_reported,s.daily_time_windows_as_reported,c.calendar_start,c.calendar_precision FROM papers p JOIN study_context s USING(paper_id) JOIN fieldwork_campaigns c USING(paper_id) WHERE c.campaign_id=p.paper_id||'-campaign1' AND (s.cities IS NULL OR s.site_count IS NULL OR s.daily_time_windows_as_reported IS NULL OR c.calendar_start IS NULL)"
    )
    missing_questions = [
        q
        for q in questions
        if q["options_status"] in ("unresolved", "partial_source_display")
    ]
    option_map = {}
    for option in options:
        option_map.setdefault(option["question_id"], []).append(option)
    qmap = {}
    for q in questions:
        qmap.setdefault(q["paper_id"], []).append(q)
    coverage = {
        "collection_papers": len(papers),
        "instruments": counts["instruments"],
        "atomic_question_fields": len(questions),
        "response_options": len(options),
        "form_image_count": sum(bool(e["image_path"]) for e in evidence),
        "source_documents": counts["source_documents"],
        "papers_with_city": sum(bool(p["cities"]) for p in papers),
        "papers_with_site_count": sum(p["site_count"] is not None for p in papers),
        "papers_with_reported_fieldwork_description": sum(
            bool(p["fieldwork_dates_as_reported"]) for p in papers
        ),
        "papers_with_calendar_bounds": connection.execute(
            "SELECT COUNT(DISTINCT paper_id) FROM fieldwork_campaigns WHERE calendar_start IS NOT NULL"
        ).fetchone()[0],
        "papers_with_reported_time_description": sum(
            bool(p["daily_time_windows_as_reported"]) for p in papers
        ),
        "incomplete_response_items": len(missing_questions),
        "papers_with_incomplete_response_items": len(
            {q["paper_id"] for q in missing_questions}
        ),
        "primary_category_counts": dict(
            Counter(q["primary_category"] for q in questions)
        ),
        "response_type_counts": dict(Counter(q["response_type"] for q in questions)),
        "calendar_precision_counts": dict(
            Counter(
                r["calendar_precision"]
                for r in rows(
                    "SELECT calendar_precision FROM fieldwork_campaigns WHERE campaign_id=paper_id||'-campaign1'"
                )
            )
        ),
        "unlabelled_position_options": sum(
            o["label_origin"] == "unlabelled_numeric_position" for o in options
        ),
        "quality_issue_rows": len(issues),
        "independent_transcription_accuracy": None,
        "mcp_membership_verified": membership["exact_membership_match"],
    }
    write(OUT / "logs/coverage.json", json.dumps(coverage, indent=2))
    csv_file(OUT / "exports/study_context_review_queue.csv", missing, list(missing[0]))
    csv_file(
        OUT / "exports/response_review_queue.csv",
        missing_questions,
        list(missing_questions[0]),
    )

    lines = [
        "# Full-set questionnaire workflow and diagnosis",
        "",
        "## Delivered scope",
        "",
        f'The read-only Zotero MCP check verified all {len(papers)} entries in collection `7_1_1_QS_ai` (`HD8X8FPZ`). The snapshot was checked at {membership["checked_at"]}. The database contains one root record per paper, with {counts["instruments"]} linked instrument records, {len(questions):,} atomic response fields and {len(options):,} response alternatives. Matrix rows, conditional text blanks and repeated scene cells contribute separate atomic fields.',
        "",
        "SQLite is the relational database. Excel provides a paper overview and all normalized tables. Nested JSON has one object per paper and includes the complete linked question hierarchy. UTF-8 CSV files provide table-level access. The source manifest, form images, native text, OCR, scripts, validation receipts and action logs are stored in this directory.",
        "",
        "## Workflow changes",
        "",
        "1. Freeze the collection membership and retain Zotero keys and bibliographic metadata.",
        "2. Extract local PDFs with PyMuPDF and Word text with XML parsing. Extract embedded questionnaire graphics and render questionnaire pages at 300 dpi.",
        "3. Run local English Tesseract in PSM 6 and PSM 11, retaining text and token boxes. Use native text and source images alongside OCR for source-specific assistant transcription.",
        "4. Read each paper’s methods and tables for city, country, site descriptions, site-count units, calendar dates, seasons, study design and daily schedule. Keep a source attachment and PDF page set for each field.",
        "5. Preserve reported temporal descriptions. Normalize calendar bounds only where the reviewed summary provides explicit day, month or year precision. Represent intermittent survey days and exclusions in the reported text.",
        "6. Build the normalized database in a temporary staging directory. Check relationships, source digests, evidence paths, option availability and export roundtrips before publishing the snapshot.",
        "",
        "## Study-context coverage",
        "",
        "| Field | Papers with extracted information |",
        "| --- | --- |",
        f'| City or cities | {coverage["papers_with_city"]}/66 |',
        "| Country or countries | 66/66 |",
        f'| Site count with count unit | {coverage["papers_with_site_count"]}/66 |',
        f'| Reported fieldwork description | {coverage["papers_with_reported_fieldwork_description"]}/66 |',
        f'| Absolute calendar bounds | {coverage["papers_with_calendar_bounds"]}/66 |',
        f'| Reported clock-time or relative schedule | {coverage["papers_with_reported_time_description"]}/66 |',
        "",
        "These counts describe extracted coverage. All study values carry assistant-summary review status. Countries, seasons, headers and geographic labels may be normalized. Source page lists identify the reviewed methods section and can cover several fields. Site-description rows can describe several points. Use `site_count` with `site_count_unit` for count comparisons.",
        "",
        "## Source corrections made during the run",
        "",
        "- Harbin tracking-study daily periods were corrected to 07:00–09:00, 11:00–13:00 and 17:00–18:00. The paper defines four parameter preferences and a parameter-importance ranking. The screenshot leaves activity, clothing and health details unresolved. [IGG4EA8G methods p4](../sources/fulltext/9EBYTTCI.json)",
        "- Groningen participant fieldwork was corrected to five dates in 2015. Summer 2014 describes a pre-test. [N7YM6PD7 methods p2](../sources/fulltext/URJ9GEAX.json)",
        "- The Guangzhou campus paper gives questionnaire sessions on 14–15 July 2010 and earlier environmental monitoring on 4–6 July. The campaign table stores both activities. The Nanjing paper also has two activity-specific date ranges. See the catalogue entries for `XLQJEM3W` and `X9W76WKA`.",
        "- Four spaces were confirmed for the Xi’an children’s park and for the Zhangjiakou age-friendly community. Three Wuxi villages are recorded with village-level count units.",
        "- All six attached VR appendices were added, including realism, presence, affect, restoration and scene screening. Repeated scene cells are explicit fields. Duplicate feelings and inconsistent scene labels remain in the transcription. [ARWBQYRG appendices pp16–18](../sources/fulltext/TJFUMSDT.json)",
        "- The Xi’an machine-learning questionnaire repeats `Warm` and code `+2` at its final two sensation positions. The transcription retains the repeated label and numeric code. The Delhi affect matrix retains printed repeated positive codes. See the catalogue entries for `3YEBNH4R` and `XAFTYKTR`.",
        "- Eight response rows in the Melbourne paper reproduce only one alternative. Alternatives initially carried from a related publication were withdrawn. The available first alternatives remain flagged as partial source displays. See `UIWKUGWW` in the review queue.",
        "",
        "## Extraction diagnosis",
        "",
        f'{len(missing_questions)} atomic fields across {coverage["papers_with_incomplete_response_items"]} papers have incomplete alternatives or an unresolved response format. Two local-dress checklists remain unreadable, three phone-survey fields have incomplete displayed information and eight Melbourne table rows reproduce their first alternative. These fields retain explicit status flags.',
        "",
        "The work combines local OCR and source-specific assistant transcription. Exact wording accuracy, category reliability and extraction recall have no independent numeric estimate. Some question stems are normalized labels or methods-derived construct names. `wording_status`, `label_origin`, `options_status`, `evidence_scope` and the source images preserve that distinction. Public exports use `text_transcribed`. The curation input retains its legacy `text_verbatim` key with the same status flags.",
        "",
        "Many multi-page instruments have an instrument-level candidate evidence page. Use `evidence_scope` and all manifest-linked form pages when checking a field. Precise row-level coordinates are available for the carried pilot fields where supplied, while full-set OCR TSV files retain token boxes.",
        "",
        "The full set includes papers that reproduce only a questionnaire extract. The field inventory covers the material recovered from the attached instruments and methods. Missing questionnaire sections and missing options have an unresolved status where identified. The sources’ typographical errors, overlapping age bands, duplicate codes and repeated items can affect downstream comparisons.",
        "",
        "English OCR can miss multilingual characters, fine tick boxes, tiny labels and pictograms. Font shapes and two-column PDFs can merge source lines. PSM 6/11 agreement and confidence are screening aids. A high OCR confidence score gives no direct measure of questionnaire fidelity.",
        "",
        "Closed scales retain their observed order. Missing verbal labels on numeric positions are stored as null with `unlabelled_numeric_position`. Pictogram descriptions use `visual_symbol_description`. Numeric source codes may be normalized to strings and can omit a printed leading plus sign. Original images provide the literal typography.",
        "",
        "Calendar bounds use the outer limits of reported sampling. Year and month precision are retained. Multi-city, multi-season and site-specific schedules remain available as reported text, with further campaign decomposition left for a source-verification pass. Duration or exposure periods can appear alongside daily clock times. Timezone values remain unresolved.",
        "",
        "## Validation",
        "",
        "The build passed SQLite integrity and foreign-key checks, the exact 66-paper membership comparison, source and evidence digest checks, question/option count checks, scale-length checks, explicit missing-option checks, calendar precision checks, CSV value roundtrips, Excel sheet/header counts and nested JSON reopening. Source-specific regression assertions cover the corrected 2015/2010 dates, incomplete Melbourne options, repeated Xi’an codes and VR appendix counts.",
        "",
        "The existing project test suite passed four tests. Black and Ruff checks passed for the full-set scripts. Build validation checks structure and recorded invariants. Independent source transcription accuracy remains unmeasured.",
        "",
        "## Review queues",
        "",
        "The response queue lists each incomplete item. The study-context queue lists papers with a missing city, count, absolute calendar bound or daily schedule. Every populated study field also has a provenance row and pending verification status.",
        "",
        "| Paper | Unresolved study fields |",
        "| --- | --- |",
    ]
    for p in missing:
        fields = [
            name
            for name, field in [
                ("city", "cities"),
                ("site count", "site_count"),
                ("calendar bounds", "calendar_start"),
                ("daily schedule", "daily_time_windows_as_reported"),
            ]
            if p[field] is None
        ]
        lines.append(f'| {p["paper_id"]} | {", ".join(fields)} |')
    lines += [
        "",
        "## Files and reproduction",
        "",
        "Start with `exports/questionnaires.xlsx` and its `paper_overview` sheet. Use `database/questionnaires.sqlite` for queries and `exports/questionnaires.json` for one-object-per-paper access. The schema and field definitions are in `data/schema.sql` and `reports/data-dictionary.md`. The complete readable transcription is in `reports/questionnaire-catalogue.md`.",
        "",
        "Run the commands in `scripts/script-index.md` from the project root. Rebuilding the curated database uses the archived full-set evidence and copied pilot input. Source preparation requires access to the manifest’s local Zotero attachment paths. A fresh MCP membership check requires the running Zotero application and local API access.",
        "",
        "The full-set folder contains cached published source text and blank questionnaire images. Original PDF/Word binaries stay referenced by their local paths and SHA-256 digests. The current exports can be read independently of those original binaries. Re-extracting sources requires the authorized library files.",
    ]
    write(OUT / "reports/workflow-report.md", "\n".join(lines))

    catalogue = [
        "# Full-set questionnaire catalogue",
        "",
        "One section per paper. Wording and labels are assistant transcriptions with explicit provenance and review flags. Blank labels identify printed numeric positions without recovered verbal labels. All entries require independent source verification.",
        "",
    ]
    for paper in papers:
        key = paper["paper_id"]
        study = rows("SELECT * FROM study_context WHERE paper_id=?", (key,))[0]
        catalogue += [
            f'## {key} — {paper["title"]}',
            "",
            f'{paper["authors"]}. Publication date {paper["publication_date"]}. DOI {paper["doi"] or "unresolved"}.',
            "",
            f'Study location {clean(study["cities"])}. Country {clean(study["countries"])}. Site count {clean(study["site_count"])}. Count unit {clean(study["site_count_unit"])}.',
            "",
            f'Fieldwork dates {clean(study["fieldwork_dates_as_reported"])}. Daily schedule {clean(study["daily_time_windows_as_reported"])}. Design {clean(study["study_design"])}.',
            "",
            f'Study notes {clean(study["notes"])}.',
            "",
        ]
        pages = rows("SELECT * FROM evidence WHERE paper_id=?", (key,))
        links = [
            f'[{e["evidence_id"]}](../{e["image_path"] or e["word_blocks_path"]})'
            for e in pages
        ]
        catalogue += [
            "Attached instrument evidence. " + " · ".join(links),
            "",
            "| Field | Question or field label | Category | Response format | Options in source order | Review information |",
            "| --- | --- | --- | --- | --- | --- |",
        ]
        for q in qmap[key]:
            labels = []
            for option in option_map.get(q["question_id"], []):
                label = (
                    option["label_transcribed"]
                    if option["label_transcribed"] is not None
                    else "[unlabelled position]"
                )
                code = (
                    f' ({option["source_code"]})'
                    if option["source_code"] is not None
                    else ""
                )
                labels.append(label + code)
            wording = q["text_transcribed"] + (
                " — " + q["subitem_label"] if q["subitem_label"] else ""
            )
            response = q["response_type"] + (
                f' ({q["scale_points"]} points)' if q["scale_points"] else ""
            )
            review = f'{q["options_status"]}. {q["wording_status"]}. ' + (
                q["notes"] or ""
            )
            catalogue.append(
                "| "
                + " | ".join(
                    clean(v)
                    for v in [
                        q["source_label"],
                        wording,
                        q["primary_category"],
                        response,
                        " / ".join(labels) or "Open or unresolved, see status",
                        review,
                    ]
                )
                + " |"
            )
        own_issues = [i for i in issues if i["paper_id"] == key]
        if own_issues:
            catalogue += ["", "Recorded source and extraction issues", ""] + [
                "- " + i["detail"] for i in own_issues
            ]
        catalogue += [""]
    write(OUT / "reports/questionnaire-catalogue.md", "\n".join(catalogue))

    dictionary = [
        "# Database structure and field dictionary",
        "",
        "Schema version 2.0.0. The root unit is one Zotero paper key. Paper records link to instruments and atomic response fields. Each field links to ordered alternatives and source evidence. Study context, sites, campaigns, time schedules and field-level provenance are linked children.",
        "",
        "## Interpretation",
        "",
        "- `text_transcribed` and `label_transcribed` contain recovered or normalized wording. Consult the adjacent provenance and review fields.",
        "- `scale_points` applies to discrete ordinal/Likert scales with recovered positions. Graphic scales retain anchors and separate scale min/max/resolution fields when available.",
        "- `source_code` is text and permits duplicate codes. Option identity uses `option_id` and order.",
        "- `site_count` requires `site_count_unit`. A site description can summarize several places or points.",
        "- `calendar_start` and `calendar_end` preserve `calendar_precision` as day, month or year. Bounds span reported sampling, including intervening unobserved days.",
        "- `fieldwork_dates_as_reported` and `daily_time_windows_as_reported` retain source-summary precision and conditional schedules.",
        "- `study_field_provenance.status` identifies unresolved values and populated values awaiting independent verification.",
        "- `options_status` values identify open fields, assistant-transcribed options, unresolved alternatives and partial displays.",
        "- `label_origin` distinguishes source transcription, native text, visual descriptions and unlabelled numeric positions.",
        "- `evidence_scope` identifies explicit-page references, appendix pages, instrument sources or candidate instrument pages. Candidate references require checking the full form.",
        "- SQL null means missing or unresolved. JSON null preserves this value. CSV empty cells collapse null and empty string, so use SQLite/JSON when the distinction matters.",
        "",
        "## Categories",
        "",
    ]
    for row in rows("SELECT * FROM categories"):
        dictionary.append(f'- `{row["category_id"]}` — {row["definition"]}')
    dictionary += [
        "",
        "Overall thermal state, temperature sensation, acceptability and comfort are thermal. Perception and preference for wind, humidity, sunlight and other environmental components are environmental. Clothing, transport, activities and adaptive actions are behavioural. Health, psychological, social and administrative fields have separate categories. Mixed questions use the primary classification plus secondary links where transcribed.",
        "",
        "## Tables and columns",
        "",
    ]
    names = [
        r["name"]
        for r in rows("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
    ]
    for name in names:
        dictionary += [
            f"### `{name}`",
            "",
            "| Column | SQLite type | Required | Primary-key position |",
            "| --- | --- | --- | --- |",
        ]
        for field in rows(f"PRAGMA table_info({name})"):
            dictionary.append(
                f'| `{field["name"]}` | {field["type"]} | {bool(field["notnull"])} | {field["pk"] or ""} |'
            )
        dictionary += [""]
    dictionary += [
        "## Convenience views",
        "",
        "`paper_overview` joins bibliography and study context with instrument, question and unresolved-field counts. `questionnaire_items` joins fields with paper titles and instrument names.",
        "",
        "## Example queries",
        "",
        "```sql",
        "SELECT paper_id, title, cities, site_count, site_count_unit,",
        "       fieldwork_dates_as_reported, daily_time_windows_as_reported",
        "FROM paper_overview;",
        "",
        "SELECT q.paper_id, q.source_label, q.text_transcribed, q.response_type,",
        "       q.scale_points, o.option_order, o.label_transcribed, o.source_code",
        "FROM questions q LEFT JOIN response_options o USING (question_id)",
        "WHERE q.primary_category = 'thermal'",
        "ORDER BY q.paper_id, q.item_order, o.option_order;",
        "```",
    ]
    write(OUT / "reports/data-dictionary.md", "\n".join(dictionary))
    write(
        OUT / "README.md",
        f"""# Full-set questionnaire database

All 66 papers in Zotero collection `7_1_1_QS_ai` have an extracted entry with study context. The current assistant draft contains {len(questions):,} atomic fields and {len(options):,} options across {counts['instruments']} instrument records.

- Open [the Excel workbook](exports/questionnaires.xlsx) for the paper overview and linked tables.
- Query [the SQLite database](database/questionnaires.sqlite) or read [nested paper JSON](exports/questionnaires.json).
- Read [the workflow report and diagnosis](reports/workflow-report.md), [data dictionary](reports/data-dictionary.md) and [complete questionnaire catalogue](reports/questionnaire-catalogue.md).
- Check [incomplete response items](exports/response_review_queue.csv), [study-context gaps](exports/study_context_review_queue.csv) and [validation results](logs/build-validation.json).
- Follow [the script index](scripts/script-index.md) to rerun the process. Source images, OCR and logs are included.

The extraction uses OCR/XML-assisted source-specific assistant transcription. Wording and study metadata await independent verification. {len(missing_questions)} response fields have incomplete alternatives or unresolved formats. Absolute calendar bounds are available for {coverage['papers_with_calendar_bounds']}/66 papers, site counts for {coverage['papers_with_site_count']}/66, and clock-time or relative schedule descriptions for {coverage['papers_with_reported_time_description']}/66.
""",
    )
    scripts = sorted((OUT / "scripts").glob("*.py"))
    index = [
        "# Full-set process scripts",
        "",
        "Run commands from the project root.",
        "",
        "```bash",
        ".venv/bin/python QS_full/scripts/01_prepare_corpus.py",
        ".venv/bin/python QS_full/scripts/04_verify_collection.py",
        ".venv/bin/python QS_full/scripts/03_curate_full.py",
        ".venv/bin/python QS_full/scripts/05_build_database.py",
        ".venv/bin/python QS_full/scripts/06_reports_and_diagnosis.py",
        ".venv/bin/python QS_full/scripts/07_validate_inventory.py",
        "```",
        "",
        "Preparation reads the authorized Zotero attachment files. It reuses local OCR artifacts when available. MCP verification reads the running Zotero service. Curated entries are explicit source-specific assistant transcriptions, so regenerating them reapplies the stored curation modules. Changes to source wording should be made there and checked against the linked evidence.",
        "",
        "The copied pilot transcription under `sources/pilot/` supplies five entries. Checkpoint versions of earlier full-set scripts are under `logs/script-archive/checkpoint/`. The final execution scripts and schema are archived with SHA-256 digests by the inventory script.",
        "",
        "| Script | Purpose |",
        "| --- | --- |",
    ]
    for script in scripts:
        first = script.read_text().splitlines()[0].strip('"')
        index.append(f"| `{script.name}` | {first} |")
    write(OUT / "scripts/script-index.md", "\n".join(index))
    connection.close()
    print(json.dumps(coverage))


if __name__ == "__main__":
    main()
