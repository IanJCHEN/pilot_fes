"""Render the bilingual questionnaire Markdown as fixed-page A4 HTML.

Input questionnaire.md and print.css. Output questionnaire.html. A page-break
comment starts a new A4 sheet, and choices:N lays out the next Markdown list.
Numbered question blocks stay together. The page renderer validates these markers.
"""

import argparse
import html
import re
from pathlib import Path

from markdown_it import MarkdownIt

OUT = Path(__file__).resolve().parents[1]


def page_html(source, number):
    parser = MarkdownIt("commonmark", {"html": True}).enable("table")
    tokens = parser.parse(source)
    result = []
    article_open = False
    clothing_open = False
    columns = None
    index = 0
    while index < len(tokens):
        token = tokens[index]
        if number == 1 and token.type == "heading_open" and token.tag == "h1":
            result.append(
                '<header class="questionnaire-header"><div class="header-logos">'
                '<img src="assets/cuhk-crest.png" alt="The Chinese University of Hong Kong crest">'
                '<img src="assets/architecture-logo.png" alt="CUHK Architecture logo">'
                "</div>"
            )
        if token.type == "html_block" and re.fullmatch(
            r"\s*<!-- choices:([2-7]) -->\s*", token.content
        ):
            columns = int(re.search(r"choices:(\d+)", token.content)[1])
            index += 1
            continue
        if token.type == "heading_open" and token.tag in ("h1", "h2", "h3"):
            if article_open:
                result.append("</section>")
                article_open = False
            if token.tag in ("h1", "h2") and clothing_open:
                result.append("</div>")
                clothing_open = False
            if token.tag == "h2" and tokens[index + 1].content.startswith(
                "Clothing checklist"
            ):
                result.append('<div class="clothing">')
                clothing_open = True
            if token.tag == "h3":
                result.append('<section class="question">')
                article_open = True
        if token.type == "bullet_list_open":
            if columns is None:
                raise ValueError("Every choice list needs a choices:N marker")
            token.attrSet("class", f"choices choices-{columns}")
            columns = None
        result.append(parser.renderer.render([token], parser.options, {}))
        if number == 1 and token.type == "heading_close" and token.tag == "h1":
            result.append("</header>")
        index += 1
    if article_open:
        result.append("</section>")
    if clothing_open:
        result.append("</div>")
    if columns is not None:
        raise ValueError("Unused choice-layout marker")
    return (
        '<article class="sheet"><div class="sheet-content">'
        + "".join(result)
        + f'</div><footer class="sheet-footer"><span>QS_261230 · English / 廣東話</span><span>{number} / 2</span></footer></article>'
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=OUT / "questionnaire.md")
    parser.add_argument("--output", type=Path, default=OUT / "questionnaire.html")
    args = parser.parse_args()
    source = args.input.read_text()
    pages = source.split("<!-- page-break -->")
    if len(pages) != 2:
        raise ValueError("The questionnaire must have exactly two page sections")
    body = "".join(page_html(page, i) for i, page in enumerate(pages, 1))
    document = (
        '<!doctype html><html lang="en-HK"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Outdoor Thermal Comfort Questionnaire / 戶外熱舒適問卷</title><style>'
        + (OUT / "print.css").read_text()
        + "</style></head><body>"
        + body
        + "</body></html>"
    )
    args.output.write_text(document)
    print(f"Rendered {len(pages)} A4 sheet sections to {html.escape(str(args.output))}")


if __name__ == "__main__":
    main()
