# Questionnaire Atlas

A local Material Design 3 web application for reviewing the 66-paper outdoor thermal comfort questionnaire collection.

## Open the application

Open [index.html](index.html) in Chrome, Edge, Firefox or Safari. All scripts, fonts, questionnaire data and semantic similarity scores are included locally.

You can also serve the application from the project root.

```bash
.venv/bin/python QS_full/QS_app/serve.py
```

Then visit <http://127.0.0.1:8765/QS_app/>. The server also makes the existing source images under `QS_full/sources/` available to the viewer. Keep `QS_app` inside `QS_full` so these relative source links resolve.

## Browse and review

- **Questionnaires** shows a searchable study list, study location, seasons, site counts and expandable fieldwork details. Select a study to inspect its questions and options.
- **All questions** searches across prompts, subitems, options, authors, titles and study places. Domain chips and filters narrow by country, extracted season, response format and review status.
- **Hover a question card** to see similar-question prevalence, same-wording paper counts, common response formats and frequent options. Keyboard focus on the question link also opens the statistics.
- **Select a question** to open its comparison page. The selected field is highlighted and pinned first. Every matching field includes its options, source study, location and season. Adjust the similarity slider or include other domains. Additional matches load with “Show 60 more”.
- **View source** opens the attached questionnaire image or extracted Word text. Multi-page and embedded-image instruments have a page selector. Images support zoom and opening in another tab.
- **Review question** records a source check or a correction note. Saved reviews appear in **My review**. Export/import JSON keeps a portable copy. The most recently saved record wins when importing the same field.

The `/` key focuses search. Escape dismisses dialogs and hover statistics. The layout adapts to mobile screens, where tapping the question opens its comparison and statistics.

## Statistical definitions

| Measure | Calculation |
| --- | --- |
| Similar-question prevalence | Distinct matched papers ÷ all 66 papers |
| Same-wording papers | Distinct papers with the same normalized prompt, subitem and primary domain |
| Response-format frequency | Distinct matched papers using a format and scale length ÷ distinct matched papers |
| Option frequency | Distinct matched papers using a normalized label ÷ matched papers with at least one labelled option |

The selected field participates in its comparison set. Repeated scene ratings count once per paper for prevalence. A paper can use several formats or options, so those rows can total above 100%. Search and display filters retain the complete collection as the prevalence denominator.

Case and punctuation normalization combines labels such as `Neutral` and `neutral.`. Semantically different or synonymous option labels retain their own counts. The app reports how often a label appears in the questionnaire designs. Participant response frequencies are unavailable.

## Semantic matching

The local `BAAI/bge-m3` model embeds question wording, subitem text and response labels into 1,024-dimensional vectors. The browser uses a precomputed cosine-similarity matrix with four-decimal precision. The default threshold is **0.86**, restricted to the selected question’s primary domain. The threshold is an exploratory design choice and can be changed from 0.65 to 0.99.

Matches are similarity candidates requiring conceptual review. Closely related constructs can overlap, including thermal sensation and thermal preference. Source extraction errors and shared response anchors can affect matches. Published wording may have been normalized during extraction. The source viewer exposes extraction status and evidence scope.

The full-set extraction remains an assistant-reviewed draft. Thirteen response fields have unresolved formats or incomplete alternatives. Source links can identify a candidate page within a multi-page instrument. Read the [full extraction diagnosis](../reports/workflow-report.md) for the underlying data limitations.

## Local reviews

Reviews use this browser’s local storage and include a field ID, status, note and update time. Browser profiles, private browsing and direct-file storage restrictions can affect persistence. Export reviews to keep a backup. Review changes are maintained in a separate browser record beside the source extraction. Use exported notes when updating the curated database.

## Rebuild and validate

Run from the project root.

```bash
.venv/bin/python QS_full/QS_app/scripts/build_app_data.py --device mps
node QS_full/QS_app/tests/test_analytics.cjs
.venv/bin/black --check QS_full/QS_app/scripts QS_full/QS_app/serve.py
.venv/bin/ruff check QS_full/QS_app/scripts QS_full/QS_app/serve.py
```

The build script reads `QS_full/exports/questionnaires.json`. The first build uses the cached local BGE-M3 model and writes `data/embeddings.npz`. Later builds reuse that cache when the embedding input hash matches. If questionnaire wording or options change, remove this generated cache and rebuild. Use `--device cpu` on systems with CPU inference. PyTorch execution on this Mac requires the host’s native execution permissions.

Browser testing uses Playwright and an installed Chrome executable. With the local server running, point `PLAYWRIGHT_MODULE` to an installed Playwright package and run the test.

```bash
PLAYWRIGHT_MODULE=/path/to/playwright node QS_full/QS_app/tests/browser_smoke.cjs
```

The recorded tests cover paper-level denominators, repeat-field deduplication, option frequencies, source references, hover interactions, thresholds, search, filters, review persistence, import/export, desktop/mobile layouts and direct-file operation. Screenshots and verification receipts are under [process](process/).

## Files

- `index.html`, `styles.css`, `app.js` implement the Material Design interface, navigation and review workflow.
- `analytics.js` implements the similarity neighborhoods and paper-level statistics.
- `data/catalogue.js` contains the 66-paper browser snapshot and Word-source text.
- `data/semantic-neighbors.js` contains the compact cosine-similarity matrix.
- `assets/` contains local Roboto typography and Material Symbols fonts from Google Fonts.
- `scripts/build_app_data.py` regenerates the browser data and semantic index.
- `serve.py` serves `QS_full` on the loopback interface.
- `tests/` contains calculation and browser regression checks.
- `process/` contains build receipts, validation, screenshots and execution records.

The interface uses Material Design 3 color roles, tonal surfaces, navigation, filter chips, rounded cards, dialogs, buttons and Material Symbols. The application runs with plain HTML, CSS and JavaScript.
