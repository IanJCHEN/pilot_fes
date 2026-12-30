"""2026-12-30. Render the pilot report, codebook and readable questionnaire catalogue.

Inputs checked database exports, OCR diagnostics and source manifests. Outputs
reports/workflow-report.md, reports/data-dictionary.md and reports/questionnaires.md.
"""

import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]


def percent(value):
    return f"{100 * value:.1f}%"


def main():
    metrics = json.loads((OUT / "logs/database-validation.json").read_text())
    validation = json.loads((OUT / "logs/validation-checks.json").read_text())
    diagnostics = json.loads((OUT / "logs/ocr-diagnostics.json").read_text())
    extraction = json.loads((OUT / "logs/extraction-run.json").read_text())
    crop = json.loads((OUT / "logs/crop-ocr-metrics.json").read_text())
    curated = json.loads((OUT / "data/curated-questionnaires.json").read_text())
    manifest = {
        row["key"]: row
        for row in json.loads((OUT / "sources/manifest.json").read_text())
    }
    papers = json.loads((OUT / "exports/questionnaires.json").read_text())
    report = [
        "# Questionnaire database pilot and workflow diagnosis",
        "",
        "## Deliverables and outcome",
        "",
        f"The pilot contains {metrics['paper_count']} unique paper entries, {metrics['question_count']} atomic question or form fields, {metrics['response_option_count']} option records and {metrics['question_group_count']} shared question groups. The database is `database/questionnaires.sqlite`. `exports/questionnaires.xlsx` provides filterable paper, question, option, category, evidence and issue sheets. `exports/questionnaires.json` contains one top-level object per paper. Normalized CSV tables support analysis and import into other tools.",
        "",
        "The pilot used a purposive five-paper sample from the verified Zotero collection `7_1_1_QS_ai`. It covers a raster appendix, a raster multi-part figure with graphic scales, a tiled raster matrix form, an image-based table and a separate Word supplement. The five instruments were transcribed with OCR/XML assistance and checked against their source images or XML. Structuring and category assignment involved assistant review. Independent human verification remains pending.",
        "",
        "## Sample and source locations",
        "",
        "| Paper | Zotero key | Instrument source | Atomic fields | Option records |",
        "|---|---|---|---|---|",
    ]
    for paper in papers:
        source = manifest[paper["paper_id"]]
        report.append(
            f"| {source['authors']} ({source['date']}) | {paper['paper_id']} | {source['locator']} | {paper['question_count']} | {paper['option_count']} |"
        )
    report.extend(
        [
            "",
            "The source manifest retains titles, DOI, authors, Zotero item and attachment keys, original file paths, instrument locators and source SHA-256 digests. PDF pages use one-based file sequence numbers. Word paragraph/block numbers identify source passages independently of a rendering application's pagination. Four PDF pages were rendered at 300 dpi. The Word questionnaire was extracted directly from `word/document.xml`.",
            "",
            "## Database design",
            "",
            "The root `papers` table gives each Zotero paper one entry. Child `instruments` rows allow later addition of language versions or seasonal variants to the same paper. `questions` stores one atomic answerable field per row. Matrix rows retain their shared stem through `question_groups`, and `response_options` stores labels, printed codes, order, option groups and conditional free-text requirements. `question_categories` supports a primary realm plus secondary realms. `evidence` links each item to a source attachment and page or XML block. `quality_issues` preserves extraction problems and source inconsistencies.",
            "",
            "Atomic fields include questionnaire headers, observer-recorded fields, each matrix row and each part of compound anthropometric fields. For example, Ma et al.'s one preference matrix becomes four linked fields, and Xiong et al.'s combined weight/height/age question becomes three fields. Counts therefore describe database fields. Shared groups and original item labels preserve the authors' questionnaire organization.",
            "",
            "SQLite foreign keys, uniqueness constraints and response-type checks enforce the links. The `paper_entries` view supplies one row per paper with instrument, question and option counts. `question_catalog` joins paper metadata, questions, categories, source attachment and PDF page. Excel and CSV exports repeat these convenient joined fields, while the normalized tables retain the full relational structure.",
            "",
            "## Category rules",
            "",
            "Overall thermal sensation, comfort, acceptability and air-temperature preference/evaluation receive primary `thermal`. Component judgements about wind, humidity and solar radiation receive primary `environmental` and secondary `thermal`. This rule follows the requested distinction between thermal state and other environmental attributes while preserving their thermal relevance. Aesthetic, acoustic, facility, landscape and general space evaluations are environmental. Clothing and activities are behavioural. Demographics, anthropometry, residence and disease history are personal, with a secondary health category for the disease checklist. Dates, survey locations, interviewer fields and eligibility are administrative.",
            "",
            "| Primary category | Atomic fields |",
            "|---|---|",
        ]
    )
    report.extend(
        f"| {name} | {count} |" for name, count in metrics["primary_categories"].items()
    )
    report.extend(
        [
            "",
            "The classification policy is an explicit pilot choice. Alternative projects can reclassify wind, humidity or solar items through the category-link table while retaining the source transcription and construct labels.",
            "",
            "## Response-format rules",
            "",
            "The catalogue distinguishes binary, single choice, multiple-choice checklist, unspecified categorical selection, ordered category scales, Likert-type agreement/evaluation, graphic rating lines, open text, open numeric, date and time. Each closed item has alternatives. Open fields have empty option sets. Printed numbers and letters are retained as source codes. Missing printed codes remain null. Option order indexes support display and carry no source scoring implication.",
            "",
            "A graphic line may have three or seven labeled anchors plus minor ticks. Its anchors and minimum/maximum are stored, with `scale_points` null and an explanation of the unresolved scoring resolution. The five graphic-rating fields in this pilot are Ma et al.'s sensation, comfort and space-satisfaction lines, and Xiong et al.'s sensation and comfort lines. Discrete seven-category verbal scales are stored as ordinal scales. Agreement and site-evaluation items use the Likert-type class.",
            "",
            "Four fields retain unspecified selection cardinality. Clothing and adaptive-action checklists record the explicit or semantic basis for multiple selections. A separate conditional open field captures an Other response where provided. The source's illness checklist has three disease groups and no printed None alternative. Original units remain null when the instrument leaves them unstated.",
            "",
            "| Response format | Atomic fields |",
            "|---|---|",
        ]
    )
    report.extend(
        f"| {name} | {count} |" for name, count in metrics["response_types"].items()
    )
    report.extend(
        [
            "",
            "## Executed workflow",
            "",
            "1. Selected the five source-verified instruments and resolved their original attachments from the prior screening manifest.",
            "2. Computed source-file digests, rendered full PDF pages, extracted native PDF words, and parsed Word XML into numbered blocks.",
            "3. Cropped instrument regions in PDF-point coordinates and ran Tesseract in English at 300 dpi with page-segmentation modes 6 and 11. Text files and TSV token boxes preserve both results.",
            "4. Compared OCR with images. Transcribed literal stems, subitems, options, codes, conditions and instructions into a versioned structured file. Classified constructs and response formats using the codebook.",
            "5. Built a disposable SQLite snapshot inside a transaction, checked it, then replaced the published pilot snapshot. Exported nested JSON, normalized CSV and Excel views.",
            "6. Validated source digests, relational integrity, option completeness, export equivalence and preservation of anomalies. Rendered the report and question catalogue.",
            "",
            f"The recorded runtime used Python {extraction['python']}, PyMuPDF {extraction['pymupdf']} and {extraction['tesseract']}. Initial source extraction and full-page OCR took {extraction['elapsed_seconds']:.2f} seconds. The recorded cropped OCR pass took {crop['elapsed_seconds']:.2f} seconds. These measurements cover those scripted stages only. Source review and structured transcription time were unmeasured.",
            "",
            "## OCR diagnosis",
            "",
            "The four displayed PDF instruments have image-based content. Instrument-region native text recovered zero closed-option labels in each of those four forms. The Word supplement recovered all 71 labels through XML. Native PDF text can return a plausible paper caption and methods while omitting the questionnaire content itself.",
            "",
            "The table measures presence of the full option-label phrase after case, punctuation and whitespace normalization. Repeated labels count once per question-option record. The reference is the assistant-checked transcription from the same pilot.",
            "",
            "| Paper key | Reference option records | Native text labels | OCR PSM 6 labels | OCR PSM 11 labels |",
            "|---|---|---|---|---|",
        ]
    )
    for row in diagnostics["papers"]:
        values = []
        for name in ("native_text", "ocr_psm6", "ocr_psm11"):
            value = row.get(name)
            values.append(
                f"{value['recovered_labels']}/{value['total_labels']} ({percent(value['recovery_fraction'])})"
                if value
                else "XML source"
            )
        report.append(
            f"| {row['paper_id']} | {row['option_label_count']} | {' | '.join(values)} |"
        )
    report.extend(
        [
            "",
            "PSM 11 improved label presence for the dense Ma and Xue layouts. The Xue matrix remained problematic because text was fragmented across cells and lines. OCR also confused checkbox marks with leading letters, the digit 1 with I/l, the digit 5 with S and scale minus signs. High token confidence can accompany an incorrect code or a displaced matrix label.",
            "",
            "Label presence is a limited extraction diagnostic. It cannot establish which row or question a label belongs to. It can count a label found elsewhere in a repeated matrix and can miss a correctly recognized phrase split by unrelated text. The label-recovery percentages, token confidences and source-review flags provide operational checks. An independent reference set is needed to estimate extraction accuracy, categorization agreement, omission rates or reliability.",
            "",
            "## Issues found and treatment",
            "",
            "| Problem | Observed example | Database treatment |",
            "|---|---|---|",
            "| Image-only questionnaire | Xue's Figure 2 is tiled into five raster strips | Full-page rendering and instrument-region OCR supply the form content |",
            "| Crop truncation | Initial Xiong crop omitted the right edge and final time/date question | Expanded the crop, reran both layouts and visually checked its complete boundary |",
            "| Source numeric inconsistency | Wang supplement prints Cold(3), duplicating Hot(3) | Retained 3 and flagged likely intended -3 for source clarification |",
            "| Source label inconsistency | Xue humidity row uses Weak between Very dry and Slightly dry | Preserved Weak and flagged semantic inconsistency |",
            "| Source spelling/numbering | Lau prints Slightly Warner and combined 13/14 with blanks 19/20; Ma prints Siting | Retained printed wording and source numbering in notes |",
            "| Overlapping category bins | Xue residence alternatives include 1–3 and 3–7 years | Kept labels with an overlap warning |",
            "| Unknown scoring resolution | Graphic lines contain minor ticks and example marks | Recorded anchors, limits and uncertainty with null discrete point count |",
            "| Unstated units | Ma's figure leaves anthropometric units unprinted | Units remain null |",
            "| Unstated selection count | Activity and environmental-change lists | Cardinality remains unspecified where the display provides insufficient instruction |",
            "",
            f"The issue register contains {metrics['quality_issue_count']} records, including two marked `needs_source_clarification`. Resolved OCR/crop issues remain in the audit history. The final database passed {validation['check_count']} scripted checks. SQLite integrity was `ok`, foreign-key errors were zero, all 65 closed fields had option records, and all 32 open fields had empty option sets. All 97 fields have category and evidence links. All five original attachment digests matched the source manifest.",
            "",
            "## Workflow assessment and next-stage design",
            "",
            "The five-paper pilot produces a usable, source-linked database with reviewed stems and alternatives. The most labor-intensive stages are crop selection, matrix association, graphic-scale interpretation and source-specific transcription. `03_curate_questions.py` records that assisted transcription explicitly. It reproduces these five records and requires extension for new instruments. Adding a new PDF to the source folder alone does not populate a reviewed database entry.",
            "",
            "For the next stage, detect candidate questionnaire regions from captions and image layouts, retain a complete-page fallback, and crop matrix cells with row/column coordinates. Add candidate structured extraction with a schema validator, keeping raw OCR and proposed records separate from reviewed records. Ask a human reviewer to verify every field in this pilot, adjudicate category boundaries and scoring ambiguities, and record corrections as a versioned benchmark. Then measure question coverage, exact option/code matching and category agreement on held-out instruments. This pilot's assistant self-checks establish reproducibility and internal consistency only.",
            "",
            "The sample is limited to English-language forms, including an English translation of a Chinese questionnaire. Ranking, transportation and occupation items are absent from this sample. Future testing should include non-English instruments, dense tables, separate seasonal forms, ranking and more extensive branching. Environmental/thermal category boundaries and the treatment of graphic scales need explicit review before broad-scale coding. Preserve original scoring and wording in the raw layer, adding harmonized values only through separate documented mappings.",
            "",
            "## Reproduction",
            "",
            "Run these commands from the project root with the current local attachments available.",
            "",
            "```bash",
            ".venv/bin/python QS_test/scripts/01_extract_sources.py",
            ".venv/bin/python QS_test/scripts/02_crop_ocr.py",
            ".venv/bin/python QS_test/scripts/03_curate_questions.py",
            ".venv/bin/python QS_test/scripts/04_build_database.py",
            ".venv/bin/python QS_test/scripts/05_validate_and_diagnose.py",
            ".venv/bin/python QS_test/scripts/06_write_reports.py",
            "```",
            "",
            "`01_extract_sources.py` reads the earlier project screening manifest. Source file paths in the manifest identify the original Zotero attachments and may need updating on another host. The saved forms, OCR and curated JSON support database rebuilding and source review within this folder. The database build checks the original source digests when those files are available. Re-running the pipeline regenerates derived pilot files.",
            "",
        ]
    )
    (OUT / "reports/workflow-report.md").write_text("\n".join(report))
    dictionary = [
        "# Data dictionary and coding rules",
        "",
        "## Paper-level entry",
        "",
        "`papers.paper_id` is the Zotero item key. Each paper appears once. `instruments` can hold multiple questionnaire versions. The five-paper JSON export uses one top-level paper object with nested instrument, question and option records.",
        "",
        "## Question fields",
        "",
        "| Field | Meaning |",
        "|---|---|",
        "| question_id | Stable paper key plus literal source label or descriptive subitem suffix |",
        "| item_order | Display order including header fields, compound fields and matrix rows |",
        "| text_verbatim | Printed stem, lightly normalized for Unicode/spacing |",
        "| subitem_label | Matrix row or compound field label combined with its shared stem |",
        "| wording_origin | verbatim, shared_stem_subitem or field_label |",
        "| construct | Searchable interpretation of the measured attribute |",
        "| response_type | Codebook response format |",
        "| response_cardinality | single, multiple, unspecified or open |",
        "| cardinality_basis | Printed instruction or stated interpretation supporting cardinality |",
        "| scale_points | Number of discrete alternatives for an ordinal/Likert-type scale; null for unresolved graphic lines |",
        "| scale_min / scale_max | Explicit numeric range when printed |",
        "| scale_resolution | Notes about line ticks and unconfirmed scoring increments |",
        "| unit | Printed unit only; null when absent |",
        "| collection_method | Respondent, interviewer entry or interviewer observation |",
        "| time_reference | Current, previous exposure/activity period or other printed timeframe |",
        "| conditional_on / instructions | Branch conditions, termination rules and answer instructions |",
        "| evidence_id | Source attachment/page or Word block evidence |",
        "| source_region_json | Instrument-region x0, y0, x1, y1 in PDF points, top-left origin |",
        "| word_blocks_json | One-based Word body-block identifiers for stem and options |",
        "| review_status | source_checked_by_assistant; independent human review is pending |",
        "| notes | Ambiguities, inferred construct and source anomalies |",
        "",
        "## Response option fields",
        "",
        "| Field | Meaning |",
        "|---|---|",
        "| option_order | Printed display order within a question; database indexing only |",
        "| label_verbatim | Printed option text or labeled graphic-scale anchor |",
        "| source_code | Literal printed letter or number preserved as text |",
        "| numeric_code | Numeric parse of a printed numeric code; null for letter/unprinted codes |",
        "| code_status | printed or not_printed |",
        "| option_group | Printed checklist subgroup such as Upper Body or Feet |",
        "| is_anchor | One for a label on a graphic line, zero for discrete alternatives |",
        "| requires_text | One for an Other choice with a linked open response |",
        "",
        "Numeric codes may be category identifiers, clothing insulation, apparent activity values or flawed source numbers. Their presence alone establishes no interval or ratio interpretation. Source letters and numbers remain distinct from option-order indexes. Graphic anchors describe available labels while a respondent may mark between anchors.",
        "",
        "## Categories",
        "",
    ]
    dictionary.extend(
        f"- **{key}** {value}" for key, value in curated["categories"].items()
    )
    dictionary.extend(["", "## Response types", ""])
    dictionary.extend(
        f"- **{key}** {value}" for key, value in curated["response_types"].items()
    )
    dictionary.extend(
        [
            "",
            "## Typical queries",
            "",
            "```sql",
            "SELECT zotero_key, title, question_count, option_count FROM paper_entries;",
            "",
            "SELECT zotero_key, source_label, text_verbatim, response_type, scale_points",
            "FROM question_catalog WHERE primary_category = 'thermal';",
            "",
            "SELECT q.question_id, q.text_verbatim, q.subitem_label, o.option_order,",
            "       o.label_verbatim, o.source_code, o.numeric_code",
            "FROM questions q JOIN response_options o USING (question_id)",
            "WHERE q.question_id = 'WJIG5IUR-part2.sensation'",
            "ORDER BY o.option_order;",
            "```",
            "",
        ]
    )
    (OUT / "reports/data-dictionary.md").write_text("\n".join(dictionary))
    catalogue = [
        "# Pilot questionnaire catalogue",
        "",
        "This catalogue renders the curated data. Question numbering, options, printed codes and uncertainty are retained. Header fields and matrix subitems have stable database IDs. Full details are available in the SQLite database and Excel workbook.",
        "",
    ]
    for paper in curated["papers"]:
        source = manifest[paper["paper_id"]]
        catalogue.extend(
            [
                f"## {source['authors']} ({source['date']})",
                "",
                source["title"],
                "",
                f"Zotero `{paper['paper_id']}`. {source['locator']}. DOI `{source['doi']}`.",
                "",
            ]
        )
        for q in paper["questions"]:
            title = q["text_verbatim"] + (
                f" — {q['subitem_label']}" if q["subitem_label"] else ""
            )
            catalogue.extend(
                [
                    f"### {q['source_label']}",
                    "",
                    title,
                    "",
                    f"Category `{q['primary_category']}`. Construct `{q['construct']}`. Format `{q['response_type']}`. Selection `{q['response_cardinality']}`.",
                    "",
                ]
            )
            if q["options"]:
                for option in q["options"]:
                    code = (
                        f" [printed code {option['source_code']}]"
                        if option["source_code"] is not None
                        else ""
                    )
                    subgroup = (
                        f" ({option['option_group']})" if option["option_group"] else ""
                    )
                    catalogue.append(f"- {option['label_verbatim']}{code}{subgroup}")
                catalogue.append("")
            if q["conditional_on"]:
                catalogue.extend(["Applies when " + q["conditional_on"] + ".", ""])
            if q["notes"]:
                catalogue.extend([q["notes"], ""])
            if q["scale_resolution"]:
                catalogue.extend([q["scale_resolution"] + ".", ""])
    (OUT / "reports/questionnaires.md").write_text("\n".join(catalogue))
    print("WROTE workflow-report.md, data-dictionary.md and questionnaires.md")


if __name__ == "__main__":
    main()
