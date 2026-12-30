# Questionnaire database pilot and workflow diagnosis

## Deliverables and outcome

The pilot contains 5 unique paper entries, 97 atomic question or form fields, 296 option records and 9 shared question groups. The database is `database/questionnaires.sqlite`. `exports/questionnaires.xlsx` provides filterable paper, question, option, category, evidence and issue sheets. `exports/questionnaires.json` contains one top-level object per paper. Normalized CSV tables support analysis and import into other tools.

The pilot used a purposive five-paper sample from the verified Zotero collection `7_1_1_QS_ai`. It covers a raster appendix, a raster multi-part figure with graphic scales, a tiled raster matrix form, an image-based table and a separate Word supplement. The five instruments were transcribed with OCR/XML assistance and checked against their source images or XML. Structuring and category assignment involved assistant review. Independent human verification remains pending.

## Sample and source locations

| Paper | Zotero key | Instrument source | Atomic fields | Option records |
|---|---|---|---|---|
| Lau, Kevin Ka-Lun; Choi, Chun Yin (12/2021) | DLMGBCJP | Appendix 1 | 22 | 54 |
| Ma, Xiaoyan; Tian, Yu; Du, Meng; Hong, Bo; Lin, Borong (05/2021) | XD6VK9K3 | Figure 4 | 22 | 61 |
| Wang, Wenqing; Li, Yanhan; Li, Liang; Wang, Ruosang; Wang, Yiqi (12/2023) | WJIG5IUR | Supplement Appendix I, parts 1–3 | 22 | 71 |
| Xiong, Jie; Cheng, Bin; Zhang, Jian; Liu, Yisha; Tan, Xinyu; Shi, Manjiang; He, Xumei; Guo, Jierui (10/2023) | BFVKR4WF | Table 3 | 12 | 44 |
| Xue, Jiao; Hu, Xiao; Sani, Shu Nuke; Wu, Yuanyuan; Li, Xinyu; Chai, Liang; Lai, Dayi (2020-11-09) | NTXF2JYZ | Figure 2 | 19 | 66 |

The source manifest retains titles, DOI, authors, Zotero item and attachment keys, original file paths, instrument locators and source SHA-256 digests. PDF pages use one-based file sequence numbers. Word paragraph/block numbers identify source passages independently of a rendering application's pagination. Four PDF pages were rendered at 300 dpi. The Word questionnaire was extracted directly from `word/document.xml`.

## Database design

The root `papers` table gives each Zotero paper one entry. Child `instruments` rows allow later addition of language versions or seasonal variants to the same paper. `questions` stores one atomic answerable field per row. Matrix rows retain their shared stem through `question_groups`, and `response_options` stores labels, printed codes, order, option groups and conditional free-text requirements. `question_categories` supports a primary realm plus secondary realms. `evidence` links each item to a source attachment and page or XML block. `quality_issues` preserves extraction problems and source inconsistencies.

Atomic fields include questionnaire headers, observer-recorded fields, each matrix row and each part of compound anthropometric fields. For example, Ma et al.'s one preference matrix becomes four linked fields, and Xiong et al.'s combined weight/height/age question becomes three fields. Counts therefore describe database fields. Shared groups and original item labels preserve the authors' questionnaire organization.

SQLite foreign keys, uniqueness constraints and response-type checks enforce the links. The `paper_entries` view supplies one row per paper with instrument, question and option counts. `question_catalog` joins paper metadata, questions, categories, source attachment and PDF page. Excel and CSV exports repeat these convenient joined fields, while the normalized tables retain the full relational structure.

## Category rules

Overall thermal sensation, comfort, acceptability and air-temperature preference/evaluation receive primary `thermal`. Component judgements about wind, humidity and solar radiation receive primary `environmental` and secondary `thermal`. This rule follows the requested distinction between thermal state and other environmental attributes while preserving their thermal relevance. Aesthetic, acoustic, facility, landscape and general space evaluations are environmental. Clothing and activities are behavioural. Demographics, anthropometry, residence and disease history are personal, with a secondary health category for the disease checklist. Dates, survey locations, interviewer fields and eligibility are administrative.

| Primary category | Atomic fields |
|---|---|
| thermal | 18 |
| behavioural | 16 |
| personal | 24 |
| environmental | 22 |
| administrative | 17 |

The classification policy is an explicit pilot choice. Alternative projects can reclassify wind, humidity or solar items through the category-link table while retaining the source transcription and construct labels.

## Response-format rules

The catalogue distinguishes binary, single choice, multiple-choice checklist, unspecified categorical selection, ordered category scales, Likert-type agreement/evaluation, graphic rating lines, open text, open numeric, date and time. Each closed item has alternatives. Open fields have empty option sets. Printed numbers and letters are retained as source codes. Missing printed codes remain null. Option order indexes support display and carry no source scoring implication.

A graphic line may have three or seven labeled anchors plus minor ticks. Its anchors and minimum/maximum are stored, with `scale_points` null and an explanation of the unresolved scoring resolution. The five graphic-rating fields in this pilot are Ma et al.'s sensation, comfort and space-satisfaction lines, and Xiong et al.'s sensation and comfort lines. Discrete seven-category verbal scales are stored as ordinal scales. Agreement and site-evaluation items use the Likert-type class.

Four fields retain unspecified selection cardinality. Clothing and adaptive-action checklists record the explicit or semantic basis for multiple selections. A separate conditional open field captures an Other response where provided. The source's illness checklist has three disease groups and no printed None alternative. Original units remain null when the instrument leaves them unstated.

| Response format | Atomic fields |
|---|---|
| graphic_rating_scale | 5 |
| single_choice | 7 |
| binary | 10 |
| open_numeric | 12 |
| categorical_choice_unspecified | 4 |
| time | 5 |
| date | 4 |
| open_text | 11 |
| ordinal_scale | 30 |
| likert_scale | 4 |
| multiple_choice | 5 |

## Executed workflow

1. Selected the five source-verified instruments and resolved their original attachments from the prior screening manifest.
2. Computed source-file digests, rendered full PDF pages, extracted native PDF words, and parsed Word XML into numbered blocks.
3. Cropped instrument regions in PDF-point coordinates and ran Tesseract in English at 300 dpi with page-segmentation modes 6 and 11. Text files and TSV token boxes preserve both results.
4. Compared OCR with images. Transcribed literal stems, subitems, options, codes, conditions and instructions into a versioned structured file. Classified constructs and response formats using the codebook.
5. Built a disposable SQLite snapshot inside a transaction, checked it, then replaced the published pilot snapshot. Exported nested JSON, normalized CSV and Excel views.
6. Validated source digests, relational integrity, option completeness, export equivalence and preservation of anomalies. Rendered the report and question catalogue.

The recorded runtime used Python 3.12.13, PyMuPDF 1.28.2 and tesseract 5.5.5. Initial source extraction and full-page OCR took 7.84 seconds. The recorded cropped OCR pass took 5.04 seconds. These measurements cover those scripted stages only. Source review and structured transcription time were unmeasured.

## OCR diagnosis

The four displayed PDF instruments have image-based content. Instrument-region native text recovered zero closed-option labels in each of those four forms. The Word supplement recovered all 71 labels through XML. Native PDF text can return a plausible paper caption and methods while omitting the questionnaire content itself.

The table measures presence of the full option-label phrase after case, punctuation and whitespace normalization. Repeated labels count once per question-option record. The reference is the assistant-checked transcription from the same pilot.

| Paper key | Reference option records | Native text labels | OCR PSM 6 labels | OCR PSM 11 labels |
|---|---|---|---|---|
| DLMGBCJP | 54 | 0/54 (0.0%) | 54/54 (100.0%) | 54/54 (100.0%) |
| XD6VK9K3 | 61 | 0/61 (0.0%) | 51/61 (83.6%) | 52/61 (85.2%) |
| NTXF2JYZ | 66 | 0/66 (0.0%) | 41/66 (62.1%) | 55/66 (83.3%) |
| BFVKR4WF | 44 | 0/44 (0.0%) | 40/44 (90.9%) | 40/44 (90.9%) |
| WJIG5IUR | 71 | 71/71 (100.0%) | XML source | XML source |

PSM 11 improved label presence for the dense Ma and Xue layouts. The Xue matrix remained problematic because text was fragmented across cells and lines. OCR also confused checkbox marks with leading letters, the digit 1 with I/l, the digit 5 with S and scale minus signs. High token confidence can accompany an incorrect code or a displaced matrix label.

Label presence is a limited extraction diagnostic. It cannot establish which row or question a label belongs to. It can count a label found elsewhere in a repeated matrix and can miss a correctly recognized phrase split by unrelated text. The label-recovery percentages, token confidences and source-review flags provide operational checks. An independent reference set is needed to estimate extraction accuracy, categorization agreement, omission rates or reliability.

## Issues found and treatment

| Problem | Observed example | Database treatment |
|---|---|---|
| Image-only questionnaire | Xue's Figure 2 is tiled into five raster strips | Full-page rendering and instrument-region OCR supply the form content |
| Crop truncation | Initial Xiong crop omitted the right edge and final time/date question | Expanded the crop, reran both layouts and visually checked its complete boundary |
| Source numeric inconsistency | Wang supplement prints Cold(3), duplicating Hot(3) | Retained 3 and flagged likely intended -3 for source clarification |
| Source label inconsistency | Xue humidity row uses Weak between Very dry and Slightly dry | Preserved Weak and flagged semantic inconsistency |
| Source spelling/numbering | Lau prints Slightly Warner and combined 13/14 with blanks 19/20; Ma prints Siting | Retained printed wording and source numbering in notes |
| Overlapping category bins | Xue residence alternatives include 1–3 and 3–7 years | Kept labels with an overlap warning |
| Unknown scoring resolution | Graphic lines contain minor ticks and example marks | Recorded anchors, limits and uncertainty with null discrete point count |
| Unstated units | Ma's figure leaves anthropometric units unprinted | Units remain null |
| Unstated selection count | Activity and environmental-change lists | Cardinality remains unspecified where the display provides insufficient instruction |

The issue register contains 15 records, including two marked `needs_source_clarification`. Resolved OCR/crop issues remain in the audit history. The final database passed 234 scripted checks. SQLite integrity was `ok`, foreign-key errors were zero, all 65 closed fields had option records, and all 32 open fields had empty option sets. All 97 fields have category and evidence links. All five original attachment digests matched the source manifest.

## Workflow assessment and next-stage design

The five-paper pilot produces a usable, source-linked database with reviewed stems and alternatives. The most labor-intensive stages are crop selection, matrix association, graphic-scale interpretation and source-specific transcription. `03_curate_questions.py` records that assisted transcription explicitly. It reproduces these five records and requires extension for new instruments. Adding a new PDF to the source folder alone does not populate a reviewed database entry.

For the next stage, detect candidate questionnaire regions from captions and image layouts, retain a complete-page fallback, and crop matrix cells with row/column coordinates. Add candidate structured extraction with a schema validator, keeping raw OCR and proposed records separate from reviewed records. Ask a human reviewer to verify every field in this pilot, adjudicate category boundaries and scoring ambiguities, and record corrections as a versioned benchmark. Then measure question coverage, exact option/code matching and category agreement on held-out instruments. This pilot's assistant self-checks establish reproducibility and internal consistency only.

The sample is limited to English-language forms, including an English translation of a Chinese questionnaire. Ranking, transportation and occupation items are absent from this sample. Future testing should include non-English instruments, dense tables, separate seasonal forms, ranking and more extensive branching. Environmental/thermal category boundaries and the treatment of graphic scales need explicit review before broad-scale coding. Preserve original scoring and wording in the raw layer, adding harmonized values only through separate documented mappings.

## Reproduction

Run these commands from the project root with the current local attachments available.

```bash
.venv/bin/python QS_test/scripts/01_extract_sources.py
.venv/bin/python QS_test/scripts/02_crop_ocr.py
.venv/bin/python QS_test/scripts/03_curate_questions.py
.venv/bin/python QS_test/scripts/04_build_database.py
.venv/bin/python QS_test/scripts/05_validate_and_diagnose.py
.venv/bin/python QS_test/scripts/06_write_reports.py
```

`01_extract_sources.py` reads the earlier project screening manifest. Source file paths in the manifest identify the original Zotero attachments and may need updating on another host. The saved forms, OCR and curated JSON support database rebuilding and source review within this folder. The database build checks the original source digests when those files are available. Re-running the pipeline regenerates derived pilot files.
