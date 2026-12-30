# Questionnaire extraction pilot

Five paper entries were processed from Zotero collection `7_1_1_QS_ai`. The pilot contains 97 question/form fields and 296 response-option records.

## Open the results

- [Excel workbook](exports/questionnaires.xlsx) contains filterable paper, question, option, evidence and quality-issue sheets.
- [SQLite database](database/questionnaires.sqlite) preserves relational links and one root entry per paper.
- [Nested JSON](exports/questionnaires.json) provides one top-level object per paper.
- [Workflow report](reports/workflow-report.md) documents the sample, OCR results, database design, validation and diagnosis.
- [Readable questionnaires](reports/questionnaires.md) lists each extracted field and its response options.
- [Data dictionary](reports/data-dictionary.md) defines types, category rules, source codes and example queries.

## Folder contents

`sources/` holds source-page images, instrument crops, Word blocks and provenance. `ocr/` holds Tesseract text and token boxes. `data/` contains the reviewed structured transcription and SQL schema. `scripts/` contains the dated extraction/build/validation workflow. `exports/` contains Excel, JSON and CSV. `logs/` contains diagnostics, checks and process records. `reports/` contains the workflow report, codebook and readable catalogue.

The database records original wording, codes and anomalies. Graphic lines retain anchors and uncertain scoring resolution. Matrix questions and compound fields are split into linked atomic response fields. Wind, humidity and solar judgements use environmental primary categories with thermal secondary links. Health is an additional secondary category, and survey-control fields use administrative.

This is an OCR/XML-assisted, assistant-reviewed pilot. Independent human verification remains pending. The curation script records source-specific transcription for these five instruments. New instruments require extraction and review before database inclusion.

## Rebuild

Run from the project root with original source attachments available.

```bash
.venv/bin/python QS_test/scripts/01_extract_sources.py
.venv/bin/python QS_test/scripts/02_crop_ocr.py
.venv/bin/python QS_test/scripts/03_curate_questions.py
.venv/bin/python QS_test/scripts/04_build_database.py
.venv/bin/python QS_test/scripts/05_validate_and_diagnose.py
.venv/bin/python QS_test/scripts/06_write_reports.py
```
