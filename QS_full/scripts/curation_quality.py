"""2026-12-30. Apply source corrections and explicit uncertainty to all 66 entries.

Inputs assistant transcriptions and manifest. Output enriches them with provenance,
review status and field-level metadata records. Source summaries retain precision.
"""

import re


def set_options(question, labels, codes=None, origin="source_reviewed_by_assistant"):
    labels = labels.split("|") if isinstance(labels, str) else labels
    codes = codes if codes is not None else [None] * len(labels)
    question["options"] = [
        {
            "label": label,
            "source_code": str(code) if code is not None else None,
            "option_order": i,
            "label_origin": origin,
        }
        for i, (label, code) in enumerate(zip(labels, codes, strict=True), 1)
    ]
    if question["response_type"] in ("ordinal_scale", "likert_scale"):
        question["scale_points"] = len(labels)


def finalize(papers, manifest):
    def item(key, label):
        return next(q for q in papers[key]["questions"] if q["source_label"] == label)

    s = papers["N7YM6PD7"]["study"]
    s.update(
        fieldwork_dates_verbatim="11 and 22 May; 5 and 12 June; 4 July 2015",
        survey_time_windows_verbatim="12:00–16:00",
        notes="Summer 2014 was a pre-test. Actual participant field surveys were in 2015. Methods PDF p2.",
    )
    papers["PDXNPVZY"]["study"].update(
        fieldwork_dates_verbatim="29–31 August 2021", notes="Methods PDF p3."
    )
    papers["FHQ3AUJ7"]["study"].update(
        fieldwork_dates_verbatim="July 1998–August 2000",
        notes="Methods PDF p7. Site types are described, exact distinct site count and daily schedule remain unresolved.",
    )
    papers["Q8KKBM33"]["study"].update(
        fieldwork_dates_verbatim="C1: 16 August 2021; C2: 22 August 2021; C3: 24 August 2021",
        evidence_pages=[3, 4, 5],
    )
    papers["CQI7SZB4"]["study"].update(
        fieldwork_dates_verbatim="17 and 28 June 2015",
        notes="Two fieldwork days in the source methods.",
    )
    papers["V5E54HRQ"]["study"].update(
        site_count=4,
        site_count_unit="open spaces within one park",
        sites=["Four representative open spaces within a 2.82-ha children’s park"],
        notes="Methods PDF pp3–4 specifies four spaces. Individual names require the image-based Table 1.",
    )
    papers["UCA28PGZ"]["study"].update(
        site_count=4,
        sites=[
            "Open plaza (OS)",
            "Commercial space (CS)",
            "Leisure plaza (LS)",
            "Pavilion corridor space (PS)",
        ],
        evidence_pages=[2, 3, 4],
    )
    papers["MES3FGQF"]["study"].update(
        fieldwork_dates_verbatim="1–3 January 2021; 16–18 April 2021; 24–26 July 2021",
        survey_time_windows_verbatim="Winter 09:00–17:00; spring and summer 09:30–17:30",
        evidence_pages=[3],
    )
    papers["UK8GPTH2"]["study"].update(
        fieldwork_dates_verbatim="Seven consecutive sunny winter days; calendar dates unresolved",
        notes="PDF p6 specifies duration and weather selection. Exact calendar dates remain unresolved.",
    )
    papers["N6KIE29K"]["study"].update(
        fieldwork_dates_verbatim="12, 18 and 20 September 2021; 2, 3, 8, 9 and 15 January 2022",
        survey_time_windows_verbatim="Summer 09:30–19:00; winter 09:30–17:30",
        evidence_pages=[3, 4],
        notes="Methods p4 gives all survey days and seasonal daily hours.",
    )
    papers["XLQJEM3W"]["study"].update(
        fieldwork_dates_verbatim="Questionnaire survey: 14–15 July 2010; background field measurements: 4–6 July 2010",
        evidence_pages=[3, 4],
        notes="Questionnaire participant sessions and earlier environmental monitoring use different dates. Daily questionnaire hours remain unresolved.",
    )
    gender = item("ARWBQYRG", "header.gender")
    gender.update(
        response_type="open_text",
        response_cardinality="open",
        options=[],
        options_status="not_applicable_open",
        notes="Appendix 3 prints a blank Gender field without alternatives.",
    )
    papers["X9W76WKA"]["study"].update(
        fieldwork_dates_verbatim="Outdoor survey: 21–25 August 2009. Heat-perception observations: 20–31 August 2009.",
        survey_time_windows_verbatim="Outdoor survey 06:00–20:00; heat-perception observations once daily",
        evidence_pages=[1, 3],
        notes="Abstract and methods describe different date ranges and activities. Preserve both descriptions.",
    )
    papers["ARWBQYRG"]["study"].update(
        fieldwork_dates_verbatim=None,
        survey_time_windows_verbatim=None,
        notes="Participant experiment calendar dates, daily schedule and laboratory city remain unresolved. Scene exposure lasted three minutes. July/January windows belong to background environmental monitoring.",
    )
    for label, labels, codes in [
        (
            "5",
            "Cold|Cool|Slightly cool|Neutral|Slightly warm|Warm|Hot",
            list(range(-3, 4)),
        ),
        (
            "6",
            "Discomfort|Slightly discomfort|Neutral|Slightly comfort|Comfort",
            list(range(-2, 3)),
        ),
    ]:
        question = item("KGNEW4RS", label)
        set_options(question, labels, codes)
        question["notes"] = (
            "Anchors read from this paper’s Word-embedded scale graphic."
        )
    k = "XAFTYKTR"
    set_options(
        item(k, "Q11"),
        [
            "Train/metro plus walking",
            "Walking",
            "Auto-rickshaw",
            "Bus",
            "Car",
            "Scooter/motorcycle",
        ],
        origin="visual_symbol_description",
    )
    question = item(k, "Q14")
    question.update(
        response_type="categorical_choice_unspecified",
        response_cardinality="unspecified",
    )
    set_options(question, "Forenoon|Afternoon|Early evening|Evening")
    set_options(
        item(k, "Q15"),
        "Presence of Green|Safe|Easy Access|Quiet|Good view|Associated activity",
    )
    question = item(k, "Q18")
    question.update(
        response_type="binary",
        response_cardinality="single",
        notes="Warm/Cool labels read from the form image.",
    )
    set_options(question, "Warm|Cool")
    paper = papers[k]
    paper["questions"] = [q for q in paper["questions"] if q["source_label"] != "Q25"]
    base = item(k, "Q24")
    for row, endpoints in enumerate(
        [
            ("Happy", "Unhappy"),
            ("Stimulated", "Relaxed"),
            ("Excited", "Calm"),
            ("Relaxed", "Anxious"),
            ("Pleased", "Annoyed"),
        ],
        1,
    ):
        question = {
            **base,
            "question_id": f"{k}-Q25.{row}",
            "source_label": f"Q25.{row}",
            "text_verbatim": "What among the following indicates your current emotional state?",
            "subitem_label": "–".join(endpoints),
            "group_label": "Q25",
            "primary_category": "psychological",
            "response_type": "ordinal_scale",
            "response_cardinality": "single",
            "notes": "Printed codes run 3,2,1,0,1,2,3. Negative signs are absent. Intermediate positions have no verbal labels.",
        }
        set_options(
            question,
            [endpoints[0], None, None, None, None, None, endpoints[1]],
            [3, 2, 1, 0, 1, 2, 3],
        )
        paper["questions"].append(question)
    paper["notes"] = (
        "Four-page attached form, including visual transport symbols and five bipolar emotional-state rows."
    )
    # This paper prints only the first alternatives in Table 2. Related papers
    # cannot establish the missing alternatives for its own instrument.
    for question in papers["UIWKUGWW"]["questions"]:
        if question["source_label"].startswith(("accept.", "pref.")):
            question["options"] = question["options"][:1]
            question.update(
                scale_points=None,
                notes="Only the first alternative is reproduced in this paper’s Table 2. Remaining alternatives are unresolved.",
                options_status="partial_source_display",
            )
    for question in papers["GTDJZRWB"]["questions"]:
        if question["response_type"] == "time_interval":
            question["response_cardinality"] = "open"
    count_units = {
        "BFVKR4WF": "lakeshore measurement points within one campus",
        "L36BH58M": "survey positions within one park",
        "KNMHEVS8": "walkway sections",
        "X2HIMTTW": "instrument positions across three alley types",
        "IKB6U5XZ": "riverside monitoring points",
        "N7YM6PD7": "green-space locations within one campus",
        "XLQJEM3W": "campus measurement points",
        "K22ZCYRE": "pathway exposure settings within one park",
        "2FYB6QCC": "pathway exposure settings within one park",
        "5U2TNVMD": "stopping points along a campus walking route",
        "GTDJZRWB": "villages",
        "L4CRHQIN": "built-environment study areas containing 36 measurement points",
        "GRYPZX57": "riverside monitoring points",
    }
    for key, unit in count_units.items():
        papers[key]["study"]["site_count_unit"] = unit
    for key in ["GWB283AN", "K22ZCYRE", "2FYB6QCC", "X9W76WKA"]:
        question = item(key, "header.gender")
        question.update(
            response_type="open_text",
            response_cardinality="open",
            options=[],
            options_status="not_applicable_open",
            notes="Source form prints a blank Gender field.",
        )
    for key, labels in [
        ("JZ6MMJE2", "M|F"),
        ("XVYZA4G3", "M|f"),
        ("PDXNPVZY", "F|M"),
        ("XAFTYKTR", "M|F"),
        ("GTDJZRWB", "Female|Male"),
    ]:
        set_options(item(key, "header.gender"), labels)
    for key in ["LXTM3BQY", "DLE68VCC"]:
        set_options(item(key, "header.gender"), "Male|Female", [1, 2])
    for paper in papers.values():
        source = manifest[paper["paper_id"]]
        if not paper["instruments"]:
            paper["instruments"] = [
                {
                    "instrument_id": paper["paper_id"] + "-questionnaire",
                    "name": "Reproduced questionnaire or questionnaire extract",
                    "source_locator": source["questionnaire_locator"],
                }
            ]
        for order, question in enumerate(paper["questions"], 1):
            question["item_order"] = order
            question.setdefault(
                "instrument_id", paper["instruments"][0]["instrument_id"]
            )
            question["review_status"] = "assistant_extracted_pending_independent_review"
            question.setdefault(
                "wording_status", "assistant_transcription_or_normalized_label"
            )
            if question["source_label"].startswith("header."):
                question["wording_status"] = "normalized_header_label"
            question.setdefault("evidence_scope", "instrument_page_candidate")
            if len(source["form_evidence"]) == 1:
                question["evidence_scope"] = "instrument_source"
            if paper["paper_id"] == "ARWBQYRG":
                question["evidence_scope"] = "appendix_page"
            question.setdefault(
                "options_status",
                (
                    "assistant_transcribed_pending_independent_review"
                    if question["options"]
                    else (
                        "not_applicable_open"
                        if question["response_cardinality"] == "open"
                        else "unresolved"
                    )
                ),
            )
            for option in question["options"]:
                option.setdefault(
                    "label_origin",
                    "assistant_source_transcription_pending_verification",
                )
                label = option["label"]
                if label is None or (
                    isinstance(label, str)
                    and re.match(r"Unlabelled|Unlabeled", label, re.I)
                ):
                    option["description"] = label
                    option["label"] = None
                    option["label_origin"] = "unlabelled_numeric_position"
            question["scale_points"] = (
                len(question["options"])
                if question["response_type"] in ("ordinal_scale", "likert_scale")
                and question["options_status"] != "partial_source_display"
                else None
            )
        s = paper["study"]
        s["review_status"] = "assistant_methods_summary_pending_independent_review"
        s["field_metadata"] = []
        for field, value in list(s.items()):
            if field in (
                "field_metadata",
                "review_status",
                "source_attachment_key",
                "evidence_pages",
            ):
                continue
            s["field_metadata"].append(
                {
                    "field_name": field,
                    "value": value,
                    "status": (
                        "unresolved"
                        if value is None
                        else "assistant_source_summary_pending_verification"
                    ),
                    "attachment_key": s["source_attachment_key"],
                    "pages": s["evidence_pages"],
                    "transformation": "Geographic labels and seasons may be normalized. Date and time strings summarize source precision.",
                }
            )
        if any(
            q["options_status"] in ("unresolved", "partial_source_display")
            for q in paper["questions"]
        ):
            paper["issues"].append(
                "Some reproduced closed-response items have missing alternatives. See question options_status."
            )
        paper["extraction_status"] = (
            "full_set_assistant_draft_pending_independent_review"
        )
