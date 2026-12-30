# Bilingual outdoor thermal comfort questionnaire

- [Questionnaire PDF](questionnaire.pdf) contains **two A4 pages**.
- [Questionnaire Markdown](questionnaire.md) is the editable content source.
- [Printable HTML](questionnaire.html) previews the same two-page layout.
- [Print stylesheet](print.css) controls A4 layout, typography, response grids and page breaks.
- `assets/` contains the two supplied logos, displayed at the top right of the first page. The title appears on page one for double-sided printing on one sheet.
- [Drafting notes](drafting-notes.md) document sources, Cantonese translation and choices made when resolving ambiguous requirements.

## Rebuild the PDF

From the project root, run the following command.

```bash
.venv/bin/python QS_261230/scripts/build_questionnaire.py
```

The build converts Markdown to HTML with the installed `markdown-it-py`, prints with local Chrome through Playwright, then validates the PDF with PyMuPDF. The local Codex runtime’s Playwright installation is discovered automatically. On another machine, install Playwright and set `PLAYWRIGHT_MODULE` if it is outside Node’s module path. Set `CHROME_PATH` to use another Chrome executable.

You can also open `questionnaire.html` in Chrome and print to A4 with browser headers and footers disabled. The scripted build records its layout checks in `process/print-layout.json` and PDF checks in `process/validation.json`.

## Edit the Markdown

`<!-- page-break -->` starts the second A4 page. Keep one such marker for this questionnaire. The marker `<!-- choices:4 -->` lays out the following Markdown option list in four columns. Supported counts are two to seven. Each `###` question heading starts a block that stays together when printed. The standard Markdown table renders the five-point rating matrix.

The build checks for overflow and fails when content would overlap the footer. Adjust wording or `print.css` and rerun after substantive edits. Page previews are saved under `process/questionnaire-page-1.png` and `process/questionnaire-page-2.png`.

The Cantonese wording is an assistant-authored draft. The source and interpretive decisions, including visit-frequency boundaries, the refreshed item and “put on more clothing”, are recorded in the drafting notes.
