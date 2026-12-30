# Full-set questionnaire workflow and diagnosis

## Delivered scope

The read-only Zotero MCP check verified all 66 entries in collection `7_1_1_QS_ai` (`HD8X8FPZ`). The snapshot was checked at 2026-12-30T12:17:06.885159+00:00. The database contains one root record per paper, with 71 linked instrument records, 1,458 atomic response fields and 5,398 response alternatives. Matrix rows, conditional text blanks and repeated scene cells contribute separate atomic fields.

SQLite is the relational database. Excel provides a paper overview and all normalized tables. Nested JSON has one object per paper and includes the complete linked question hierarchy. UTF-8 CSV files provide table-level access. The source manifest, form images, native text, OCR, scripts, validation receipts and action logs are stored in this directory.

## Workflow changes

1. Freeze the collection membership and retain Zotero keys and bibliographic metadata.
2. Extract local PDFs with PyMuPDF and Word text with XML parsing. Extract embedded questionnaire graphics and render questionnaire pages at 300 dpi.
3. Run local English Tesseract in PSM 6 and PSM 11, retaining text and token boxes. Use native text and source images alongside OCR for source-specific assistant transcription.
4. Read each paper’s methods and tables for city, country, site descriptions, site-count units, calendar dates, seasons, study design and daily schedule. Keep a source attachment and PDF page set for each field.
5. Preserve reported temporal descriptions. Normalize calendar bounds only where the reviewed summary provides explicit day, month or year precision. Represent intermittent survey days and exclusions in the reported text.
6. Build the normalized database in a temporary staging directory. Check relationships, source digests, evidence paths, option availability and export roundtrips before publishing the snapshot.

## Study-context coverage

| Field | Papers with extracted information |
| --- | --- |
| City or cities | 64/66 |
| Country or countries | 66/66 |
| Site count with count unit | 63/66 |
| Reported fieldwork description | 63/66 |
| Absolute calendar bounds | 59/66 |
| Reported clock-time or relative schedule | 54/66 |

These counts describe extracted coverage. All study values carry assistant-summary review status. Countries, seasons, headers and geographic labels may be normalized. Source page lists identify the reviewed methods section and can cover several fields. Site-description rows can describe several points. Use `site_count` with `site_count_unit` for count comparisons.

## Source corrections made during the run

- Harbin tracking-study daily periods were corrected to 07:00–09:00, 11:00–13:00 and 17:00–18:00. The paper defines four parameter preferences and a parameter-importance ranking. The screenshot leaves activity, clothing and health details unresolved. [IGG4EA8G methods p4](../sources/fulltext/9EBYTTCI.json)
- Groningen participant fieldwork was corrected to five dates in 2015. Summer 2014 describes a pre-test. [N7YM6PD7 methods p2](../sources/fulltext/URJ9GEAX.json)
- The Guangzhou campus paper gives questionnaire sessions on 14–15 July 2010 and earlier environmental monitoring on 4–6 July. The campaign table stores both activities. The Nanjing paper also has two activity-specific date ranges. See the catalogue entries for `XLQJEM3W` and `X9W76WKA`.
- Four spaces were confirmed for the Xi’an children’s park and for the Zhangjiakou age-friendly community. Three Wuxi villages are recorded with village-level count units.
- All six attached VR appendices were added, including realism, presence, affect, restoration and scene screening. Repeated scene cells are explicit fields. Duplicate feelings and inconsistent scene labels remain in the transcription. [ARWBQYRG appendices pp16–18](../sources/fulltext/TJFUMSDT.json)
- The Xi’an machine-learning questionnaire repeats `Warm` and code `+2` at its final two sensation positions. The transcription retains the repeated label and numeric code. The Delhi affect matrix retains printed repeated positive codes. See the catalogue entries for `3YEBNH4R` and `XAFTYKTR`.
- Eight response rows in the Melbourne paper reproduce only one alternative. Alternatives initially carried from a related publication were withdrawn. The available first alternatives remain flagged as partial source displays. See `UIWKUGWW` in the review queue.

## Extraction diagnosis

13 atomic fields across 3 papers have incomplete alternatives or an unresolved response format. Two local-dress checklists remain unreadable, three phone-survey fields have incomplete displayed information and eight Melbourne table rows reproduce their first alternative. These fields retain explicit status flags.

The work combines local OCR and source-specific assistant transcription. Exact wording accuracy, category reliability and extraction recall have no independent numeric estimate. Some question stems are normalized labels or methods-derived construct names. `wording_status`, `label_origin`, `options_status`, `evidence_scope` and the source images preserve that distinction. Public exports use `text_transcribed`. The curation input retains its legacy `text_verbatim` key with the same status flags.

Many multi-page instruments have an instrument-level candidate evidence page. Use `evidence_scope` and all manifest-linked form pages when checking a field. Precise row-level coordinates are available for the carried pilot fields where supplied, while full-set OCR TSV files retain token boxes.

The full set includes papers that reproduce only a questionnaire extract. The field inventory covers the material recovered from the attached instruments and methods. Missing questionnaire sections and missing options have an unresolved status where identified. The sources’ typographical errors, overlapping age bands, duplicate codes and repeated items can affect downstream comparisons.

English OCR can miss multilingual characters, fine tick boxes, tiny labels and pictograms. Font shapes and two-column PDFs can merge source lines. PSM 6/11 agreement and confidence are screening aids. A high OCR confidence score gives no direct measure of questionnaire fidelity.

Closed scales retain their observed order. Missing verbal labels on numeric positions are stored as null with `unlabelled_numeric_position`. Pictogram descriptions use `visual_symbol_description`. Numeric source codes may be normalized to strings and can omit a printed leading plus sign. Original images provide the literal typography.

Calendar bounds use the outer limits of reported sampling. Year and month precision are retained. Multi-city, multi-season and site-specific schedules remain available as reported text, with further campaign decomposition left for a source-verification pass. Duration or exposure periods can appear alongside daily clock times. Timezone values remain unresolved.

## Validation

The build passed SQLite integrity and foreign-key checks, the exact 66-paper membership comparison, source and evidence digest checks, question/option count checks, scale-length checks, explicit missing-option checks, calendar precision checks, CSV value roundtrips, Excel sheet/header counts and nested JSON reopening. Source-specific regression assertions cover the corrected 2015/2010 dates, incomplete Melbourne options, repeated Xi’an codes and VR appendix counts.

The existing project test suite passed four tests. Black and Ruff checks passed for the full-set scripts. Build validation checks structure and recorded invariants. Independent source transcription accuracy remains unmeasured.

## Review queues

The response queue lists each incomplete item. The study-context queue lists papers with a missing city, count, absolute calendar bound or daily schedule. Every populated study field also has a provenance row and pending verification status.

| Paper | Unresolved study fields |
| --- | --- |
| NTXF2JYZ | daily schedule |
| B2IM6DEP | daily schedule |
| KS9Q7E4P | calendar bounds |
| 3YEBNH4R | site count |
| GWB283AN | daily schedule |
| PJB2LSFL | daily schedule |
| 7L43E6XI | daily schedule |
| UCA28PGZ | daily schedule |
| ARWBQYRG | city, calendar bounds, daily schedule |
| X2HIMTTW | daily schedule |
| LVTFCN9Z | city, calendar bounds |
| UK8GPTH2 | calendar bounds |
| YDVVCGZX | site count |
| SHNGCXEE | daily schedule |
| ZHC3RAQL | calendar bounds |
| FLT3RHNW | calendar bounds |
| FHQ3AUJ7 | site count, daily schedule |
| XLQJEM3W | daily schedule |
| 2FYB6QCC | calendar bounds |
| KGNEW4RS | daily schedule |

## Files and reproduction

Start with `exports/questionnaires.xlsx` and its `paper_overview` sheet. Use `database/questionnaires.sqlite` for queries and `exports/questionnaires.json` for one-object-per-paper access. The schema and field definitions are in `data/schema.sql` and `reports/data-dictionary.md`. The complete readable transcription is in `reports/questionnaire-catalogue.md`.

Run the commands in `scripts/script-index.md` from the project root. Rebuilding the curated database uses the archived full-set evidence and copied pilot input. Source preparation requires access to the manifest’s local Zotero attachment paths. A fresh MCP membership check requires the running Zotero application and local API access.

The full-set folder contains cached published source text and blank questionnaire images. Original PDF/Word binaries stay referenced by their local paths and SHA-256 digests. The current exports can be read independently of those original binaries. Re-extracting sources requires the authorized library files.
