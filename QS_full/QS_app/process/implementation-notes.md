# Implementation and verification

## Data preparation

The application uses the existing full-set export, with 66 paper records, 1,458 atomic response fields and 5,398 options. Question IDs preserve the source database identifiers. Source images use relative links into the existing `QS_full/sources/` folder. Extracted Word text is embedded in the browser snapshot to support direct-file viewing.

The local cached BGE-M3 model generated 1,024-dimensional question embeddings. The input combines each prompt, subitem and response labels. Native PyTorch execution initially failed inside the sandbox. Host execution with the Mac’s MPS backend completed the embedding build. The resulting cache and full cosine matrix are included. The app performs browser-side similarity lookup with four-decimal scores.

The default threshold was set to 0.86 with same-domain matching after inspecting thermal-sensation neighborhoods. The chosen threshold supports exploratory review. The comparison controls allow broader or closer matching. Same-wording counts use normalized extracted prompts, subitems and primary domains.

## Interface decisions

The visual system follows Material Design 3 using a persistent navigation drawer, tonal surfaces, sage/forest color roles, rounded cards, filter chips, filled/outlined/tonal buttons, dialogs, local Roboto fonts and Material Symbols. The initial study is Lau and Choi’s paper, one of the user’s original examples.

The questionnaire view combines study context, source access and individual response fields. Hovering a question shows compact paper-level statistics. A separate comparison route highlights the selected question and includes options, source studies, locations and seasons. The layout adapts to desktop and mobile viewports.

Source checking uses an image viewer with page selection, zoom, extracted Word text and visible extraction statuses. Browser-local reviews support checked/correction statuses, notes and JSON import/export.

## Checks performed

- Calculation fixtures check distinct-paper prevalence, repeated-field deduplication, response-format counts, option-label normalization and cross-domain/threshold behavior.
- Full-data checks verify all 66 papers, 1,458 question records, diagonal self-similarity and existing source image references.
- Chrome interaction tests cover hovering, highlighting, similarity controls, source viewing, Word text in HTTP and direct-file modes, saved reviews across reloads, import/export, search, empty states, country filters and responsive layouts.
- Browser tests report zero JavaScript exceptions and zero HTTP errors.
- Python formatting, lint, JavaScript syntax checks and the existing four-test project suite pass.

The initial browser test exposed navigation timing and a duplicated reset-button selector in the test. The tests now wait for the rendered route and target the first matching reset control. All final browser interactions pass.

## Verification artifacts

`data-build.json` records model, source and embedding-input hashes. `browser-validation.json` records browser results. `validation.json` contains executable checks and decisions. Screenshots show desktop, mobile, hover statistics, comparison and source viewing. `actions.ndjson` is an append-only execution summary. `script-archive/` preserves content-addressed executed scripts and `inventory.json` lists artifact digests.

The statistical definitions and extraction limitations are documented in the app’s help dialog and README. Similarity scores identify candidates for human review. The underlying assistant extraction includes 13 incomplete response fields and unresolved study metadata. Browser-local notes depend on browser storage and can be exported.
