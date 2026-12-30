/* Regression tests for paper denominators, repeated fields and option use. */
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const { createAnalytics } = require("../analytics.js");
const fixture = {
  papers: [{ id: "p1" }, { id: "p2" }, { id: "p3" }],
  questions: [
    {
      question_id: "q1",
      paper_id: "p1",
      index: 0,
      exact_key: "same",
      primary_category: "thermal",
      response_type: "ordinal_scale",
      scale_points: 3,
      options: [{ label: "Neutral" }, { label: "Warm" }],
    },
    {
      question_id: "q2",
      paper_id: "p1",
      index: 1,
      exact_key: "same",
      primary_category: "thermal",
      response_type: "binary",
      options: [{ label: "Neutral" }],
    },
    {
      question_id: "q3",
      paper_id: "p2",
      index: 2,
      exact_key: "other",
      primary_category: "thermal",
      response_type: "ordinal_scale",
      scale_points: 3,
      options: [{ label: "neutral." }, { label: "Cold" }],
    },
    {
      question_id: "q4",
      paper_id: "p3",
      index: 3,
      exact_key: "four",
      primary_category: "environmental",
      response_type: "open_text",
      options: [],
    },
  ],
};
const matrix = [
  [10000, 9500, 9000, 9000],
  [9500, 10000, 9000, 9000],
  [9000, 9000, 10000, 9000],
  [9000, 9000, 9000, 10000],
];
const bytes = Buffer.alloc(32);
matrix.flat().forEach((score, i) => bytes.writeUInt16LE(score, i * 2));
const engine = createAnalytics(fixture, {
  matrix: bytes.toString("base64"),
  size: 4,
  score_scale: 10000,
});
const stats = engine.stats("q1", 0.86, true);
assert.equal(stats.papers, 2);
assert.equal(stats.fields, 3);
assert(Math.abs(stats.prevalence - 200 / 3) < 1e-10);
assert.equal(stats.exactPapers, 1);
assert.equal(stats.options[0].papers, 2);
assert.equal(stats.options[0].occurrences, 3);
assert.equal(stats.optionPaperCount, 2);
assert.equal(stats.types.find((t) => t.label === "binary").papers, 1);
assert.equal(engine.stats("q1", 0.96, true).papers, 1);
assert.equal(engine.stats("q1", 0.86, false).papers, 3);
assert.equal(stats.matches[0].question.question_id, "q1");
assert.deepEqual(engine.neighbors("missing"), []);

const app = path.resolve(__dirname, "..");
const context = { window: {}, atob };
vm.createContext(context);
for (const file of ["data/catalogue.js", "data/semantic-neighbors.js"])
  vm.runInContext(fs.readFileSync(path.join(app, file), "utf8"), context);
const real = createAnalytics(
  context.window.QS_DATA,
  context.window.QS_SEMANTIC,
);
assert.equal(real.papers.size, 66);
assert.equal(real.questions.size, 1458);
for (const q of context.window.QS_DATA.questions) {
  assert.equal(real.score(q, q), 1);
  assert(real.papers.has(q.paper_id));
  const p = real.papers.get(q.paper_id);
  for (const e of p.evidence) {
    if (e.image_url) assert(fs.existsSync(path.resolve(app, e.image_url)));
  }
}
for (const id of ["XD6VK9K3-3", "DLMGBCJP-5", "NTXF2JYZ-thermal_sensation"]) {
  const result = real.stats(id, 0.86, true);
  assert(result.papers <= 66 && result.papers > 20);
  assert.equal(result.matches[0].question.question_id, id);
  assert.equal(
    result.papers,
    new Set(result.matches.map((m) => m.question.paper_id)).size,
  );
  assert(result.options.every((o) => o.papers <= result.optionPaperCount));
}
console.log(
  JSON.stringify({
    fixture_assertions: "passed",
    real_papers: real.papers.size,
    real_fields: real.questions.size,
    evidence_links: "passed",
  }),
);
