# Full-set process scripts

Run commands from the project root.

```bash
.venv/bin/python QS_full/scripts/01_prepare_corpus.py
.venv/bin/python QS_full/scripts/04_verify_collection.py
.venv/bin/python QS_full/scripts/03_curate_full.py
.venv/bin/python QS_full/scripts/05_build_database.py
.venv/bin/python QS_full/scripts/06_reports_and_diagnosis.py
.venv/bin/python QS_full/scripts/07_validate_inventory.py
```

Preparation reads the authorized Zotero attachment files. It reuses local OCR artifacts when available. MCP verification reads the running Zotero service. Curated entries are explicit source-specific assistant transcriptions, so regenerating them reapplies the stored curation modules. Changes to source wording should be made there and checked against the linked evidence.

The copied pilot transcription under `sources/pilot/` supplies five entries. Checkpoint versions of earlier full-set scripts are under `logs/script-archive/checkpoint/`. The final execution scripts and schema are archived with SHA-256 digests by the inventory script.

| Script | Purpose |
| --- | --- |
| `01_prepare_corpus.py` | 2026-12-30. Prepare full-set questionnaire and study evidence from local Zotero. |
| `02_read_evidence.py` | 2026-12-30. Print bounded source packets for source-linked extraction review. |
| `03_curate_full.py` | 2026-12-30. Source-reviewed full-set transcription and study metadata. |
| `04_verify_collection.py` | 2026-12-30. Read current Zotero collection membership through MCP. |
| `05_build_database.py` | 2026-12-30. Build normalized full-set database and portable exports. |
| `06_reports_and_diagnosis.py` | 2026-12-30. Generate full-set catalogue, database documentation and diagnosis. |
| `07_validate_inventory.py` | 2026-12-30. Independently reopen exports, check consistency and inventory files. |
| `08_record_process.py` | 2026-12-30. Record full-set action/observation receipts and reproducible checks. |
| `curation_additional_instruments.py` | 2026-12-30. Transcribe attached VR appendices from PDF pages 16–18. |
| `curation_batch02.py` | 2026-12-30. Full-set source transcription, second ten-paper evidence batch. |
| `curation_batch03.py` | 2026-12-30. Source transcription for Amsterdam, Karlsruhe, Lai/Lam and VR studies. |
| `curation_batch04.py` | 2026-12-30. Questionnaires in the fourth source-review batch. |
| `curation_batch05.py` | 2026-12-30. Source transcription for the fifth group of questionnaires. |
| `curation_batch06.py` | 2026-12-30. Source transcription for the sixth set of ten paper entries. |
| `curation_batch07.py` | 2026-12-30. Remaining six questionnaires and contextual data for pilot papers. |
| `curation_quality.py` | 2026-12-30. Apply source corrections and explicit uncertainty to all 66 entries. |
