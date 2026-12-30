# Pilot script archive

All scripts belong to the questionnaire extraction pilot dated 2026-12-30. Inputs and outputs are documented in each script's module docstring. Run from the project root with its `.venv/bin/python` interpreter.

| Script | Purpose |
|---|---|
| 01_extract_sources.py | Source provenance, full-page rendering, native text, Word XML and full-page OCR |
| 02_crop_ocr.py | Instrument regions, source previews and two-layout cropped OCR |
| 03_curate_questions.py | Source-checked five-paper transcription, response options, categories and quality issues |
| 04_build_database.py | Relational database construction, integrity validation and Excel/CSV/JSON exports |
| 05_validate_and_diagnose.py | Export/database consistency checks, regression checks and raw label-recovery diagnosis |
| 06_write_reports.py | Workflow report, data dictionary and readable questionnaire catalogue |
| 07_inventory.py | Final artifact inventory and script archive index |

Script 03 contains the reviewed pilot transcription. Extending the workflow requires source review and a new version of that transcription for additional instruments. Raw OCR remains separately archived. Source and script files are distinguished from derived database and export snapshots in the folder layout.
