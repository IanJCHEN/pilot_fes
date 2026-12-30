/* Paper-level statistics and transparent embedding-neighborhood calculations. */
(function (root) {
  "use strict";
  function normalize(value) {
    return (value || "")
      .normalize("NFKC")
      .toLocaleLowerCase()
      .replace(/[^\p{L}\p{N}]+/gu, " ")
      .trim();
  }
  function createAnalytics(data, semantic) {
    const papers = new Map(data.papers.map((p) => [p.id, p]));
    const questions = new Map(data.questions.map((q) => [q.question_id, q]));
    const raw =
      typeof atob === "function"
        ? atob(semantic.matrix)
        : Buffer.from(semantic.matrix, "base64").toString("binary");
    const bytes = Uint8Array.from(raw, (c) => c.charCodeAt(0));
    const view = new DataView(bytes.buffer);
    const cache = new Map();
    function score(a, b) {
      return (
        view.getUint16((a.index * semantic.size + b.index) * 2, true) /
        semantic.score_scale
      );
    }
    function neighbors(
      id,
      threshold = semantic.default_threshold ?? 0.86,
      sameDomain = true,
    ) {
      const selected = questions.get(id);
      if (!selected) return [];
      return data.questions
        .filter(
          (q) =>
            (!sameDomain || q.primary_category === selected.primary_category) &&
            score(selected, q) >= threshold,
        )
        .map((question) => ({ question, score: score(selected, question) }))
        .sort(
          (a, b) =>
            Number(b.question.question_id === id) -
              Number(a.question.question_id === id) ||
            b.score - a.score ||
            a.question.index - b.question.index,
        );
    }
    function distribution(items, keyFunction) {
      const groups = new Map();
      for (const q of items) {
        const key = keyFunction(q);
        if (!groups.has(key))
          groups.set(key, { label: key, papers: new Set(), fields: 0 });
        const group = groups.get(key);
        group.papers.add(q.paper_id);
        group.fields++;
      }
      return [...groups.values()]
        .map((g) => ({
          label: g.label,
          papers: g.papers.size,
          fields: g.fields,
        }))
        .sort(
          (a, b) =>
            b.papers - a.papers ||
            b.fields - a.fields ||
            a.label.localeCompare(b.label),
        );
    }
    function stats(
      id,
      threshold = semantic.default_threshold ?? 0.86,
      sameDomain = true,
    ) {
      const cacheKey = `${id}|${threshold}|${sameDomain}`;
      if (cache.has(cacheKey)) return cache.get(cacheKey);
      const selected = questions.get(id);
      if (!selected) return null;
      const matches = neighbors(id, threshold, sameDomain);
      const items = matches.map((m) => m.question);
      const paperIds = new Set(items.map((q) => q.paper_id));
      const exact = data.questions.filter(
        (q) => q.exact_key === selected.exact_key,
      );
      const alternatives = new Map();
      const optionPapers = new Set();
      for (const q of items) {
        if (q.options.some((o) => o.label)) optionPapers.add(q.paper_id);
        for (const o of q.options) {
          if (!o.label) continue;
          const key = normalize(o.label);
          if (!alternatives.has(key))
            alternatives.set(key, {
              label: o.label,
              papers: new Set(),
              occurrences: 0,
            });
          alternatives.get(key).papers.add(q.paper_id);
          alternatives.get(key).occurrences++;
        }
      }
      const result = {
        matches,
        papers: paperIds.size,
        fields: items.length,
        prevalence: (paperIds.size / papers.size) * 100,
        exactPapers: new Set(exact.map((q) => q.paper_id)).size,
        exactFields: exact.length,
        optionPaperCount: optionPapers.size,
        types: distribution(
          items,
          (q) =>
            q.response_type +
            (q.scale_points ? ` · ${q.scale_points} points` : ""),
        ),
        categories: distribution(items, (q) => q.primary_category),
        options: [...alternatives.values()]
          .map((o) => ({
            label: o.label,
            papers: o.papers.size,
            occurrences: o.occurrences,
          }))
          .sort(
            (a, b) =>
              b.papers - a.papers ||
              b.occurrences - a.occurrences ||
              a.label.localeCompare(b.label),
          ),
      };
      cache.set(cacheKey, result);
      return result;
    }
    return { papers, questions, score, neighbors, stats };
  }
  root.QSAnalytics = { normalize, createAnalytics };
  if (typeof module !== "undefined") module.exports = root.QSAnalytics;
})(typeof window !== "undefined" ? window : globalThis);
