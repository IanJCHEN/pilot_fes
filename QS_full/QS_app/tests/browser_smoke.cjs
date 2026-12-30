/* Full UI smoke test. Run with PLAYWRIGHT_MODULE pointing to an installation. */
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || "playwright");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const app = path.resolve(__dirname, "..");
const base = process.env.QS_APP_URL || "http://127.0.0.1:8765/QS_app/";
(async () => {
  const browser = await chromium.launch({
    executablePath:
      "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    headless: true,
  });
  const page = await browser.newPage({
    viewport: { width: 1512, height: 1100 },
    deviceScaleFactor: 1,
  });
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  const responses = [];
  page.on("response", (r) => {
    if (r.status() >= 400) responses.push({ url: r.url(), status: r.status() });
  });
  await page.goto(base);
  await page.waitForSelector(".question-card");
  await page.evaluate(() => document.fonts.ready);
  assert.equal(await page.locator(".paper-button").count(), 66);
  assert(
    await page
      .locator(".study-hero")
      .innerText()
      .then((t) => t.includes("Lau")),
  );
  await page.screenshot({
    path: path.join(app, "process/library-desktop.png"),
    fullPage: false,
  });
  const question = page.locator('[data-hover-question="DLMGBCJP-5"]');
  await question.scrollIntoViewIfNeeded();
  await question.hover();
  await page.waitForSelector("#hover-card:not([hidden])");
  assert((await page.locator("#hover-card").innerText()).includes("66 papers"));
  await page.screenshot({
    path: path.join(app, "process/question-hover.png"),
    fullPage: false,
  });
  await question.click();
  await page.waitForSelector(".selected-question");
  await page.locator("#same-domain").uncheck();
  assert.equal(await page.locator("#same-domain").isChecked(), false);
  await page.locator("#same-domain").check();
  assert.equal(await page.locator(".selected-question").count(), 1);
  assert(
    (await page.locator(".selected-question").innerText()).includes("Lau"),
  );
  const before = await page
    .locator(".comparison-results .question-card")
    .count();
  await page.locator("#threshold").fill("0.95");
  await page.locator("#threshold").dispatchEvent("change");
  const after = await page
    .locator(".comparison-results .question-card")
    .count();
  assert(after < before);
  await page.locator("#threshold").fill("0.86");
  await page.locator("#threshold").dispatchEvent("change");
  await page.screenshot({
    path: path.join(app, "process/comparison-desktop.png"),
    fullPage: false,
  });
  await page.locator(".selected-question [data-question-source]").click();
  await page.waitForSelector("#source-dialog[open] img");
  assert(
    await page
      .locator("#source-dialog img")
      .evaluate((img) => img.complete && img.naturalWidth > 0),
  );
  await page.screenshot({
    path: path.join(app, "process/source-viewer.png"),
    fullPage: false,
  });
  await page.locator("#source-dialog [data-close]").click();
  await page.locator(".selected-question [data-review]").click();
  await page.locator("#review-status").selectOption("checked");
  await page.locator("#review-notes").fill("Smoke test source check");
  await page.locator('#review-form button[type="submit"]').click();
  await page.reload();
  await page.waitForSelector(".selected-question .review-checked");
  await page.locator('[data-nav="reviews"]').click();
  await page.waitForSelector(".note-snippet");
  assert(
    (await page.locator("#main").innerText()).includes(
      "Smoke test source check",
    ),
  );
  const downloadPromise = page.waitForEvent("download");
  await page.locator("#export-button").click();
  const download = await downloadPromise;
  const exportFile = path.join(app, "process/test-review-export.json");
  await download.saveAs(exportFile);
  assert(
    JSON.parse(fs.readFileSync(exportFile)).reviews["DLMGBCJP-5"].status ===
      "checked",
  );
  await page.locator("#review-import").setInputFiles(exportFile);
  await page.locator('[data-nav="questions"]').click();
  await page.waitForFunction(() => window.QS_APP.route.page === "questions");
  await page.locator("#search").fill("thermal sensation");
  await page.waitForTimeout(300);
  assert((await page.locator(".question-card").count()) > 10);
  await page.locator("#search").fill("thiszzqueryhasnoresults");
  await page.waitForTimeout(300);
  assert.equal(await page.locator(".empty-state").count(), 1);
  await page.locator('[data-action="clear-filters"]').first().click();
  await page.locator('[data-action="filters"]').click();
  await page.locator("#country-filter").selectOption("Portugal");
  await page.locator('#filter-form button[type="submit"]').click();
  assert((await page.locator(".question-card").count()) > 0);
  assert(
    await page
      .locator(".question-card")
      .evaluateAll((cards) =>
        cards.every((c) =>
          window.QS_APP.engine.papers
            .get(
              window.QS_APP.engine.questions.get(c.dataset.question).paper_id,
            )
            .study.countries.includes("Portugal"),
        ),
      ),
  );
  await page.locator('[data-action="clear-filters"]').first().click();
  await page.locator('[data-nav="library"]').click();
  await page.waitForSelector(".paper-panel");
  await page.locator('[data-paper="WJIG5IUR"]').click();
  await page.locator("[data-source-paper]").click();
  await page.waitForSelector("#source-dialog[open]");
  assert((await page.locator(".source-page-button").count()) > 0);
  await page.getByRole("button", { name: "Word text", exact: true }).click();
  await page.waitForSelector("#word-source:not([hidden])");
  assert((await page.locator("#word-source").innerText()).length > 100);
  await page.locator("#source-dialog [data-close]").click();
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto(base);
  await page.waitForSelector(".question-card");
  assert(
    await page.evaluate(
      () => document.documentElement.scrollWidth <= innerWidth,
    ),
  );
  await page.screenshot({
    path: path.join(app, "process/library-mobile.png"),
    fullPage: false,
  });
  await page.locator("#menu-button").click();
  await page.locator('[data-nav="questions"]').click();
  assert(
    (await page.locator("#main h1").innerText()).includes("All questions"),
  );
  await page.locator(".question-link").first().click();
  await page.waitForSelector(".selected-question");
  assert(
    await page.evaluate(
      () => document.documentElement.scrollWidth <= innerWidth,
    ),
  );
  await page.screenshot({
    path: path.join(app, "process/comparison-mobile.png"),
    fullPage: false,
  });
  await page.goto("file://" + path.join(app, "index.html"));
  await page.waitForSelector(".question-card");
  assert.equal(await page.locator(".paper-button").count(), 66);
  await page.locator(".question-link").first().click();
  await page.waitForSelector(".selected-question");
  await page.goto("file://" + path.join(app, "index.html") + "#paper/WJIG5IUR");
  await page.waitForSelector('[data-source-paper="WJIG5IUR"]');
  await page.locator("[data-source-paper]").click();
  await page.getByRole("button", { name: "Word text", exact: true }).click();
  await page.waitForSelector("#word-source:not([hidden])");
  assert((await page.locator("#word-source").innerText()).length > 100);
  assert.equal(errors.length, 0, errors.join("\n"));
  assert.equal(responses.length, 0, JSON.stringify(responses));
  const receipt = {
    passed: true,
    desktop: true,
    mobile: true,
    direct_file_mode: true,
    hover_statistics: true,
    similarity_slider: true,
    source_viewer: true,
    review_persistence: true,
    review_export_import: true,
    search_filters: true,
    browser_errors: errors,
    http_errors: responses,
  };
  fs.writeFileSync(
    path.join(app, "process/browser-validation.json"),
    JSON.stringify(receipt, null, 2) + "\n",
  );
  fs.unlinkSync(exportFile);
  console.log(JSON.stringify(receipt));
  await browser.close();
})().catch((error) => {
  console.error(error);
  process.exit(1);
});
