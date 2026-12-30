/* Print rendered Markdown HTML with a Chromium browser. */
const fs = require("node:fs");
const path = require("node:path");
const os = require("node:os");
const { pathToFileURL } = require("node:url");
let playwrightModule = process.env.PLAYWRIGHT_MODULE;
if (!playwrightModule) {
  try {
    playwrightModule = require.resolve("playwright");
  } catch (_) {
    playwrightModule = path.join(
      os.homedir(),
      ".cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright",
    );
  }
}
const { chromium } = require(playwrightModule);
const out = path.resolve(__dirname, "..");
(async () => {
  const browser = await chromium.launch({
    headless: true,
    executablePath:
      process.env.CHROME_PATH ||
      "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
  });
  try {
    const page = await browser.newPage();
    await page.goto(pathToFileURL(path.join(out, "questionnaire.html")).href);
    await page.emulateMedia({ media: "print" });
    await page.evaluate(() => document.fonts.ready);
    const layout = await page.locator(".sheet").evaluateAll((sheets) =>
      sheets.map((sheet) => {
        const content = sheet.querySelector(".sheet-content");
        const footer = sheet.querySelector("footer");
        return {
          sheet_height: sheet.getBoundingClientRect().height,
          content_height: content.getBoundingClientRect().height,
          footer_top:
            footer.getBoundingClientRect().top -
            sheet.getBoundingClientRect().top,
          content_bottom:
            content.getBoundingClientRect().bottom -
            sheet.getBoundingClientRect().top,
        };
      }),
    );
    if (
      layout.length !== 2 ||
      layout.some((p) => p.content_bottom > p.footer_top - 4)
    )
      throw new Error(
        "Questionnaire content overlaps the A4 footer. " +
          JSON.stringify(layout),
      );
    await page.pdf({
      path: path.join(out, "questionnaire.pdf"),
      format: "A4",
      preferCSSPageSize: true,
      printBackground: true,
      displayHeaderFooter: false,
    });
    fs.writeFileSync(
      path.join(out, "process/print-layout.json"),
      JSON.stringify(
        { pages: 2, layout, engine: "Chromium", format: "A4 portrait" },
        null,
        2,
      ) + "\n",
    );
    console.log(
      JSON.stringify({ output: path.join(out, "questionnaire.pdf"), layout }),
    );
  } finally {
    await browser.close();
  }
})().catch((error) => {
  console.error(error);
  process.exit(1);
});
