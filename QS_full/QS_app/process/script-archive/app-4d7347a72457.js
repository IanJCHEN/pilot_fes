/* Questionnaire Atlas. Static, offline-first browser application. */
(function () {
  "use strict";
  const $ = (selector) => document.querySelector(selector);
  const data = window.QS_DATA;
  const semantic = window.QS_SEMANTIC;
  if (!data || !semantic) {
    $("#main").innerHTML =
      '<div class="empty-state"><h1>The library data could not be loaded</h1><p>Keep index.html beside the data folder and reload this page.</p></div>';
    return;
  }
  const engine = QSAnalytics.createAnalytics(data, semantic);
  const domains = {
    thermal: { color: "#b57640" },
    environmental: { color: "#48846b" },
    personal: { color: "#6c81a7" },
    behavioural: { color: "#9773a5" },
    psychological: { color: "#b57d8c" },
    health: { color: "#aa6d61" },
    social: { color: "#699d9b" },
    administrative: { color: "#8b9389" },
  };
  const labels = {
    ordinal_scale: "Ordinal scale",
    likert_scale: "Likert scale",
    graphic_rating_scale: "Graphic rating",
    binary: "Binary",
    single_choice: "Single choice",
    multiple_choice: "Multiple choice",
    categorical_choice_unspecified: "Choice · selection count unspecified",
    open_text: "Open text",
    open_numeric: "Numeric entry",
    response_format_unresolved: "Format unresolved",
    time_interval: "Time interval",
    ranking: "Ranking",
    date: "Date",
    time: "Time",
  };
  const reviewKey = "qs-atlas-reviews-v1";
  let storageAvailable = true;
  let reviews = {};
  try {
    reviews = validateReviews(
      JSON.parse(localStorage.getItem(reviewKey) || "{}"),
    );
  } catch (_) {
    storageAvailable = false;
  }
  const state = {
    search: "",
    domain: "all",
    country: "all",
    season: "all",
    format: "all",
    review: "all",
    sort: "citation",
    selectedPaper: "DLMGBCJP",
    limit: 60,
    threshold: semantic.default_threshold,
    sameDomain: true,
    compareSort: "similarity",
  };
  let route = { page: "library" };
  let hoverTimer, toastTimer, activeReviewId, sourceState;
  let searchTimer;
  const icon = (name) => `<span class="mi" aria-hidden="true">${name}</span>`;
  const escape = (value) =>
    String(value ?? "").replace(
      /[&<>"']/g,
      (c) =>
        ({
          "&": "&amp;",
          "<": "&lt;",
          ">": "&gt;",
          '"': "&quot;",
          "'": "&#39;",
        })[c],
    );
  const titleCase = (text) => text.charAt(0).toUpperCase() + text.slice(1);
  const percent = (n, denominator) =>
    denominator ? `${((100 * n) / denominator).toFixed(1)}%` : "0.0%";
  const domainLabel = (name) =>
    `<span class="domain-label" style="--domain-color:${domains[name]?.color || "#627267"}"><span class="domain-dot"></span>${escape(titleCase(name))}</span>`;
  const formatLabel = (q) =>
    (labels[q.response_type] || q.response_type) +
    (q.scale_points ? ` · ${q.scale_points} points` : "");
  const reviewStatus = (id) => reviews[id]?.status || "unreviewed";
  const incomplete = (q) =>
    ["unresolved", "partial_source_display"].includes(q.options_status);
  function highlighted(text) {
    text = String(text ?? "");
    const query = state.search.trim();
    if (!query) return escape(text);
    const index = text.toLocaleLowerCase().indexOf(query.toLocaleLowerCase());
    return index < 0
      ? escape(text)
      : escape(text.slice(0, index)) +
          "<mark>" +
          escape(text.slice(index, index + query.length)) +
          "</mark>" +
          escape(text.slice(index + query.length));
  }
  function validateReviews(value) {
    if (!value || typeof value !== "object" || Array.isArray(value))
      throw new Error("Invalid reviews");
    const clean = {};
    for (const [id, review] of Object.entries(value)) {
      if (!engine.questions.has(id)) continue;
      if (
        !review ||
        !["unreviewed", "checked", "flagged"].includes(review.status) ||
        typeof review.notes !== "string"
      )
        throw new Error("Invalid review record");
      const updated =
        typeof review.updated_at === "string"
          ? new Date(review.updated_at)
          : new Date();
      if (!Number.isFinite(updated.getTime()))
        throw new Error("Invalid review timestamp");
      clean[id] = {
        status: review.status,
        notes: review.notes.slice(0, 20000),
        updated_at: updated.toISOString(),
      };
    }
    return clean;
  }
  const paperSearch = new Map(
    data.papers.map((p) => [
      p.id,
      QSAnalytics.normalize(
        [
          p.title,
          p.authors,
          p.citation,
          p.id,
          p.doi,
          p.study.cities,
          p.study.countries,
          p.study.seasons,
          ...p.study.sites,
        ].join(" "),
      ),
    ]),
  );
  const questionSearch = new Map(
    data.questions.map((q) => [
      q.question_id,
      QSAnalytics.normalize(
        [
          q.text_transcribed,
          q.subitem_label,
          q.primary_category,
          formatLabel(q),
          ...q.options.map((o) => o.label),
        ].join(" "),
      ),
    ]),
  );
  function matchesQuestion(q, includeSearch = true) {
    const paper = engine.papers.get(q.paper_id);
    if (state.domain !== "all" && q.primary_category !== state.domain)
      return false;
    if (
      state.country !== "all" &&
      !paper.study.countries
        ?.split(";")
        .map((s) => s.trim())
        .includes(state.country)
    )
      return false;
    if (
      state.season !== "all" &&
      !(paper.study.seasons || "").toLocaleLowerCase().includes(state.season)
    )
      return false;
    if (state.format !== "all" && q.response_type !== state.format)
      return false;
    if (state.review === "incomplete" && !incomplete(q)) return false;
    if (
      !["all", "incomplete"].includes(state.review) &&
      reviewStatus(q.question_id) !== state.review
    )
      return false;
    if (route.page === "reviews" && !reviews[q.question_id]) return false;
    const terms = QSAnalytics.normalize(state.search)
      .split(" ")
      .filter(Boolean);
    if (includeSearch && terms.length) {
      const haystack =
        paperSearch.get(q.paper_id) + " " + questionSearch.get(q.question_id);
      if (!terms.every((term) => haystack.includes(term))) return false;
    }
    return true;
  }
  function activeFilterCount() {
    return ["country", "season", "format", "review"].filter(
      (k) => state[k] !== "all",
    ).length;
  }
  function sortPapers(papers) {
    return [...papers].sort((a, b) =>
      state.sort === "year"
        ? Number(b.year) - Number(a.year) ||
          a.citation.localeCompare(b.citation)
        : state.sort === "questions"
          ? b.question_ids.length - a.question_ids.length
          : a.citation.localeCompare(b.citation),
    );
  }
  function navigate(hash) {
    if (location.hash === hash) render();
    else location.hash = hash;
  }
  function parseRoute() {
    const raw = location.hash.slice(1) || "library";
    const [page, id] = raw.split("/");
    if (page === "question") {
      let questionId = id || "";
      try {
        questionId = decodeURIComponent(questionId);
      } catch (_) {
        questionId = "";
      }
      route = { page: "question", id: questionId };
    } else if (page === "paper") {
      Object.assign(state, {
        search: "",
        domain: "all",
        country: "all",
        season: "all",
        format: "all",
        review: "all",
      });
      $("#search").value = "";
      if (engine.papers.has(id)) state.selectedPaper = id;
      route = { page: "library" };
    } else
      route = {
        page: ["library", "questions", "reviews"].includes(page)
          ? page
          : "library",
      };
    state.limit = 60;
    hideHover();
    $("#navigation").classList.remove("open");
    render();
    window.scrollTo(0, 0);
  }
  function updateNavigation() {
    document.querySelectorAll("[data-nav]").forEach((a) => {
      const active =
        a.dataset.nav === route.page ||
        (route.page === "question" && a.dataset.nav === "questions");
      a.classList.toggle("active", active);
      if (active) a.setAttribute("aria-current", "page");
      else a.removeAttribute("aria-current");
    });
    $("#review-count").textContent = Object.keys(reviews).length;
    $("#domain-navigation").innerHTML = Object.keys(domains)
      .map(
        (name) =>
          `<button class="nav-item domain-item ${state.domain === name ? "active" : ""}" data-domain="${name}" style="--domain-color:${domains[name].color}"><span class="domain-dot"></span>${titleCase(name)}<span class="nav-count">${data.questions.filter((q) => q.primary_category === name).length}</span></button>`,
      )
      .join("");
  }
  function overview() {
    const options = data.questions.reduce(
      (sum, q) => sum + q.options.length,
      0,
    );
    const countries = new Set(
      data.papers.flatMap((p) =>
        p.study.countries.split(";").map((s) => s.trim()),
      ),
    ).size;
    return `<section class="overview-strip" aria-label="Library overview">${[
      ["library_books", "66", "Questionnaires"],
      [
        "format_list_bulleted",
        data.questions.length.toLocaleString(),
        "Question fields",
      ],
      ["checklist", options.toLocaleString(), "Response options"],
      ["public", countries, "Countries"],
    ]
      .map(
        ([symbol, count, label]) =>
          `<div class="overview-stat"><span class="stat-symbol">${icon(symbol)}</span><div><strong>${count}</strong><span class="label">${label}</span></div></div>`,
      )
      .join("")}</section>`;
  }
  function filtersButton() {
    return `<button class="button outlined" data-action="filters">${icon("tune")}Filters${activeFilterCount() ? ` (${activeFilterCount()})` : ""}</button>`;
  }
  function pageTop(title, subtitle, eyebrow = "OUTDOOR THERMAL COMFORT") {
    return `<div class="page-top"><div><div class="eyebrow">${eyebrow}</div><h1>${title}</h1><p>${subtitle}</p></div><div class="page-actions">${filtersButton()}</div></div>`;
  }
  function empty(
    title = "No matching questions",
    description = "Try another search or reset your filters.",
  ) {
    return `<div class="empty-state">${icon("search_off")}<h2>${title}</h2><p>${description}</p><button class="button tonal" data-action="clear-filters">Reset search & filters</button></div>`;
  }
  function filterSummary() {
    if (!state.search && state.domain === "all" && !activeFilterCount())
      return "";
    const parts = [
      state.search ? `“${state.search}”` : "",
      state.domain !== "all" ? titleCase(state.domain) : "",
      ...["country", "season", "format", "review"]
        .filter((k) => state[k] !== "all")
        .map((k) => labels[state[k]] || titleCase(state[k])),
    ].filter(Boolean);
    return `<div class="filtered-label">${escape(parts.join(" · "))}<button class="button text" data-action="clear-filters">Clear</button></div>`;
  }
  function domainChips(questions) {
    const counts = {};
    for (const q of questions)
      counts[q.primary_category] = (counts[q.primary_category] || 0) + 1;
    return `<div class="domain-chips" role="group" aria-label="Question domain"><button class="chip ${state.domain === "all" ? "active" : ""}" data-domain="all">All domains<strong>${questions.length}</strong></button>${Object.keys(
      domains,
    )
      .filter((d) => counts[d])
      .map(
        (d) =>
          `<button class="chip ${state.domain === d ? "active" : ""}" data-domain="${d}" style="--domain-color:${domains[d].color}"><span class="domain-dot"></span>${titleCase(d)}<strong>${counts[d]}</strong></button>`,
      )
      .join("")}</div>`;
  }
  function paperPanel(papers) {
    return `<aside class="paper-panel" aria-label="Questionnaires"><div class="panel-heading"><h2>Studies</h2><span class="result-count">${papers.length} results</span></div><div class="panel-controls"><select class="select-compact" id="paper-sort" aria-label="Sort studies"><option value="citation" ${state.sort === "citation" ? "selected" : ""}>Author · A to Z</option><option value="year" ${state.sort === "year" ? "selected" : ""}>Publication · newest first</option><option value="questions" ${state.sort === "questions" ? "selected" : ""}>Question count · highest first</option></select></div><div class="paper-list">${
      sortPapers(papers)
        .map(
          (p) =>
            `<button class="paper-button ${state.selectedPaper === p.id ? "selected" : ""}" data-paper="${p.id}" aria-pressed="${state.selectedPaper === p.id}"><div class="paper-citation"><span>${highlighted(p.citation)}</span>${state.selectedPaper === p.id ? icon("arrow_forward") : ""}</div><div class="paper-title">${highlighted(p.title)}</div><div class="paper-meta"><span>${icon("location_on")}${highlighted(p.study.cities || "Location unresolved")}</span><span>${p.question_ids.length} questions</span></div></button>`,
        )
        .join("") ||
      '<p class="supporting-text" style="padding:16px">No studies match these filters.</p>'
    }</div></aside>`;
  }
  function studyHero(paper) {
    const s = paper.study;
    return `<section class="study-hero" aria-label="Selected study"><div class="hero-top"><span class="study-citation">${escape(paper.citation)}</span><span class="paper-id">${paper.id}</span></div><h2>${highlighted(paper.title)}</h2><div class="hero-meta"><span class="meta-item">${icon("location_on")}${highlighted(s.cities || "Location unresolved")}, ${escape(s.countries)}</span><span class="meta-item">${icon("partly_cloudy_day")}${escape(s.seasons || "Season unresolved")}</span><span class="meta-item">${icon("pin_drop")}${s.site_count ?? "Unknown"} ${escape(s.site_count_unit || "sites")}</span></div><div class="hero-actions"><button class="button filled" data-source-paper="${paper.id}">${icon("description")}View source questionnaire</button><span class="source-quality">${icon("info")}Assistant extraction · verify with source</span></div><button class="context-toggle" data-action="context" aria-expanded="false">Study context & fieldwork ${icon("expand_more")}</button><div class="study-context" id="study-context" hidden><dl><dt>Fieldwork</dt><dd>${escape(s.fieldwork_dates_as_reported || "Calendar dates unresolved")}</dd><dt>Daily schedule</dt><dd>${escape(s.daily_time_windows_as_reported || "Daily schedule unresolved")}</dd><dt>Sites</dt><dd>${s.sites.map(escape).join("<br>")}</dd><dt>Design</dt><dd>${escape(s.study_design)}</dd><dt>Source</dt><dd>${escape(s.source_attachment_key)} · PDF ${s.evidence_pages.map(escape).join(", ")}</dd>${s.notes ? `<dt>Study notes</dt><dd>${escape(s.notes)}</dd>` : ""}<dt>Publication</dt><dd>${escape(paper.journal || "")} · ${escape(paper.year || "")}${paper.doi ? ` · <a href="https://doi.org/${encodeURIComponent(paper.doi)}" target="_blank" rel="noopener">DOI ${icon("open_in_new")}</a>` : ""}</dd></dl>${paper.issues.length ? `<details><summary>${paper.issues.length} source and extraction notes</summary><ul>${paper.issues.map((issue) => `<li>${escape(issue)}</li>`).join("")}</ul></details>` : ""}</div></section>`;
  }
  function questionCard(
    q,
    {
      showPaper = false,
      selected = false,
      similarity = null,
      showAll = false,
    } = {},
  ) {
    const p = engine.papers.get(q.paper_id);
    const status = reviewStatus(q.question_id);
    const options = showAll ? q.options : q.options.slice(0, 7);
    const review = reviews[q.question_id];
    const scoreText =
      similarity !== null
        ? `<div class="similarity-score">${icon("hub")}Similarity ${similarity.toFixed(3)}${q.question_id === route.id ? " · selected field" : ""}</div>`
        : "";
    return `<article class="question-card ${selected ? "selected-question" : ""}" data-question="${escape(q.question_id)}" ${selected ? 'id="selected-question"' : ""} aria-label="${escape(q.text_transcribed)}"><span class="question-number" title="Source field ${escape(q.source_label)}">${escape(
      q.source_label
        .replace(/^header\./, "")
        .replace(/^part\d+\./, "")
        .slice(0, 6),
    )}</span><div class="question-main">${selected ? `<div class="selected-label">${icon("my_location")}SELECTED QUESTION</div>` : ""}${showPaper ? `<div class="question-paper"><a href="#paper/${p.id}">${highlighted(p.citation)}</a><span class="paper-context">${highlighted(p.study.cities || "Location unresolved")} · ${escape(p.study.seasons || "Season unresolved")}</span></div>` : ""}<a class="question-link" href="#question/${encodeURIComponent(q.question_id)}" data-hover-question="${escape(q.question_id)}">${highlighted(q.text_transcribed)}</a>${q.subitem_label ? `<div class="question-subitem">${highlighted(q.subitem_label)}</div>` : ""}<div class="question-tags">${domainLabel(q.primary_category)}<span class="tag-separator"></span><span>${escape(formatLabel(q))}</span>${q.response_cardinality === "multiple" ? '<span class="tag-separator"></span><span>Select multiple</span>' : ""}</div>${options.length ? `<div class="response-pills">${options.map((o) => `<span class="option-pill" ${o.label_origin === "visual_symbol_description" ? 'title="Visual symbol description"' : ""}>${o.source_code !== null ? `<span class="option-code">${escape(o.source_code)}</span>` : ""}${highlighted(o.label ?? "Unlabelled position")}</span>`).join("")}${q.options.length > options.length ? `<button class="more-options" data-expand-options="${escape(q.question_id)}">+${q.options.length - options.length} more</button>` : ""}</div>` : `<div class="supporting-text" style="margin-top:9px">${q.response_cardinality === "open" ? "Free response" : "Response details unresolved"}${q.unit ? ` · ${escape(q.unit)}` : ""}</div>`}${incomplete(q) ? `<div class="review-warning">${icon("warning_amber")}${q.options_status === "partial_source_display" ? "Partial alternatives in source" : "Response details require review"}</div>` : ""}${scoreText}${showAll && q.conditional_on ? `<p class="panel-note">Condition · ${escape(q.conditional_on)}</p>` : ""}${showAll && q.notes ? `<p class="panel-note">${escape(q.notes)}</p>` : ""}${route.page === "reviews" && review?.notes ? `<p class="note-snippet">${escape(review.notes)}</p>` : ""}</div><div class="card-actions"><button class="icon-button" data-question-source="${escape(q.question_id)}" aria-label="View source for this question" title="View source">${icon("description")}</button><button class="icon-button review-${status}" data-review="${escape(q.question_id)}" aria-label="Review question${status === "checked" ? ", checked" : status === "flagged" ? ", needs correction" : ""}" title="${status === "checked" ? "Checked against source" : status === "flagged" ? "Needs correction" : "Review question"}">${icon(status === "checked" ? "check_circle" : status === "flagged" ? "flag" : "task_alt")}</button><a class="icon-button" href="#question/${encodeURIComponent(q.question_id)}" aria-label="Compare similar questions" title="Compare similar questions">${icon("arrow_outward")}</a></div></article>`;
  }
  function renderLibrary() {
    const allMatched = data.questions.filter((q) => matchesQuestion(q));
    const ids = new Set(allMatched.map((q) => q.paper_id));
    const papers = data.papers.filter((p) => ids.has(p.id));
    if (!ids.has(state.selectedPaper))
      state.selectedPaper = sortPapers(papers)[0]?.id;
    const selected = engine.papers.get(state.selectedPaper);
    const visible = allMatched.filter(
      (q) => q.paper_id === state.selectedPaper,
    );
    const unfiltered = selected
      ? selected.question_ids.map((id) => engine.questions.get(id))
      : [];
    $("#main").innerHTML =
      pageTop(
        "Questionnaire library",
        "Explore the questions behind outdoor thermal comfort research.",
      ) +
      overview() +
      `<div class="workbench">${paperPanel(papers)}<section class="questionnaire">${selected ? studyHero(selected) + `<div class="list-toolbar"><div><h2>Questions <span class="result-count">${visible.length}</span></h2><p>Hover for statistics. Select a question to compare across studies.</p></div><span class="view-controls">${icon("touch_app")}Explore & compare</span></div>${domainChips(unfiltered)}${filterSummary()}<div class="question-list" style="margin-top:14px">${visible.map((q) => questionCard(q)).join("") || empty()}</div><div class="list-footer">${selected.instruments.length} instrument${selected.instruments.length === 1 ? "" : "s"} · ${unfiltered.length} atomic fields · ${escape(selected.id)}</div>` : empty("No matching studies")}</section></div>`;
  }
  function renderQuestions() {
    const isReview = route.page === "reviews";
    let questions = data.questions.filter((q) => matchesQuestion(q));
    if (state.sort === "year")
      questions.sort(
        (a, b) =>
          Number(engine.papers.get(b.paper_id).year) -
          Number(engine.papers.get(a.paper_id).year),
      );
    const title = isReview ? "My question review" : "All questions";
    const subtitle = isReview
      ? "Check source wording, record corrections and keep your review notes together."
      : "Search and compare individual fields across the complete collection.";
    const reviewSummary = isReview
      ? `<div class="review-summary">${[
          ["all", "All saved", Object.keys(reviews).length],
          [
            "checked",
            "Checked",
            Object.values(reviews).filter((r) => r.status === "checked").length,
          ],
          [
            "flagged",
            "Needs correction",
            Object.values(reviews).filter((r) => r.status === "flagged").length,
          ],
        ]
          .map(
            ([status, label, count]) =>
              `<button class="chip ${state.review === status ? "active" : ""}" data-review-filter="${status}">${label}<strong>${count}</strong></button>`,
          )
          .join("")}</div>`
      : "";
    const reviewExport = isReview
      ? `<button class="button tonal" data-action="export-reviews">${icon("file_download")}Export reviews</button>`
      : "";
    const cards = questions
      .slice(0, state.limit)
      .map((q) => questionCard(q, { showPaper: true }))
      .join("");
    $("#main").innerHTML =
      pageTop(title, subtitle) +
      (isReview ? "" : overview()) +
      reviewSummary +
      reviewExport +
      domainChips(
        isReview
          ? data.questions.filter((q) => reviews[q.question_id])
          : data.questions,
      ) +
      `<div class="list-toolbar"><div><h2>${questions.length.toLocaleString()} matching fields</h2><p>Statistics use the complete 66-paper collection.</p></div>${filterSummary()}</div><div class="question-list">${cards || (isReview && !Object.keys(reviews).length ? empty("Your review workspace is ready", "Use the check-circle button on a question to record a source check or correction.") : empty())}</div>${questions.length > state.limit ? `<div class="load-more"><button class="button tonal" data-action="load-more">Show 60 more questions ${icon("expand_more")}</button></div>` : ""}<div class="list-footer">Showing ${Math.min(state.limit, questions.length)} of ${questions.length} fields</div>`;
  }
  function distributionRows(rows, denominator, max = 5, kind = "type") {
    if (!rows.length)
      return '<p class="panel-note">No labelled response alternatives in this set.</p>';
    return rows
      .slice(0, max)
      .map((row) => {
        let label = row.label;
        if (kind === "type")
          label = label.replace(/^[a-z_]+/, (type) => labels[type] || type);
        return `<div class="distribution-row"><div class="bar-label"><span>${escape(label)}</span><strong>${percent(row.papers, denominator)} <span style="font-weight:400;color:#859287">· ${row.papers}</span></strong></div><div class="bar-track"><div class="bar-fill" style="width:${Math.min(100, denominator ? (row.papers / denominator) * 100 : 0)}%"></div></div></div>`;
      })
      .join("");
  }
  function renderComparison() {
    const q = engine.questions.get(route.id);
    if (!q) {
      $("#main").innerHTML = empty(
        "Question could not be found",
        "Return to the questionnaire library to select a field.",
      );
      return;
    }
    const stats = engine.stats(
      q.question_id,
      state.threshold,
      state.sameDomain,
    );
    const selectedPaper = engine.papers.get(q.paper_id);
    let matches = [...stats.matches];
    if (state.compareSort === "year")
      matches.sort(
        (a, b) =>
          Number(b.question.question_id === q.question_id) -
            Number(a.question.question_id === q.question_id) ||
          Number(engine.papers.get(b.question.paper_id).year) -
            Number(engine.papers.get(a.question.paper_id).year) ||
          b.score - a.score,
      );
    if (state.compareSort === "location")
      matches.sort(
        (a, b) =>
          Number(b.question.question_id === q.question_id) -
            Number(a.question.question_id === q.question_id) ||
          (
            engine.papers.get(a.question.paper_id).study.cities || ""
          ).localeCompare(
            engine.papers.get(b.question.paper_id).study.cities || "",
          ),
      );
    $("#main").innerHTML =
      `<nav class="breadcrumb" aria-label="Breadcrumb"><a href="#library">Questionnaire library</a>${icon("chevron_right")}<a href="#paper/${selectedPaper.id}">${escape(selectedPaper.citation)}</a>${icon("chevron_right")}<span>Similar questions</span></nav><section class="compare-title"><div class="eyebrow">QUESTION COMPARISON</div><h1>${escape(q.text_transcribed)}</h1>${q.subitem_label ? `<h3>${escape(q.subitem_label)}</h3>` : ""}<p>${escape(selectedPaper.citation)} · ${escape(selectedPaper.study.cities || "Location unresolved")} · ${escape(selectedPaper.study.seasons || "Season unresolved")} · Field ${escape(q.source_label)}</p></section><section class="compare-stats" aria-label="Similarity statistics">${[
        [
          percent(stats.papers, data.papers.length),
          "of the 66 papers ask a similar question",
        ],
        [stats.papers, "papers in the comparison set"],
        [stats.fields, "matching atomic question fields"],
        [stats.exactPapers, "papers with the same normalized wording"],
      ]
        .map(
          ([count, label]) =>
            `<div class="compare-stat"><strong>${count}</strong><span>${label}</span></div>`,
        )
        .join(
          "",
        )}</section><div class="compare-layout"><section class="comparison-results"><div class="list-toolbar" style="margin-top:0"><div><h2>Similar questions & response options</h2><p>Each study counts once in prevalence statistics.</p></div><select class="compare-sort" id="compare-sort" aria-label="Sort similar questions"><option value="similarity" ${state.compareSort === "similarity" ? "selected" : ""}>Similarity · highest</option><option value="year" ${state.compareSort === "year" ? "selected" : ""}>Publication · newest</option><option value="location" ${state.compareSort === "location" ? "selected" : ""}>Location · A to Z</option></select></div><div class="selected-banner"><span>${icon("my_location")}Your selected question is highlighted</span><button class="button text" data-action="jump-selected">Find it ${icon("arrow_downward")}</button></div><div class="question-list comparison-list">${matches
        .slice(0, state.limit)
        .map((m) =>
          questionCard(m.question, {
            showPaper: true,
            selected: m.question.question_id === q.question_id,
            similarity: m.score,
            showAll: true,
          }),
        )
        .join(
          "",
        )}</div>${matches.length > state.limit ? '<div class="load-more"><button class="button tonal" data-action="load-more">Show 60 more matches</button></div>' : ""}</section><aside class="comparison-sidebar"><section class="analytics-panel"><h2>Similarity settings</h2><div class="threshold-value"><label for="threshold">Minimum cosine similarity</label><output id="threshold-output">${state.threshold.toFixed(2)}</output></div><input class="range" id="threshold" type="range" min="0.65" max="0.99" step="0.01" value="${state.threshold}" aria-describedby="similarity-help"><div class="range-labels"><span>Broader · 0.65</span><span>Closer · 0.99</span></div><label class="switch-row"><input id="same-domain" type="checkbox" ${state.sameDomain ? "checked" : ""}>Match within the same domain</label><p class="panel-note" id="similarity-help">BGE-M3 embeddings compare wording, subitems and response labels. Similarity suggests candidates for your review.</p><button class="button outlined" data-action="method">${icon("info")}How statistics are calculated</button></section><section class="analytics-panel"><h2>Response formats</h2>${distributionRows(stats.types, stats.papers, 8)}<p class="panel-note">% of ${stats.papers} matched papers. A paper may contain several formats.</p></section><section class="analytics-panel"><h2>Most frequent options</h2>${distributionRows(stats.options, stats.optionPaperCount, 8, "option")}<p class="panel-note">% of ${stats.optionPaperCount} matched papers with labelled options. Labels are case/punctuation-normalized. Option use describes questionnaire design.</p></section></aside></div>`;
    document.title = "Similar questions · Questionnaire Atlas";
  }
  function render() {
    hideHover();
    updateNavigation();
    document.title = "Questionnaire Atlas";
    if (route.page === "question") renderComparison();
    else if (route.page === "library") renderLibrary();
    else renderQuestions();
  }
  function toast(message) {
    clearTimeout(toastTimer);
    $("#snackbar").textContent = message;
    $("#snackbar").hidden = false;
    toastTimer = setTimeout(() => {
      $("#snackbar").hidden = true;
    }, 4500);
  }
  function hideHover() {
    clearTimeout(hoverTimer);
    $("#hover-card").hidden = true;
    document
      .querySelector('[aria-describedby="hover-card"]')
      ?.removeAttribute("aria-describedby");
  }
  function showHover(anchor, id) {
    const stats = engine.stats(id, state.threshold, state.sameDomain);
    if (!stats || !anchor.isConnected || window.innerWidth <= 620) return;
    const card = $("#hover-card");
    card.innerHTML = `<div class="hover-heading">${icon("insights")}ACROSS THE COLLECTION</div><div class="hover-stats"><div><strong>${percent(stats.papers, data.papers.length)}</strong><p>${stats.papers} of 66 papers ask a similar question</p></div><div><strong>${stats.exactPapers}</strong><p>papers use the same normalized wording</p></div></div><div class="mini-heading">Common response formats</div>${distributionRows(stats.types, stats.papers, 2)}<div class="mini-heading">Most frequent response options</div>${distributionRows(stats.options, stats.optionPaperCount, 3, "option")}<p class="hover-footnote">Formats use ${stats.papers} matched papers. Options use ${stats.optionPaperCount} papers with labelled options. ${state.sameDomain ? "Same-domain cosine" : "All-domain cosine"} ≥ ${state.threshold.toFixed(2)}. ${stats.fields} matching fields.</p><div class="hover-cta">Explore the matching questions ${icon("arrow_forward")}</div>`;
    card.hidden = false;
    anchor.setAttribute("aria-describedby", "hover-card");
    const rect = anchor.getBoundingClientRect();
    const width = card.offsetWidth,
      height = card.offsetHeight;
    const right = rect.right + 24;
    let left =
      right + width < innerWidth - 12
        ? right
        : Math.max(12, rect.left - width - 22);
    if (left < 240 && innerWidth > 800)
      left = Math.min(innerWidth - width - 15, rect.right - width / 2);
    card.style.left = `${left}px`;
    card.style.top = `${Math.max(88, Math.min(rect.top - 35, innerHeight - height - 15))}px`;
  }
  function openReview(id) {
    const q = engine.questions.get(id);
    if (!q) return;
    hideHover();
    activeReviewId = id;
    $("#review-question").textContent =
      q.text_transcribed + (q.subitem_label ? " — " + q.subitem_label : "");
    $("#review-status").value = reviews[id]?.status || "unreviewed";
    $("#review-notes").value = reviews[id]?.notes || "";
    $("#review-dialog").showModal();
  }
  function saveReview(event) {
    event.preventDefault();
    const status = $("#review-status").value;
    const notes = $("#review-notes").value.slice(0, 20000);
    if (status === "unreviewed" && !notes) delete reviews[activeReviewId];
    else
      reviews[activeReviewId] = {
        status,
        notes,
        updated_at: new Date().toISOString(),
      };
    try {
      localStorage.setItem(reviewKey, JSON.stringify(reviews));
      storageAvailable = true;
    } catch (_) {
      storageAvailable = false;
    }
    $("#review-dialog").close();
    const y = window.scrollY;
    render();
    window.scrollTo(0, y);
    toast(
      storageAvailable
        ? "Review saved in this browser"
        : "Review kept for this session. Export it to save a copy.",
    );
  }
  function download(value, name, type = "application/json") {
    const link = document.createElement("a");
    const url = URL.createObjectURL(new Blob([value], { type }));
    link.href = url;
    link.download = name;
    link.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }
  function exportReviews() {
    download(
      JSON.stringify(
        {
          application: "Questionnaire Atlas",
          version: 1,
          exported_at: new Date().toISOString(),
          source_sha256: data.metadata.source_sha256,
          reviews,
        },
        null,
        2,
      ),
      "questionnaire-atlas-reviews.json",
    );
    toast(`${Object.keys(reviews).length} question reviews exported`);
  }
  function openFilters() {
    const countries = [
      ...new Set(
        data.papers.flatMap((p) =>
          p.study.countries.split(";").map((x) => x.trim()),
        ),
      ),
    ].sort();
    $("#country-filter").innerHTML =
      '<option value="all">All countries</option>' +
      countries
        .map((c) => `<option value="${escape(c)}">${escape(c)}</option>`)
        .join("");
    $("#season-filter").innerHTML =
      '<option value="all">All seasons</option>' +
      ["spring", "summer", "autumn", "winter"]
        .map((s) => `<option value="${s}">${titleCase(s)}</option>`)
        .join("");
    $("#format-filter").innerHTML =
      '<option value="all">All response formats</option>' +
      Object.keys(labels)
        .filter((f) => data.questions.some((q) => q.response_type === f))
        .map((f) => `<option value="${f}">${labels[f]}</option>`)
        .join("");
    for (const [field, id] of [
      ["country", "country-filter"],
      ["season", "season-filter"],
      ["format", "format-filter"],
      ["review", "status-filter"],
    ])
      $("#" + id).value = state[field];
    $("#filter-dialog").showModal();
  }
  function clearFilters() {
    Object.assign(state, {
      search: "",
      domain: "all",
      country: "all",
      season: "all",
      format: "all",
      review: "all",
      limit: 60,
    });
    $("#search").value = "";
    render();
  }
  function openMethod() {
    $("#method-content").innerHTML =
      `<p>This workspace contains 66 paper entries, 1,458 atomic question fields and 5,398 response options from Zotero collection <strong>7_1_1_QS_ai</strong>. The source questionnaires and study context were extracted with local OCR, XML and assistant review.</p><h3>Question prevalence</h3><p>The percentage is the number of distinct papers containing the selected or a similar question, divided by all 66 papers. Repeated scene ratings and multiple fields in one paper count once for this measure. The selected question is included. Library search and display filters leave the full-collection denominator at 66.</p><h3>Same wording</h3><p>Same-wording matching uses the extracted prompt, subitem and primary domain. Case, punctuation and whitespace are normalized. Options can differ between same-wording questions.</p><h3>Semantic candidates</h3><p>The locally cached <strong>BAAI/bge-m3</strong> model embeds each question’s wording, subitem and available response labels into 1,024 dimensions. Cosine similarity defines the displayed neighborhood. The default minimum is <strong>0.86</strong> within the same question domain. Use the comparison slider to change it. Score values measure embedding proximity. Human review determines conceptual equivalence.</p><h3>Response formats and frequent options</h3><p>Each format percentage uses distinct matched papers as its denominator. A paper with several formats contributes to several rows. Option percentages use distinct matched papers with at least one labelled alternative. Labels are normalized for case and punctuation. Synonyms such as “neutral” and “no change” keep separate counts. These percentages describe use in questionnaire design. Participant response frequencies are unavailable.</p><h3>Source and extraction quality</h3><p>The dataset is an assistant-extracted draft. Thirteen fields have unresolved formats or incomplete alternatives. Some wording is normalized and some evidence links identify a candidate page within the instrument. The source viewer displays these statuses. Inspect all attached pages when verifying a field. Study locations and seasons carry the source extraction’s uncertainty.</p><h3>Your review notes</h3><p>Checks and notes are stored in this browser’s local storage. Export reviews to save a portable JSON copy and import them to another browser. Browser storage may be restricted when opened directly from a file. You can also run the included local server. Your review edits are stored alongside the extraction.</p><h3>Dataset provenance</h3><p>Built ${escape(new Date(data.metadata.built_at).toLocaleDateString())}. Source SHA-256 <code style="overflow-wrap:anywhere">${data.metadata.source_sha256}</code>. All app data, fonts and semantic scores are local files.</p><p><a href="../reports/workflow-report.md" target="_blank">Full extraction report ${icon("open_in_new")}</a></p>`;
    $("#method-dialog").showModal();
  }
  function openSource(paperId, questionId = null) {
    const paper = engine.papers.get(paperId);
    const question = engine.questions.get(questionId);
    if (!paper) return;
    hideHover();
    let active = question
      ? paper.evidence.findIndex((e) => e.evidence_id === question.evidence_id)
      : paper.evidence.findIndex((e) => e.image_url);
    if (active < 0) active = 0;
    sourceState = { paper, question, active, zoom: false };
    renderSource();
    $("#source-dialog").showModal();
  }
  function renderSource() {
    const { paper, question, active, zoom } = sourceState;
    const evidence = paper.evidence[active];
    const image = evidence?.image_url;
    $("#source-content").innerHTML =
      `<div class="source-top"><div><h2>Source questionnaire · ${escape(paper.citation)}</h2><p>${escape(paper.study.cities || "Location unresolved")} · ${escape(paper.study.seasons || "Season unresolved")}</p></div><div class="source-tools">${image ? `<button class="icon-button" data-action="source-zoom" aria-label="${zoom ? "Zoom out" : "Zoom in"}">${icon(zoom ? "zoom_out" : "zoom_in")}</button><a class="icon-button" href="${escape(image)}" target="_blank" aria-label="Open source image in a new tab">${icon("open_in_new")}</a>` : ""}<button class="icon-button" data-close aria-label="Close source viewer">${icon("close")}</button></div></div><div class="source-body"><aside class="source-metadata">${question ? `<h3>Selected question</h3><p style="font-weight:500;color:var(--ink)">${escape(question.text_transcribed)}${question.subitem_label ? " — " + escape(question.subitem_label) : ""}</p><p>Wording · ${escape(question.wording_status.replaceAll("_", " "))}</p><p>Evidence scope · ${escape(question.evidence_scope.replaceAll("_", " "))}</p><p>Options · ${escape(question.options_status.replaceAll("_", " "))}</p>${question.notes ? `<p>${escape(question.notes)}</p>` : ""}` : "<h3>Attached instrument</h3><p>Review the questionnaire as reproduced in the paper or supplement.</p>"}<div class="source-pages" aria-label="Instrument pages">${paper.evidence.map((e, i) => `<button class="source-page-button ${i === active ? "active" : ""}" data-evidence="${i}">${e.pdf_page ? "PDF page " + e.pdf_page : e.format === "docx_xml" ? "Word text" : "Embedded figure " + (i + 1)}</button>`).join("")}</div><p class="panel-note">${escape(evidence?.attachment_key || "")}<br>Source links identify the extracted evidence. Check adjacent pages for multi-page forms.</p>${question ? `<button class="button tonal" data-source-review="${escape(question.question_id)}">${icon("fact_check")}Review this question</button>` : ""}</aside><div class="source-canvas">${image ? `<img class="${zoom ? "zoomed" : ""}" src="${escape(image)}" alt="Questionnaire source ${escape(evidence.evidence_id)}">` : `<div class="source-placeholder"><h3>Word questionnaire text</h3><p>Open the locally extracted Word blocks to inspect the instrument’s text. Embedded figures are available in the page list.</p><a class="button tonal" href="${escape(evidence?.text_url || "#")}" target="_blank">Open extracted source text ${icon("open_in_new")}</a><pre id="word-source" class="source-native" hidden></pre></div>`}</div></div>`;
    if (!image && evidence?.inline_text) {
      $("#word-source").textContent = evidence.inline_text;
      $("#word-source").hidden = false;
    } else if (!image && location.protocol !== "file:" && evidence?.text_url) {
      const expectedId = evidence.evidence_id;
      fetch(evidence.text_url)
        .then((r) => {
          if (!r.ok) throw new Error("Source unavailable");
          return r.json();
        })
        .then((blocks) => {
          if (
            sourceState?.paper.evidence[sourceState.active]?.evidence_id !==
            expectedId
          )
            return;
          const pre = $("#word-source");
          if (pre) {
            pre.textContent = blocks.map((b) => b.text).join("\n\n");
            pre.hidden = false;
          }
        })
        .catch(() => {});
    }
  }
  document.addEventListener("click", (event) => {
    const target = event.target.closest("button,a");
    if (!target) return;
    if (target.hasAttribute("data-close")) {
      target.closest("dialog").close();
      return;
    }
    if (target.dataset.paper) {
      const listScroll = $(".paper-list")?.scrollTop;
      state.selectedPaper = target.dataset.paper;
      render();
      if ($(".paper-list")) $(".paper-list").scrollTop = listScroll || 0;
      return;
    }
    if (target.dataset.domain) {
      state.domain = target.dataset.domain;
      state.limit = 60;
      if (route.page === "question") navigate("#questions");
      else render();
      return;
    }
    if (target.dataset.review) {
      openReview(target.dataset.review);
      return;
    }
    if (target.dataset.sourceReview) {
      const id = target.dataset.sourceReview;
      $("#source-dialog").close();
      openReview(id);
      return;
    }
    if (target.dataset.reviewFilter) {
      state.review = target.dataset.reviewFilter;
      render();
      return;
    }
    if (target.dataset.sourcePaper) {
      openSource(target.dataset.sourcePaper);
      return;
    }
    if (target.dataset.questionSource) {
      const q = engine.questions.get(target.dataset.questionSource);
      openSource(q.paper_id, q.question_id);
      return;
    }
    if (target.hasAttribute("data-evidence")) {
      sourceState.active = Number(target.dataset.evidence);
      sourceState.zoom = false;
      renderSource();
      return;
    }
    if (target.dataset.expandOptions) {
      const q = engine.questions.get(target.dataset.expandOptions);
      const card = target.closest(".question-card");
      card.outerHTML = questionCard(q, {
        showPaper: route.page !== "library",
        showAll: true,
      });
      return;
    }
    switch (target.dataset.action) {
      case "filters":
        openFilters();
        break;
      case "export-reviews":
        exportReviews();
        break;
      case "method":
        openMethod();
        break;
      case "clear-filters":
        clearFilters();
        break;
      case "load-more": {
        const y = window.scrollY;
        state.limit += 60;
        render();
        window.scrollTo(0, y);
        break;
      }
      case "context": {
        const expanded = target.getAttribute("aria-expanded") === "true";
        target.setAttribute("aria-expanded", String(!expanded));
        $("#study-context").hidden = expanded;
        target.innerHTML = `Study context & fieldwork ${icon(expanded ? "expand_more" : "expand_less")}`;
        break;
      }
      case "jump-selected":
        $("#selected-question")?.scrollIntoView({
          behavior: "smooth",
          block: "center",
        });
        break;
      case "source-zoom":
        sourceState.zoom = !sourceState.zoom;
        renderSource();
        break;
    }
  });
  $("#search").addEventListener("input", (event) => {
    clearTimeout(searchTimer);
    state.search = event.target.value;
    state.limit = 60;
    searchTimer = setTimeout(() => {
      if (route.page === "question") navigate("#questions");
      else render();
    }, 140);
  });
  document.addEventListener("change", (event) => {
    if (event.target.id === "paper-sort") {
      state.sort = event.target.value;
      render();
    }
    if (event.target.id === "compare-sort") {
      state.compareSort = event.target.value;
      render();
    }
    if (event.target.id === "same-domain") {
      state.sameDomain = event.target.checked;
      state.limit = 60;
      render();
      $("#same-domain").focus({ preventScroll: true });
    }
    if (event.target.id === "threshold") {
      state.threshold = Number(event.target.value);
      state.limit = 60;
      render();
      $("#threshold").focus({ preventScroll: true });
    }
  });
  document.addEventListener("input", (event) => {
    if (event.target.id === "threshold")
      $("#threshold-output").textContent = Number(event.target.value).toFixed(
        2,
      );
  });
  document.addEventListener("mouseover", (event) => {
    const card = event.target.closest(".question-card");
    const anchor = card?.querySelector("[data-hover-question]");
    if (!anchor || card.contains(event.relatedTarget)) return;
    hideHover();
    hoverTimer = setTimeout(
      () => showHover(anchor, anchor.dataset.hoverQuestion),
      320,
    );
  });
  document.addEventListener("mouseout", (event) => {
    const card = event.target.closest(".question-card");
    if (card && !card.contains(event.relatedTarget)) hideHover();
  });
  document.addEventListener("focusin", (event) => {
    const anchor = event.target.closest("[data-hover-question]");
    if (anchor) {
      hideHover();
      hoverTimer = setTimeout(
        () => showHover(anchor, anchor.dataset.hoverQuestion),
        200,
      );
    }
  });
  document.addEventListener("focusout", (event) => {
    if (event.target.matches("[data-hover-question]")) hideHover();
  });
  window.addEventListener("scroll", hideHover, { passive: true });
  window.addEventListener("resize", hideHover, { passive: true });
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
      hideHover();
      $("#navigation").classList.remove("open");
    }
    if (
      event.key === "/" &&
      !event.ctrlKey &&
      !event.metaKey &&
      !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName) &&
      !document.querySelector("dialog[open]")
    ) {
      event.preventDefault();
      $("#search").focus();
    }
  });
  $("#filter-form").addEventListener("submit", (event) => {
    event.preventDefault();
    for (const [field, id] of [
      ["country", "country-filter"],
      ["season", "season-filter"],
      ["format", "format-filter"],
      ["review", "status-filter"],
    ])
      state[field] = $("#" + id).value;
    state.limit = 60;
    $("#filter-dialog").close();
    if (route.page === "question") navigate("#questions");
    else render();
  });
  $("#reset-filters").addEventListener("click", () => {
    for (const id of [
      "country-filter",
      "season-filter",
      "format-filter",
      "status-filter",
    ])
      $("#" + id).value = "all";
  });
  $("#review-form").addEventListener("submit", saveReview);
  $("#export-button").addEventListener("click", exportReviews);
  $("#import-button").addEventListener("click", () =>
    $("#review-import").click(),
  );
  $("#review-import").addEventListener("change", async (event) => {
    const file = event.target.files[0];
    if (!file) return;
    try {
      if (file.size > 5_000_000) throw new Error("Review file exceeds 5 MB");
      const payload = JSON.parse(await file.text());
      if (
        payload.application !== "Questionnaire Atlas" ||
        payload.version !== 1
      )
        throw new Error("Choose an Atlas review export");
      const incoming = validateReviews(payload.reviews);
      // The most recently saved record wins when importing a previous export.
      for (const [id, review] of Object.entries(incoming)) {
        if (!reviews[id] || review.updated_at >= reviews[id].updated_at)
          reviews[id] = review;
      }
      try {
        localStorage.setItem(reviewKey, JSON.stringify(reviews));
        storageAvailable = true;
      } catch (_) {
        storageAvailable = false;
      }
      render();
      toast(
        `${Object.keys(incoming).length} reviews imported${storageAvailable ? "" : " for this session"}${payload.source_sha256 !== data.metadata.source_sha256 ? " · source snapshot differs" : ""}`,
      );
    } catch (error) {
      toast("Import failed. " + error.message);
    }
    event.target.value = "";
  });
  $("#help-button").addEventListener("click", openMethod);
  $("#method-button").addEventListener("click", openMethod);
  $("#menu-button").addEventListener("click", () =>
    $("#navigation").classList.toggle("open"),
  );
  document.querySelectorAll("dialog").forEach((dialog) =>
    dialog.addEventListener("click", (event) => {
      if (event.target === dialog) {
        const rect = dialog.getBoundingClientRect();
        if (
          event.clientX < rect.left ||
          event.clientX > rect.right ||
          event.clientY < rect.top ||
          event.clientY > rect.bottom
        )
          dialog.close();
      }
    }),
  );
  window.addEventListener("hashchange", parseRoute);
  parseRoute();
  window.QS_APP = {
    engine,
    data,
    state,
    get route() {
      return route;
    },
    get reviews() {
      return reviews;
    },
    render,
    matchesQuestion,
  };
})();
