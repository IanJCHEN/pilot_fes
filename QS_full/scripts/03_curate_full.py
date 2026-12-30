"""2026-12-30. Source-reviewed full-set transcription and study metadata.

Inputs OCR, source images, full-paper methods and the five-paper pilot. Outputs
one structured entry for every paper with linked atomic questions and source-linked
study context. Explicit transcriptions below preserve source alternatives.
"""

import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]
ROOT = OUT.parent
MANIFEST = {
    p["paper_id"]: p for p in json.loads((OUT / "sources/manifest.json").read_text())
}
PILOT = json.loads((OUT / "sources/pilot/curated-questionnaires.json").read_text())
PAPERS = {}
TYPES = {
    "bin": "binary",
    "single": "single_choice",
    "multi": "multiple_choice",
    "choice": "categorical_choice_unspecified",
    "ord": "ordinal_scale",
    "likert": "likert_scale",
    "graphic": "graphic_rating_scale",
    "text": "open_text",
    "num": "open_numeric",
    "date": "date",
    "time": "time",
    "rank": "ranking",
    "time_interval": "time_interval",
    "unresolved": "response_format_unresolved",
}
REALMS = {
    "T": "thermal",
    "E": "environmental",
    "P": "personal",
    "B": "behavioural",
    "A": "administrative",
    "H": "health",
    "Y": "psychological",
    "S": "social",
}


def p(key, notes=None):
    PAPERS[key] = {
        "paper_id": key,
        "instruments": [],
        "questions": [],
        "study": None,
        "issues": [],
        "notes": notes,
    }
    return key


def choices(value, codes=None):
    labels = value.split("|") if isinstance(value, str) else value
    if codes is None:
        codes = [None] * len(labels)
    assert len(labels) == len(codes), (labels, codes)
    return [
        {
            "label": label,
            "source_code": str(code) if code is not None else None,
            "option_order": i + 1,
        }
        for i, (label, code) in enumerate(zip(labels, codes, strict=True))
    ]


def q(
    key,
    label,
    text,
    realm,
    kind,
    values=None,
    codes=None,
    *,
    sub=None,
    group=None,
    condition=None,
    notes=None,
    unit=None,
    page=None,
    attachment=None,
    blocks=None,
    secondary=None,
    minimum=None,
    maximum=None,
    cardinality=None,
):
    source = MANIFEST[key]
    alternatives = choices(values, codes) if values is not None else []
    response = TYPES[kind]
    cardinality = cardinality or (
        "open"
        if kind in ("text", "num", "date", "time")
        else (
            "multiple"
            if kind == "multi"
            else "unspecified" if kind == "choice" else "single"
        )
    )
    evidences = source["form_evidence"]
    evidence = next(
        (
            e
            for e in evidences
            if (page is None or e.get("pdf_page") == page)
            and (attachment is None or e["attachment_key"] == attachment)
        ),
        evidences[0],
    )
    PAPERS[key]["questions"].append(
        {
            "question_id": f"{key}-{label}",
            "source_label": label,
            "item_order": len(PAPERS[key]["questions"]) + 1,
            "text_verbatim": text,
            "subitem_label": sub,
            "group_label": group,
            "primary_category": REALMS[realm],
            "secondary_categories": [REALMS[s] for s in secondary or []],
            "response_type": response,
            "response_cardinality": cardinality,
            "scale_points": len(alternatives) if kind in ("ord", "likert") else None,
            "scale_min": minimum,
            "scale_max": maximum,
            "unit": unit,
            "conditional_on": condition,
            "notes": notes,
            "word_blocks": blocks,
            "options": alternatives,
            "evidence_id": evidence["evidence_id"],
            "evidence_scope": (
                "explicit_page" if page is not None else "instrument_page_candidate"
            ),
            "review_status": "source_reviewed_by_assistant",
        }
    )


def header(key, fields="date|time|location|gender|age", page=None):
    for field in fields.split("|"):
        realm = (
            "P"
            if field
            in ("gender", "sex", "age", "height", "weight", "hometown", "residence")
            else "A"
        )
        kind = (
            "bin"
            if field in ("gender", "sex")
            else (
                "num"
                if field in ("age", "height", "weight")
                else field if field in ("date", "time") else "text"
            )
        )
        q(
            key,
            "header." + field,
            field.capitalize(),
            realm,
            kind,
            "Male|Female" if kind == "bin" else None,
            page=page,
            notes="Header label transcribed with normalized capitalization; unit remains unspecified unless printed.",
        )


def study(
    key,
    city,
    country,
    sites,
    count,
    dates,
    times,
    pages,
    *,
    season=None,
    design="field survey",
    count_unit="survey sites",
    notes=None,
):
    # Raw summaries preserve the reporting precision. Dates are normalized later only
    # where the source supplies complete unambiguous calendar dates.
    PAPERS[key]["study"] = {
        "cities": city,
        "countries": country,
        "sites": sites,
        "site_count": count,
        "site_count_unit": count_unit,
        "fieldwork_dates_verbatim": dates,
        "survey_time_windows_verbatim": times,
        "seasons": season,
        "study_design": design,
        "source_attachment_key": MANIFEST[key].get("main_attachment_key"),
        "evidence_pages": pages,
        "notes": notes,
        "review_status": "source_reviewed_by_assistant",
    }


def issue(key, text):
    PAPERS[key]["issues"].append(text)


def pilot():
    for paper in PILOT["papers"]:
        key = p(
            paper["paper_id"],
            "Questionnaire transcription carried forward from the source-reviewed five-paper pilot.",
        )
        for question in paper["questions"]:
            old = question
            suffix = old["evidence_id"].rsplit("-p", 1)[-1]
            old_page = int(suffix) if suffix.isdigit() else None
            e = next(
                (
                    row
                    for row in MANIFEST[key]["form_evidence"]
                    if old_page and row.get("pdf_page") == old_page
                ),
                MANIFEST[key]["form_evidence"][0],
            )
            PAPERS[key]["questions"].append(
                {
                    "question_id": old["question_id"],
                    "source_label": old["source_label"],
                    "item_order": old["item_order"],
                    "text_verbatim": old["text_verbatim"],
                    "subitem_label": old["subitem_label"],
                    "group_label": old["group_id"],
                    "primary_category": old["primary_category"],
                    "secondary_categories": old["secondary_categories"],
                    "response_type": old["response_type"],
                    "response_cardinality": old["response_cardinality"],
                    "scale_points": old["scale_points"],
                    "scale_min": old["scale_min"],
                    "scale_max": old["scale_max"],
                    "unit": old["unit"],
                    "conditional_on": old["conditional_on"],
                    "notes": old["notes"],
                    "word_blocks": old["word_blocks"],
                    "options": [
                        {
                            "label": o["label_verbatim"],
                            "source_code": o["source_code"],
                            "option_order": i + 1,
                        }
                        for i, o in enumerate(old["options"])
                    ],
                    "evidence_id": e["evidence_id"],
                    "review_status": "source_reviewed_by_assistant",
                    "scale_resolution": old["scale_resolution"],
                    "instructions": old["instructions"],
                    "collection_method": old["collection_method"],
                    "time_reference": old["time_reference"],
                    "wording_status": old.get("wording_origin"),
                    "source_region": old.get("source_region"),
                    "cardinality_basis": old.get("cardinality_basis"),
                }
            )
    for old in PILOT["quality_issues"]:
        PAPERS[old["paper_id"]]["issues"].append(
            old["detail"] + " " + old["disposition"]
        )


def batch01():
    k = p("B2IM6DEP", "Instrument extract contains source questions 20 and 22 only.")
    q(
        k,
        "20",
        "What is the most unpleasant weather parameter at this moment?",
        "E",
        "single",
        "Temperature|Humidity|Solar radiation|Wind|None",
        list("abcde"),
    )
    for component in ["Temperature", "Humidity", "Solar radiation", "Wind", "None"]:
        q(
            k,
            "22." + component,
            "Do you think the weather conditions would improve if you could change the following meteorological parameters:",
            "T" if component == "Temperature" else "E",
            "ord",
            "Much lower|Lower|The same|Higher|Much higher",
            sub=component,
            group="22",
            notes="Source prints a None row in this preference matrix; retained.",
        )
    study(
        k,
        "Lisbon",
        "Portugal",
        ["Parque das Nações (Expo)", "Belém"],
        2,
        "12 March–12 November 2006; 3–4 February and 21–22 July 2007; Table 1 lists 11 fieldwork dates",
        None,
        [2, 3, 4],
        season="spring, summer, autumn, winter",
    )
    k = p(
        "KS9Q7E4P",
        "Two-page questionnaire is reproduced in Online Resource 1; the supplementary image was visually inspected.",
    )
    header(k, "location|date|time")
    q(k, "header.number", "No.", "A", "text")
    q(
        k,
        "1",
        "What is your sun preference at this moment?",
        "E",
        "single",
        "Prefer more sun|No change|Prefer more shade|N/A",
        [1, 2, 3, 4],
    )
    q(
        k,
        "2",
        "How would you describe the wind situation at the moment?",
        "E",
        "ord",
        "Very windy|Unlabelled intermediate position|Unlabelled intermediate position|Unlabelled intermediate position|Calm",
        [1, 2, 3, 4, 5],
        notes="Intermediate positions carry printed numeric codes only.",
    )
    q(
        k,
        "3",
        "How would you prefer the wind situation to be at the moment?",
        "E",
        "ord",
        "Prefer more wind|No change|Prefer less wind",
        [1, 2, 3],
    )
    q(
        k,
        "4",
        "What do you think of humidity at this moment?",
        "E",
        "ord",
        "Damp|Unlabelled intermediate position|Unlabelled intermediate position|Unlabelled intermediate position|Dry",
        [1, 2, 3, 4, 5],
    )
    q(
        k,
        "5",
        "At the moment, do you find the weather to be:",
        "T",
        "ord",
        "Cold|Cool|Neither cool nor warm|Warm|Hot",
        [1, 2, 3, 4, 5],
    )
    q(
        k,
        "6",
        "Would you like it to be:",
        "T",
        "ord",
        "Cooler|No Change|Warmer",
        [1, 2, 3],
    )
    q(
        k,
        "7",
        "With regard to the overall weather conditions here, do you feel comfortable at this moment?",
        "T",
        "bin",
        "Yes|No",
        [1, 2],
    )
    q(
        k,
        "8",
        "What would you do if it gets warmer/cooler?",
        "B",
        "choice",
        "Change place|Clothes on|Clothes off|Hot drink|Cold drink|Nothing/Don’t know|Other",
        [1, 2, 3, 4, 5, 6, 7],
    )
    q(k, "8.other", "Other", "B", "text", condition="Other selected")
    q(
        k,
        "9",
        "Did you live in an area with similar climate to this during your childhood?",
        "P",
        "bin",
        "Yes|No",
        [1, 2],
    )
    q(
        k,
        "9.climate",
        "If not, what was the climate there?",
        "P",
        "single",
        "Yes|No, cooler/colder|No, warmer/hotter",
        [1, 2, 3],
        condition="Childhood climate question",
        notes="Yes is also printed in the follow-up; retained.",
    )
    q(
        k,
        "10",
        "Where do you spend most of your time during the weekdays?",
        "B",
        "single",
        "Indoors|Equally between both|Outdoors",
        [1, 2, 3],
    )
    q(
        k,
        "11",
        "Do you think that today’s weather is typical for this time of the year?",
        "E",
        "bin",
        "Yes|No",
        [1, 2],
    )
    q(
        k,
        "11.expected",
        "If no, what do you think it should be like?",
        "E",
        "ord",
        "Cooler/colder|Warmer/hotter",
        [1, 2],
        condition="No to typical weather",
    )
    q(
        k,
        "12",
        "How often do you use this place? At least once",
        "B",
        "single",
        "Every day|Every Week|Every Month|Rarely|First time",
        [1, 2, 3, 4, 5],
    )
    q(k, "13", "Do you live or work in this area?", "P", "bin", "No|Yes", [1, 2])
    q(
        k,
        "13.duration",
        "For how long?",
        "P",
        "ord",
        "<1 year|1 to 2 years|2 to 3 years|3 to 5 years|5 to 10 years|>10 years",
        [1, 2, 3, 4, 5, 6],
        condition="Lives/works in area",
    )
    q(
        k,
        "14",
        "What is the main reason for your being in this place?",
        "B",
        "choice",
        "Waiting|Break|Passing by|Going out/enjoying the place|Walking dog|Other",
        [1, 2, 3, 4, 5, 6],
        notes="Source labels this Open question despite printed alternatives.",
    )
    q(k, "14.other", "Other", "B", "text", condition="Other selected")
    q(
        k,
        "15",
        "Why did you choose this specific place to be in?",
        "E",
        "choice",
        "Sun|Shade|Accessibility|Availability|Landscape|Other",
        [1, 2, 3, 4, 5, 6],
        notes="Source labels this Open question despite printed alternatives.",
    )
    q(k, "15.other", "Other", "E", "text", condition="Other selected")
    for label, text in [
        ("16", "For how long did you already stay in this place?"),
        ("17", "For how long do you think you will stay?"),
    ]:
        q(
            k,
            label,
            text,
            "B",
            "ord",
            "<15 min ago|15–30 min|30–45 min|45–60 min|60–90 min|>90 min",
            [1, 2, 3, 4, 5, 6],
            notes="Source labels Open question but displays duration bins.",
        )
    q(
        k,
        "18",
        "Where were you just before coming here?",
        "B",
        "bin",
        "Indoors|Outdoors",
        [1, 2],
    )
    q(
        k,
        "19",
        "How long ago were you in an air-conditioned space (including vehicles)?",
        "B",
        "ord",
        "<15 min ago|15–30 min|30–45 min|45–60 min|60–90 min|>90 min",
        [1, 2, 3, 4, 5, 6],
    )
    q(
        k,
        "20.interest",
        "How do you experience this place just now?",
        "E",
        "ord",
        "Boring|Unlabelled intermediate position|Unlabelled intermediate position|Unlabelled intermediate position|Interesting",
        [1, 2, 3, 4, 5],
        sub="Interest",
    )
    q(
        k,
        "20.attractive",
        "How do you experience this place just now?",
        "E",
        "ord",
        "Attractive|Unlabelled intermediate position|Unlabelled intermediate position|Unlabelled intermediate position|Unattractive",
        [1, 2, 3, 4, 5],
        sub="Attractiveness",
    )
    for label, text in [
        ("21", "What do you like the most in this place?"),
        ("22", "What do you not like the most in this place?"),
    ]:
        q(k, label, text, "E", "text")
    q(
        k,
        "23",
        "Do you prefer to change your position in this place?",
        "B",
        "single",
        "Yes|Does not matter|No",
        [1, 2, 3],
    )
    q(
        k,
        "23.reason",
        "If yes, what is the reason?",
        "B",
        "text",
        condition="Wishes to change position",
    )
    q(
        k,
        "24",
        "What do you do for living?",
        "P",
        "single",
        "Full/part-time employee|Student in college|Student not in college|None at the moment|Self-employed|Other",
        [1, 2, 3, 4, 5, 6],
    )
    q(
        k,
        "25",
        "Your educational level is:",
        "P",
        "ord",
        "Basic|High school|College|University",
        [1, 2, 3, 4],
    )
    q(
        k,
        "26",
        "How well would you say you are managing financially these days?",
        "P",
        "ord",
        "Living comfortably|Doing alright|Just about getting by|Finding it quite difficult|Finding it very difficult",
        [1, 2, 3, 4, 5],
    )
    q(k, "end_time", "End time", "A", "time")
    q(k, "surface_temperature", "Surface temperature", "A", "num")
    q(
        k,
        "obs.exposure",
        "Interviewee has been sitting in:",
        "E",
        "single",
        "Shade|Sun|Moving",
        [1, 2, 3],
    )
    q(k, "obs.gender", "Gender", "P", "bin", "Male|Female", [1, 2])
    q(
        k,
        "obs.seat",
        "Where is he/she sitting?",
        "B",
        "single",
        "Bench|Ground|Grass|Other",
        [1, 2, 3, 4],
    )
    q(
        k,
        "obs.age",
        "Age group",
        "P",
        "ord",
        "<18|18–24|25–34|35–44|45–54|55–64|>65",
        [1, 2, 3, 4, 5, 6, 7],
    )
    q(
        k,
        "obs.eating",
        "Eating / Drinking in the last 10 min",
        "B",
        "choice",
        "Eating|Hot drink|Cold drink|Nothing",
        [1, 2, 3, 4],
    )
    q(
        k,
        "obs.activity",
        "Activity in the last 10 mins",
        "B",
        "single",
        "Lying|Sitting|Standing|Walking|Running",
        [1, 2, 3, 4, 5],
    )
    q(k, "obs.company", "Interviewee:", "S", "bin", "Alone|With others", [1, 2])
    q(
        k,
        "obs.clothes",
        "Clothing",
        "B",
        "multi",
        "Trousers|Skirt|Dress|Sweater|Jacket|Coat|Shirt|T-shirt|Vest",
        [1, 2, 3, 4, 5, 6, 7, 8, 9],
    )
    q(
        k,
        "obs.clothes_length",
        "Clothing length",
        "B",
        "single",
        "Long|Medium|Short",
        [1, 2, 3],
    )
    q(
        k,
        "obs.clothes_weight",
        "Sweater / jacket weight",
        "B",
        "bin",
        "Thick|Light",
        [1, 2],
    )
    q(
        k,
        "obs.sleeves",
        "Shirt / T-shirt / vest sleeves",
        "B",
        "single",
        "Long|Short|Sleeveless",
        [1, 2, 3],
    )
    q(
        k,
        "obs.local_men",
        "Local dress: Men",
        "B",
        "choice",
        None,
        notes="Printed local-dress alternatives remain unresolved in the small image. Previous tentative label readings were withdrawn.",
    )
    q(
        k,
        "obs.local_women",
        "Local dress: Women",
        "B",
        "choice",
        None,
        notes="Printed local-dress alternatives remain unresolved in the small image. Previous tentative label readings were withdrawn.",
    )
    q(k, "obs.footwear", "Footwear", "B", "bin", "Closed|Open", [1, 2])
    q(
        k,
        "obs.colour",
        "Colour of clothes",
        "B",
        "single",
        "Dark|Light|Medium",
        [1, 2, 3],
    )
    study(
        k,
        "Marrakech; Phoenix",
        "Morocco; USA",
        [
            "Al Koutoubia Garden",
            "Al Koutoubia Plaza",
            "Chaparral Park",
            "Tempe Beach Lake",
            "Tempe Market place",
        ],
        5,
        "Winter and summer field campaigns; supplement lists February/July/August for Marrakech and January/June/July for Phoenix, without an explicit year in the date table",
        "08:00–10:00; 12:00–14:00; afternoon windows vary by site and season (15:00–17:00 to 17:00–20:00)",
        [2, 3],
        season="winter and summer",
        notes="Detailed dates and site-specific times are in supplement Online Resource 4; do not use publication year as survey year.",
    )
    k = p(
        "A62F8D7S", "Only two displayed thermal-rating items are reproduced in Table 1."
    )
    q(
        k,
        "1",
        "Grading your hot and cold sensations from left to right on a scale, based on how you feel at the moment, draw a horizontal line with a red pen on the corresponding scale.",
        "T",
        "graphic",
        "Very cold|Cold|Cool|Slightly cool|Neutral|Slightly warm|Warm|Hot|Very hot",
        list(range(-4, 5)),
        minimum=-4,
        maximum=4,
    )
    q(
        k,
        "2",
        "Please tick the scale to indicate how you feel at the moment.",
        "T",
        "graphic",
        "Comfortable|Slightly uncomfortable|Uncomfortable|Very uncomfortable|Unbearable",
        [0, 1, 2, 3, 4],
        minimum=0,
        maximum=4,
    )
    study(
        k,
        "Wuhan",
        "China",
        ["Community outdoor activity center"],
        1,
        "17 September 2022",
        "08:00–12:00 and 14:00–18:00",
        [3, 4, 6],
        season="summer conditions",
        design="controlled outdoor experiment",
        notes="Protection and activity intensity identify experimental conditions within the center.",
    )
    k = p("JZ6MMJE2")
    header(k, "date|time|gender", page=4)
    q(k, "header.location", "Location", "E", "bin", "sun|shade")
    q(
        k,
        "1",
        "Age",
        "P",
        "ord",
        "<29|30–49|>50",
        notes="Preserve printed age-bin symbols; gaps/boundaries require clarification.",
    )
    q(
        k,
        "2",
        "How do you feel the current environment (single choice)",
        "T",
        "ord",
        "very cold|cold|a bit cold|neutral|a bit hot|hot|very hot",
    )
    q(
        k,
        "3",
        "You feel... (single choice)",
        "T",
        "ord",
        "uncomfortable|neutral|comfortable",
    )
    for sub, labels in [
        ("temperature", "colder|a bit colder|same|a bit hotter|hotter"),
        ("wind speed", "lower|a bit lower|same|a bit higher|higher"),
        ("humidity", "drier|a bit drier|same|a bit wetter|wetter"),
        ("sunshine", "weaker|a bit weaker|same|a bit stronger|stronger"),
    ]:
        q(
            k,
            "4." + sub,
            "You will be more comfortable if the environment (single choice for each)",
            "T" if sub == "temperature" else "E",
            "ord",
            labels,
            sub=sub,
            group="4",
        )
    q(
        k,
        "5",
        "Your purpose for this visit is (single choice)",
        "B",
        "single",
        "pass by|meet with friend|rest|exercise|others (please specify)",
    )
    q(
        k,
        "5.other",
        "others (please specify)",
        "B",
        "text",
        condition="Other visit purpose",
    )
    q(
        k,
        "6",
        "Were you in air-conditioned environment for the past 15 minutes? (single choice)",
        "B",
        "bin",
        "Y|N",
    )
    q(
        k,
        "7",
        "What is your activity for the past 15 minutes? (single choice)",
        "B",
        "single",
        "sports (intense)|sports (medium)|sports (low)|sitting|standing|walking",
    )
    q(
        k,
        "8",
        "How long have you been here (single choice)",
        "B",
        "ord",
        "<15 min|15–30 min|30–60 min|>60 min",
    )
    q(
        k,
        "9",
        "You choose this place because (multiple choices)",
        "E",
        "multi",
        "convenient|quiet|good air|good scene|safe|thermal comfort|others",
    )
    q(
        k,
        "10",
        "Are you a more urban person (enjoying streets, shops, air-conditioning) or a more natural person (enjoying parks, grass and trees)?",
        "P",
        "ord",
        "Natural|a bit natural|neutral|a bit urban|urban",
    )
    q(
        k,
        "11",
        "How long have you been in Shanghai?",
        "P",
        "ord",
        "<1 month|1–3 month|3–6 month|0.5–1 year|1–3 years|>3 years",
    )
    study(
        k,
        "Shanghai",
        "China",
        ["Central square in Zhongshan Park"],
        1,
        "4 and 14 November 2014; 23 December 2014; 8 and 10 January 2015",
        "Starts 10:00; ends 14:00–15:00 depending on attendance; 12:00–13:00 excluded",
        [2, 3, 4, 5],
        season="autumn and winter",
        notes="Two micro-meteorological station positions A/B; these are measurement positions within one square.",
    )
    k = p(
        "IGG4EA8G",
        "Figure 2 shows phone screenshots; complete scale wording is explicitly reported in methods, PDF pages 3–4.",
    )
    header(k, "date|time|location")
    q(k, "personal.name", "Name", "P", "text")
    q(
        k,
        "personal.health",
        "Health condition",
        "H",
        "unresolved",
        notes="Methods identifies health screening. Exact question, response format and alternatives remain unresolved.",
    )
    q(
        k,
        "personal.activity",
        "Activity level",
        "B",
        "choice",
        None,
        notes="Activity checklist mentioned in methods; exact alternatives unavailable in displayed screenshot.",
    )
    q(
        k,
        "personal.clothes",
        "Clothing level",
        "B",
        "choice",
        None,
        notes="Garment selection mentioned in methods; exact alternatives unavailable in displayed screenshot.",
    )
    q(
        k,
        "sensation",
        "Thermal sensation vote",
        "T",
        "ord",
        "unbearably cold|very cold|cold|cool|slightly cool|neutral|slightly warm|warm|hot|very hot|unbearably hot",
        list(range(-5, 6)),
    )
    q(
        k,
        "comfort",
        "Thermal comfort vote",
        "T",
        "ord",
        "very uncomfortable|uncomfortable|slightly uncomfortable|neutral|slightly comfortable|comfortable|very comfortable",
        list(range(-3, 4)),
    )
    for sub in ["Ta", "RH", "Va", "G"]:
        q(
            k,
            "preference." + sub,
            "Preference votes",
            "T" if sub == "Ta" else "E",
            "ord",
            "decrease|no change|increase",
            sub=sub,
            notes="Construct label summarized from methods p4. Original complete prompt is unavailable in the screenshot.",
        )
    q(
        k,
        "importance",
        "Importance ranking",
        "E",
        "rank",
        "Ta|RH|Va|G",
        notes="Methods p4 specifies descending order of importance for thermal sensation. Prompt is a methods-derived construct label.",
    )
    study(
        k,
        "Harbin",
        "China",
        [
            "Harbin Institute of Technology city-center campus, route from dormitory to educational-building square"
        ],
        1,
        "28 April 2016–27 April 2017; winter vacation excluded",
        "07:00–09:00; 11:00–13:00; 17:00–18:00",
        [3, 4, 6],
        season="spring, summer, autumn, winter",
        design="year-long tracking survey",
        notes="One campus route, approximately 15 minutes. Preference and ranking definitions are given in methods p4.",
    )
    issue(
        k,
        "Phone screenshot limits complete field and option recovery. Preference/ranking labels and complete scales use this paper’s methods p4.",
    )


def main():
    pilot()
    batch01()
    import importlib

    for number in range(2, 8):
        module = importlib.import_module(f"curation_batch{number:02}")
        module.run((p, q, study, issue, header))
    from curation_additional_instruments import run as add_instruments
    from curation_quality import finalize

    add_instruments((p, q, study, issue, header), PAPERS)
    finalize(PAPERS, MANIFEST)
    write = {
        "schema_version": "2.0.0",
        "papers": list(PAPERS.values()),
        "categories": {
            **PILOT["categories"],
            "psychological": "Mood, emotion, restoration, cognitive state and affect.",
            "social": "Companionship and interpersonal context.",
        },
    }
    (OUT / "data/curated-full.json").write_text(
        json.dumps(write, ensure_ascii=False, indent=2) + "\n"
    )
    print(
        "CURATED",
        len(PAPERS),
        "QUESTIONS",
        sum(len(p["questions"]) for p in PAPERS.values()),
    )


if __name__ == "__main__":
    main()
