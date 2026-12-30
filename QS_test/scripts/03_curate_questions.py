"""Create the five-paper pilot transcription from reviewed questionnaire evidence.

Date 2026-12-30. Inputs sources/manifest.json, rendered forms, native text and OCR.
Output data/curated-questionnaires.json. Question wording and option ordering were
checked visually against each instrument. Re-running reproduces the same records.
"""

import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]
CATEGORIES = {
    "thermal": "Thermal sensation, comfort, acceptability and temperature preferences or evaluations.",
    "environmental": "Perception, preference, evaluation or observation of environmental attributes other than air temperature or overall thermal state, including wind, humidity, solar radiation, aesthetics, acoustics, facilities and landscape.",
    "personal": "Respondent demographics, anthropometry, residence history, hometown and health characteristics.",
    "behavioural": "Clothing, activities, travel, prior exposures and intended adaptive actions.",
    "health": "Illness or medical-condition checklist, used as a secondary category alongside personal.",
    "administrative": "Survey date/time/location, interviewer identity, identifiers, eligibility and survey control.",
}
TYPE_NOTES = {
    "binary": "Two mutually exclusive response alternatives, including non-yes/no alternatives.",
    "single_choice": "Nominal or grouped numeric alternatives with one intended selection.",
    "multiple_choice": "Checklist supporting concurrent responses. Explicit instruction or semantic inference is recorded.",
    "categorical_choice_unspecified": "Closed alternatives whose permitted number of selections is unstated.",
    "ordinal_scale": "Ordered verbal categories or bins. Scale points count the discrete alternatives.",
    "likert_scale": "Agreement/disagreement or evaluative Likert-type categories. The construct distinguishes attitude from sensation.",
    "graphic_rating_scale": "Line with anchors and intermediate tick marks. Anchors are stored as options and scale_points is null when discrete scoring is unconfirmed.",
    "open_text": "Free text, including fill-in fields and conditional Other answers.",
    "open_numeric": "Unbounded numeric entry. Source units are stored only when printed.",
    "date": "Survey date entry with the printed format recorded.",
    "time": "Survey time entry with the printed format recorded.",
}
PAPERS = {}
ISSUES = []


def option(label, code=None, *, group=None, text=False, anchor=False, notes=None):
    return {
        "label_verbatim": label,
        "source_code": str(code) if code is not None else None,
        "numeric_code": (
            float(code)
            if code is not None
            and str(code)
            .replace(".", "", 1)
            .replace("-", "", 1)
            .replace("+", "", 1)
            .isdigit()
            else None
        ),
        "code_status": "printed" if code is not None else "not_printed",
        "option_group": group,
        "requires_text": int(text),
        "is_anchor": int(anchor),
        "notes": notes,
    }


def options(labels, codes=None, **kwargs):
    if codes is None:
        codes = [None] * len(labels)
    assert len(labels) == len(codes)
    return [
        option(label, code, **kwargs) for label, code in zip(labels, codes, strict=True)
    ]


def paper(key, title, version="Published English-language questionnaire"):
    PAPERS[key] = {
        "paper_id": key,
        "instrument_id": key + "-instrument",
        "instrument_title": title,
        "language": "en",
        "version_description": version,
        "questions": [],
        "groups": [],
    }
    return key


def group(key, label, stem, instructions=None):
    value = {
        "group_id": f"{key}-{label}",
        "source_label": label,
        "stem": stem,
        "instructions": instructions,
    }
    PAPERS[key]["groups"].append(value)
    return value["group_id"]


def question(
    key,
    label,
    text,
    category,
    construct,
    response,
    *,
    opts=None,
    group_id=None,
    subitem=None,
    cardinality=None,
    basis=None,
    unit=None,
    when=None,
    condition=None,
    notes=None,
    origin="verbatim",
    method="respondent",
    points=None,
    minimum=None,
    maximum=None,
    resolution=None,
    instructions=None,
    blocks=None,
    secondary=None,
    region=None,
):
    all_options = opts or []
    if cardinality is None:
        cardinality = (
            "open"
            if response in {"open_text", "open_numeric", "date", "time"}
            else "single"
        )
    if basis is None:
        basis = (
            "Printed blank field"
            if cardinality == "open"
            else "Scale or categorical item implies one response; explicit selection count unstated"
        )
    if points is None and response in {"ordinal_scale", "likert_scale"}:
        points = len(all_options)
    value = {
        "question_id": f"{key}-{label}",
        "item_order": len(PAPERS[key]["questions"]) + 1,
        "source_label": label,
        "text_verbatim": text,
        "subitem_label": subitem,
        "group_id": group_id,
        "construct": construct,
        "response_type": response,
        "response_cardinality": cardinality,
        "cardinality_basis": basis,
        "scale_points": points,
        "scale_min": minimum,
        "scale_max": maximum,
        "scale_resolution": resolution,
        "unit": unit,
        "collection_method": method,
        "time_reference": when,
        "conditional_on": condition,
        "instructions": instructions,
        "word_blocks": blocks,
        "wording_origin": origin,
        "review_status": "source_checked_by_assistant",
        "notes": notes,
        "source_region": region,
        "primary_category": category,
        "secondary_categories": secondary or [],
        "options": all_options,
    }
    PAPERS[key]["questions"].append(value)
    return value["question_id"]


def issue(
    key, label, kind, detail, disposition, status="documented", severity="warning"
):
    ISSUES.append(
        {
            "issue_id": f"issue-{len(ISSUES)+1:03}",
            "paper_id": key,
            "question_id": f"{key}-{label}" if label else None,
            "issue_type": kind,
            "detail": detail,
            "disposition": disposition,
            "status": status,
            "severity": severity,
        }
    )


def lau():
    key = paper("DLMGBCJP", "Outdoor Thermal Comfort Survey")
    for label, text, kind in [
        ("header.survey_no", "Survey No.", "open_text"),
        ("header.interviewer", "Name of Interviewer", "open_text"),
        ("header.location", "Location", "open_text"),
        ("header.date", "Date", "date"),
        ("header.time", "Start Time", "time"),
    ]:
        question(
            key,
            label,
            text,
            "administrative",
            label.split(".")[-1],
            kind,
            origin="field_label",
            method="interviewer",
        )
    question(
        key,
        "A",
        "Is the interviewee under direct sunlight?",
        "environmental",
        "direct_sun_exposure",
        "binary",
        opts=options(["Yes", "No"], [1, 2]),
        method="interviewer_observation",
        when="at interview",
        secondary=["thermal"],
    )
    question(
        key,
        "B",
        "What was the interviewee doing just before the interview?",
        "behavioural",
        "prior_activity",
        "single_choice",
        opts=options(["Sitting", "Standing", "Walking", "Exercise"], [1, 2, 3, 4]),
        method="interviewer_observation",
        when="just before interview",
    )
    question(
        key,
        "1",
        "Have you done this questionnaire before?",
        "administrative",
        "prior_survey_participation",
        "binary",
        opts=options(["Yes", "No"], [1, 2]),
        instructions="If the answer is “Yes”, the interview will be terminated.",
    )
    question(
        key,
        "2",
        "Have you been staying in Hong Kong in the past 6 months?",
        "personal",
        "residence_history",
        "binary",
        opts=options(["Yes", "No"], [1, 2]),
        when="past 6 months",
    )
    question(
        key,
        "3",
        "In the past 15 minutes, have you been to (or stayed in) indoor spaces with air-conditioning or heating system (including bus, taxi, minibus, etc)?",
        "behavioural",
        "recent_conditioned_space_exposure",
        "binary",
        opts=options(["Yes", "No"], [1, 2]),
        when="past 15 minutes",
        secondary=["thermal"],
    )
    q4 = options(
        [
            "Waiting for people or cars",
            "Resting",
            "Standing",
            "Sitting",
            "Working",
            "Grocery shopping",
            "Passing by",
            "Doing exercises",
        ],
        list(range(1, 9)),
    )
    q4.append(option("Others", 9, text=True))
    question(
        key,
        "4",
        "What were you doing in the past 15 minutes?",
        "behavioural",
        "recent_activity",
        "categorical_choice_unspecified",
        opts=q4,
        cardinality="unspecified",
        basis="Nine checkboxes; selection count unstated",
        when="past 15 minutes",
    )
    question(
        key,
        "4.other",
        "Others",
        "behavioural",
        "recent_activity_other",
        "open_text",
        condition="Question 4, Others selected",
        origin="field_label",
    )
    question(
        key,
        "5",
        "How are you feeling now in terms of thermal perception? (Thermal Sensation Vote)",
        "thermal",
        "thermal_sensation",
        "ordinal_scale",
        opts=options(
            [
                "Cold",
                "Cool",
                "Slightly Cool",
                "Neither Cold nor Hot",
                "Slightly Warm",
                "Warm",
                "Hot",
            ],
            [-3, -2, -1, 0, 1, 2, 3],
        ),
        minimum=-3,
        maximum=3,
        instructions="7-point scale from +3 to -3 according to the ASHRAE thermal sensation scale",
        when="now",
    )
    question(
        key,
        "6",
        "Do you find this environment...",
        "thermal",
        "thermal_comfort",
        "ordinal_scale",
        opts=options(
            [
                "Comfortable",
                "Slight uncomfortable",
                "Uncomfortable",
                "Very uncomfortable",
            ],
            [0, -1, -2, -3],
        ),
        minimum=-3,
        maximum=0,
        notes="Construct is interpreted from the questionnaire's thermal sequence; stem says environment.",
    )
    question(
        key,
        "7",
        "Please state how you would prefer it to be now.",
        "thermal",
        "temperature_preference",
        "ordinal_scale",
        opts=options(
            [
                "Much Cooler",
                "Cooler",
                "Slightly Cooler",
                "Neither Cooler nor Warmer",
                "Slightly Warner",
                "Warmer",
                "Much Warmer",
            ],
            [-3, -2, -1, 0, 1, 2, 3],
        ),
        minimum=-3,
        maximum=3,
        when="now",
        notes="Positive-one label appears as Slightly Warner in the printed form; preserved without correction.",
    )
    question(
        key,
        "8",
        "On a personal level, this environment is for me...",
        "thermal",
        "thermal_acceptability",
        "binary",
        opts=options(
            [
                "Acceptable rather than unacceptable",
                "Unacceptable rather than acceptable",
            ],
            [0, 1],
        ),
        notes="Thermal construct interpreted from adjacent thermal questions; no numeric harmonization.",
    )
    agree = options(
        ["Strongly Disagree", "Disagree", "Neutral", "Agree", "Strongly Agree"],
        [-2, -1, 0, 1, 2],
    )
    question(
        key,
        "9",
        "Do you agree that it is aesthetically pleasing (or beautiful) here?",
        "environmental",
        "aesthetic_evaluation",
        "likert_scale",
        opts=agree,
        minimum=-2,
        maximum=2,
    )
    question(
        key,
        "10",
        "Do you agree that it is quiet/calm here?",
        "environmental",
        "acoustic_evaluation",
        "likert_scale",
        opts=agree,
        minimum=-2,
        maximum=2,
    )
    question(
        key,
        "11",
        "Age of the interviewee",
        "personal",
        "age",
        "open_numeric",
        origin="field_label",
    )
    question(
        key,
        "12",
        "Sex of the interviewee",
        "personal",
        "sex",
        "single_choice",
        opts=options(["Male", "Female", "Preferred not to be revealed"], [1, 2, 3]),
        origin="field_label",
    )
    gid = group(key, "13_14", "Height and weight of the interviewee")
    question(
        key,
        "13_14.height",
        "Height and weight of the interviewee",
        "personal",
        "height",
        "open_numeric",
        group_id=gid,
        subitem="Height (printed blank 19)",
        unit="cm",
        origin="shared_stem_subitem",
    )
    question(
        key,
        "13_14.weight",
        "Height and weight of the interviewee",
        "personal",
        "weight",
        "open_numeric",
        group_id=gid,
        subitem="Weight (printed blank 20)",
        unit="kg",
        origin="shared_stem_subitem",
    )
    issue(
        key,
        "7",
        "printed_wording",
        "The +1 preference label reads Slightly Warner.",
        "Preserved source wording and numeric code; interpretation remains slightly warmer.",
    )
    issue(
        key,
        "13_14.height",
        "source_numbering",
        "Combined item 13/14 has blanks printed 19 and 20.",
        "Stored semantic height/weight subitems while retaining both printed numbering references.",
    )
    issue(
        key,
        "4",
        "selection_count_unstated",
        "The activity item displays checkboxes without a maximum selection count.",
        "Stored cardinality unspecified and a separate conditional Other field.",
    )


def ma():
    key = paper(
        "XD6VK9K3",
        "Outdoor thermal comfort questionnaire for the elderly",
        "Published English translation of the original Chinese questionnaire, Figure 4",
    )
    for label, text, category, construct, kind, unit in [
        (
            "header.location",
            "Location",
            "administrative",
            "survey_location",
            "open_text",
            None,
        ),
        ("header.time", "Time", "administrative", "survey_time", "time", None),
        (
            "header.residence",
            "Length of time living locally",
            "personal",
            "residence_duration",
            "open_text",
            None,
        ),
        ("header.hometown", "Hometown", "personal", "hometown", "open_text", None),
        ("header.age", "Age", "personal", "age", "open_numeric", None),
        ("header.height", "Height", "personal", "height", "open_numeric", None),
        ("header.weight", "Weight", "personal", "weight", "open_numeric", None),
    ]:
        question(
            key, label, text, category, construct, kind, unit=unit, origin="field_label"
        )
    question(
        key,
        "header.sex",
        "Biological sex",
        "personal",
        "sex",
        "binary",
        opts=options(["Male", "Female"]),
        origin="field_label",
    )
    clothes = [
        option(label, group=part)
        for part, labels in [
            (
                "Upper Body",
                [
                    "Sleeveless Vest",
                    "Short-sleeve T-shirt",
                    "Long-sleeve T-shirt",
                    "Jacket/Coat",
                ],
            ),
            (
                "Lower Body",
                ["Shorts", "Straight trousers(thin)", "Short skirts", "Long skirts"],
            ),
            ("Dress", ["Short-sleeve dress", "Long-sleeve dress"]),
            ("Feet", ["Socks", "Shoes", "Boots"]),
            ("Others", ["Hat"]),
        ]
        for label in labels
    ]
    question(
        key,
        "1",
        "Please tick the clothing combination you are wearing at this moment:",
        "behavioural",
        "clothing",
        "multiple_choice",
        opts=clothes,
        cardinality="multiple",
        basis="Printed clothing-combination checklist implies concurrent garments",
        when="at this moment",
    )
    question(
        key,
        "1.other",
        "If you wear other clothes, please specify:",
        "behavioural",
        "clothing_other",
        "open_text",
        condition="Other clothing present",
    )
    question(
        key,
        "2",
        "Your major activities in the past 20 min:",
        "behavioural",
        "recent_activity",
        "categorical_choice_unspecified",
        opts=options(
            [
                "Jogging, fast running, ball sports, etc.",
                "Square dancing, brisk walking, using fitness equipment, cycling, etc.",
                "Walking, tai chi, dancing, fishing, singing, etc.",
                "Standing",
                "Siting",
            ],
            [1, 2, 3, 4, 5],
        ),
        cardinality="unspecified",
        basis="Grouped activity categories; number of permitted selections unstated",
        when="past 20 min",
    )
    instr = "Please vote according to your actual feeling at this moment, and mark on the corresponding scale, as shown in the figure below."
    question(
        key,
        "3",
        "Please describe your current thermal sensation:",
        "thermal",
        "thermal_sensation",
        "graphic_rating_scale",
        opts=options(
            [
                "Cold",
                "Cool",
                "Slightly cool",
                "Neutral",
                "Slightly warm",
                "Warm",
                "Hot",
            ],
            [-3, -2, -1, 0, 1, 2, 3],
            anchor=True,
        ),
        minimum=-3,
        maximum=3,
        resolution="Line with minor ticks and a marked example; permitted score increment unstated",
        instructions=instr,
        when="at this moment",
    )
    question(
        key,
        "4",
        "Please describe your thermal comfort level:",
        "thermal",
        "thermal_comfort",
        "graphic_rating_scale",
        opts=options(["Discomfort", "Neutral", "Comfort"], [-1, 0, 1], anchor=True),
        minimum=-1,
        maximum=1,
        resolution="Line with intermediate ticks and a marked example; discrete three-point scoring unconfirmed",
        instructions=instr,
    )
    gid = group(
        key, "5", "How would you prefer the following meteorological parameters to be?"
    )
    for label, construct, category, labels in [
        (
            "Air Temperature",
            "temperature_preference",
            "thermal",
            ["Warmer", "No change", "Cooler"],
        ),
        (
            "Relative Humidity",
            "humidity_preference",
            "environmental",
            ["More humid", "No change", "Less humid"],
        ),
        (
            "Wind Speed",
            "wind_preference",
            "environmental",
            ["More air movement", "No change", "Less air movement"],
        ),
        (
            "Solar Radiation",
            "solar_preference",
            "environmental",
            ["More sun", "No change", "More shade"],
        ),
    ]:
        question(
            key,
            "5." + construct,
            "How would you prefer the following meteorological parameters to be?",
            category,
            construct,
            "ordinal_scale",
            opts=options(labels),
            group_id=gid,
            subitem=label,
            origin="shared_stem_subitem",
            secondary=["thermal"] if category == "environmental" else [],
        )
    question(
        key,
        "6",
        "Please describe your acceptable level for current thermal environment:",
        "thermal",
        "thermal_acceptability",
        "binary",
        opts=options(["Unacceptable", "Acceptable"]),
    )
    question(
        key,
        "7",
        "How do you feel satisfied with the current space?",
        "environmental",
        "space_satisfaction",
        "graphic_rating_scale",
        opts=options(
            ["Dissatisfied", "Moderate", "Satisfied"], [-1, 0, 1], anchor=True
        ),
        minimum=-1,
        maximum=1,
        resolution="Line with intermediate ticks and a marked example; discrete three-point scoring unconfirmed",
        instructions=instr,
    )
    gid = group(
        key,
        "8",
        "In the current season, when you feel cold/hot outdoors, without returning indoors, you will:",
    )
    for season, labels in [
        (
            "Cold",
            [
                "Moving to sunshine",
                "Adding clothing",
                "Taking exercise",
                "Drinking hot water",
            ],
        ),
        (
            "Hot",
            [
                "Moving to tree shade",
                "Moving to building shade",
                "Removing clothing",
                "Opening an umbrella",
                "Wearing hat",
                "Drinking water",
            ],
        ),
    ]:
        question(
            key,
            "8." + season.lower(),
            "In the current season, when you feel cold/hot outdoors, without returning indoors, you will:",
            "behavioural",
            "thermal_adaptive_actions",
            "multiple_choice",
            opts=options(labels),
            group_id=gid,
            subitem=season,
            origin="shared_stem_subitem",
            cardinality="multiple",
            basis="Concurrent adaptive actions are possible; inferred checklist cardinality",
            condition="When feeling " + season.lower() + " outdoors in current season",
            secondary=["thermal"],
        )
    question(
        key,
        "9",
        "Do you suffering from one or more of the following diseases:",
        "personal",
        "health_conditions",
        "multiple_choice",
        opts=options(
            [
                "Diabetes",
                "Cardiovascular diseases (hypertension, hyperlipidemia, coronary heart disease, heart disease, etc.)",
                "Respiratory diseases (asthma, cough, bronchitis, breathing difficulties, etc.)",
            ],
            [1, 2, 3],
        ),
        cardinality="multiple",
        basis="Printed one or more instruction",
        secondary=["health"],
        notes="No None option is printed; no additional response alternative introduced.",
    )
    issue(
        key,
        "4",
        "graphic_scale_resolution",
        "Comfort is drawn as a line with intermediate ticks, three labeled anchors and an example mark.",
        "Stored graphic rating scale with three anchors and null scale_points; minor ticks do not establish scoring increments.",
    )
    issue(
        key,
        "header.residence",
        "unit_unstated",
        "Local-residence duration has an unlabelled free-entry blank.",
        "Stored open text with null unit; no months/years assumption.",
    )
    issue(
        key,
        "header.height",
        "unit_unstated",
        "Height and weight fields have no printed units in Figure 4.",
        "Units remain null even though anthropometric units could be inferred.",
    )
    issue(
        key,
        "2",
        "printed_wording",
        "The final activity label is printed Siting.",
        "Retained the printed label; construct is activity.",
        severity="info",
    )


def xue():
    key = paper("NTXF2JYZ", "Outdoor Thermal Comfort Questionnaire")
    for label, text, category, construct, response in [
        ("header.date", "Date", "administrative", "survey_date", "date"),
        ("header.time", "Time", "administrative", "survey_time", "time"),
        (
            "header.location",
            "Location",
            "administrative",
            "survey_location",
            "open_text",
        ),
        ("header.age", "Age", "personal", "age", "open_numeric"),
        (
            "hometown",
            "Your hometown (City, Country):",
            "personal",
            "hometown",
            "open_text",
        ),
    ]:
        question(key, label, text, category, construct, response, origin="field_label")
    question(
        key,
        "header.gender",
        "Gender",
        "personal",
        "gender",
        "binary",
        opts=options(["Male", "Female"]),
        origin="field_label",
    )
    question(
        key,
        "residence",
        "How long have you lived in Shanghai?",
        "personal",
        "residence_duration",
        "ordinal_scale",
        opts=options(
            ["Less than 1 year", "1-3 years", "3-7 years", "More than 7 years"],
            ["A", "B", "C", "D"],
        ),
        unit="years",
        notes="Printed bins share the boundary value 3; preserve bin text.",
    )
    question(
        key,
        "activity",
        "Your current activity:",
        "behavioural",
        "current_activity",
        "categorical_choice_unspecified",
        opts=options(
            [
                "Exercising (Light)",
                "Exercising (Medium)",
                "Exercising (Heavy)",
                "Chatting (Standing)",
                "Chatting (Seated)",
                "Strolling",
                "Resting",
                "Attending Children",
            ],
            list("ABCDEFGH"),
        ),
        cardinality="unspecified",
        basis="Lettered activity alternatives; selection count unstated",
        when="current",
    )
    question(
        key,
        "clothing",
        "What are you wearing right now?",
        "behavioural",
        "clothing",
        "multiple_choice",
        opts=options(
            [
                "T-Shirt (Short sleeves)",
                "T-Shirt (Long sleeves)",
                "Shorts OR short skirt",
                "Long Pants OR long skirt",
                "Vest",
                "Sport Skirt",
                "Jacket",
            ],
            list("ABCDEFG"),
        ),
        cardinality="multiple",
        basis="Garment-list semantics imply concurrent selections; explicit count absent",
        when="right now",
    )
    question(
        key,
        "clothing.other",
        "If you are wearing other clothing, please indicate:",
        "behavioural",
        "clothing_other",
        "open_text",
        condition="Other clothing worn",
    )
    question(
        key,
        "thermal_sensation",
        "Please describe your current thermal sensation:",
        "thermal",
        "thermal_sensation",
        "ordinal_scale",
        opts=options(
            ["Cold", "Cool", "Slightly Cool", "Neutral", "Slightly Warm", "Warm", "Hot"]
        ),
        notes="Seven verbal cells; numeric codes are absent in the displayed form.",
    )
    stem = "How do you perceive the following meteorological parameters at this moment?"
    gid = group(key, "perception", stem)
    for label, construct, labels in [
        (
            "Wind Speed",
            "wind_sensation",
            [
                "Very weak",
                "Weak",
                "Slightly weak",
                "Neutral",
                "Slightly strong",
                "Strong",
                "Very strong",
            ],
        ),
        (
            "Humidity",
            "humidity_sensation",
            [
                "Very dry",
                "Weak",
                "Slightly dry",
                "Neutral",
                "Slightly damp",
                "Damp",
                "Very damp",
            ],
        ),
        (
            "Solar Radiation",
            "solar_sensation",
            [
                "Very weak",
                "Weak",
                "Slightly weak",
                "Neutral",
                "Slightly strong",
                "Strong",
                "Very strong",
            ],
        ),
    ]:
        question(
            key,
            "perception." + construct,
            stem,
            "environmental",
            construct,
            "ordinal_scale",
            opts=options(labels),
            group_id=gid,
            subitem=label,
            origin="shared_stem_subitem",
            when="at this moment",
            secondary=["thermal"],
            notes=(
                "Humidity second cell prints Weak; retained as a source anomaly."
                if label == "Humidity"
                else None
            ),
        )
    stem = "What are your preferences in regard to the following meteorological parameters:"
    gid = group(key, "preferences", stem)
    for label, construct, category, labels in [
        (
            "Temperature",
            "temperature_preference",
            "thermal",
            ["Higher", "Unchanged", "Lower"],
        ),
        (
            "Wind Speed",
            "wind_preference",
            "environmental",
            ["Stronger", "Unchanged", "Weaker"],
        ),
        (
            "Humidity",
            "humidity_preference",
            "environmental",
            ["Damper", "Unchanged", "Drier"],
        ),
        (
            "Solar Radiation",
            "solar_preference",
            "environmental",
            ["Stronger", "Unchanged", "Weaker"],
        ),
    ]:
        question(
            key,
            "preferences." + construct,
            stem,
            category,
            construct,
            "ordinal_scale",
            opts=options(labels),
            group_id=gid,
            subitem=label,
            origin="shared_stem_subitem",
            secondary=["thermal"] if category == "environmental" else [],
        )
    question(
        key,
        "comfort",
        "Please describe your overall comfort level:",
        "thermal",
        "thermal_comfort",
        "ordinal_scale",
        opts=options(
            [
                "Intolerable",
                "Very uncomfortable",
                "Uncomfortable",
                "Slightly uncomfortable",
                "Comfortable",
            ]
        ),
        notes="Thermal domain inferred from instrument context; source says overall comfort.",
    )
    issue(
        key,
        "perception.humidity_sensation",
        "source_label_anomaly",
        "The second humidity response cell is printed Weak between Very dry and Slightly dry.",
        "Kept Weak verbatim; no replacement with Dry.",
        status="needs_source_clarification",
    )
    issue(
        key,
        "residence",
        "overlapping_bins",
        "Residence-duration alternatives 1-3 and 3-7 years share 3.",
        "Kept source categories; numeric boundary harmonization deferred.",
    )
    issue(
        key,
        None,
        "native_text_missing",
        "Questionnaire is split into five raster image strips. Native PDF text returns surrounding prose and caption.",
        "Reconstructed source region from the full page and extracted options with OCR plus visual review.",
        status="resolved",
    )


def xiong():
    key = paper(
        "BFVKR4WF",
        "Questionnaire survey",
        "Table 3 questionnaire reproduced in the published paper",
    )
    question(
        key,
        "unnumbered.sensation",
        "How do you currently feel thermally?",
        "thermal",
        "thermal_sensation",
        "graphic_rating_scale",
        opts=options(
            [
                "Cold",
                "Cool",
                "Slightly cool",
                "Neutral",
                "Slightly warm",
                "Warm",
                "Hot",
            ],
            [-3, -2, -1, 0, 1, 2, 3],
            anchor=True,
        ),
        minimum=-3,
        maximum=3,
        resolution="Continuous-looking line with intermediate ticks; permitted scoring increment unstated",
    )
    question(
        key,
        "1",
        "What is your current thermal feeling?",
        "thermal",
        "thermal_comfort",
        "graphic_rating_scale",
        opts=options(
            [
                "Comfortable",
                "Just acceptable",
                "Slightly uncomfortable",
                "Uncomfortable",
            ],
            [0, 1, 2, 3],
            anchor=True,
        ),
        minimum=0,
        maximum=3,
        resolution="Line with minor ticks between four labeled anchors; discrete scoring unconfirmed",
    )
    question(
        key,
        "2",
        "What are you wearing currently?",
        "behavioural",
        "clothing_ensemble",
        "single_choice",
        opts=options(
            [
                "Short trousers and short (T-)shirt/skirt",
                "Long trousers and short (T-)shirt",
                "Long trousers and thin coat",
                "Long trousers and thick coat",
            ],
            [0.3, 0.5, 0.8, 1.0],
        ),
        unit="clo",
        notes="Option numbers are printed clothing-insulation values in clo, not category ranks.",
    )
    question(
        key,
        "3",
        "Please tell your gender.",
        "personal",
        "gender",
        "binary",
        opts=options(["M", "F"]),
    )
    gid = group(key, "4", "Please tell your body conditions and age")
    for field in ["Weight", "Height", "age"]:
        question(
            key,
            "4." + field.lower(),
            "Please tell your body conditions and age",
            "personal",
            field.lower(),
            "open_numeric",
            group_id=gid,
            subitem=field,
            origin="shared_stem_subitem",
            notes="No measurement unit printed in Table 3.",
        )
    question(
        key,
        "5",
        "What was your activity condition 10 m ago?",
        "behavioural",
        "prior_activity",
        "single_choice",
        opts=options(
            [
                "Steady sitting",
                "Steady standing",
                "Slightly walking",
                "Fast walking",
                "Running / Strong sports",
            ],
            [1.0, 1.4, 2.2, 3.0, 8.0],
        ),
        when="10 m ago (printed wording)",
        notes="Numeric activity values printed without a unit; source m is retained instead of expanding it.",
    )
    question(
        key,
        "6",
        "What change would you like to have in the campus to improve your thermal feeling?",
        "environmental",
        "landscape_modification_preference",
        "categorical_choice_unspecified",
        opts=options(
            [
                "More tree canopies",
                "More artificial canopies",
                "More non-canopying plants",
                "More water surfaces",
            ]
        ),
        cardinality="unspecified",
        basis="Four listed changes; permitted selection count unstated",
        secondary=["thermal"],
    )
    question(
        key,
        "7",
        "What is your current location?",
        "administrative",
        "survey_location",
        "single_choice",
        opts=options(
            [f"{letter}{number}" for number in range(1, 7) for letter in "ABC"]
        ),
        notes="Six printed triplets expanded into 18 site identifiers, preserving within-triplet order.",
    )
    gid = group(key, "8", "What is current time?")
    question(
        key,
        "8.time",
        "What is current time?",
        "administrative",
        "survey_time",
        "time",
        group_id=gid,
        subitem="time blanks",
        origin="shared_stem_subitem",
    )
    question(
        key,
        "8.date",
        "What is current time?",
        "administrative",
        "survey_date",
        "date",
        group_id=gid,
        subitem="dd mm yyyy",
        origin="shared_stem_subitem",
        instructions="dd mm yyyy",
    )
    issue(
        key,
        "unnumbered.sensation",
        "source_numbering",
        "Thermal-sensation prompt is unnumbered before question 1.",
        "Assigned a stable unnumbered label and retained source order.",
        severity="info",
    )
    issue(
        key,
        "7",
        "ocr_identifier_confusion",
        "OCR confuses B1 with BI and A5/B5 with AS/BS.",
        "Visually verified the 18 identifiers on the full source page and retained their literal labels.",
        status="resolved",
    )
    issue(
        key,
        None,
        "crop_incomplete",
        "Initial manually selected crop clipped the right edge and question 8.",
        "Expanded PDF region to x=110..486, y=56..495 points and reran both OCR layouts; inspected complete region.",
        status="resolved",
    )


def wang():
    key = paper(
        "WJIG5IUR",
        "Appendix Ⅰ questionnaire",
        "English-language Word supplement, Appendix I, parts 1–3",
    )
    for label, text, construct, response, unit, block in [
        ("part1.date", "Date:", "survey_date", "date", None, 3),
        ("part1.time", "Time:", "survey_time", "time", None, 4),
        ("part1.height", "Height(cm):", "height", "open_numeric", "cm", 5),
        ("part1.weight", "Weight(kg):", "weight", "open_numeric", "kg", 6),
    ]:
        question(
            key,
            label,
            text,
            "administrative" if response in {"date", "time"} else "personal",
            construct,
            response,
            unit=unit,
            blocks=[block],
            origin="field_label",
        )
    question(
        key,
        "part1.gender",
        "Gender:",
        "personal",
        "gender",
        "binary",
        opts=options(["Male", "Female"]),
        blocks=[7],
        origin="field_label",
    )
    question(
        key,
        "part1.age",
        "Age:",
        "personal",
        "age",
        "ordinal_scale",
        opts=options(["60-69", "70-79", "≥80"]),
        blocks=[8],
        origin="field_label",
    )
    question(
        key,
        "part1.location",
        "The current point you are in:",
        "administrative",
        "survey_location",
        "single_choice",
        opts=options(["S1", "S2", "L3", "L4", "M5", "I6"]),
        blocks=[9],
    )
    question(
        key,
        "part1.clothing",
        "The clothing you are wearing at this moment:",
        "behavioural",
        "clothing_adequacy",
        "ordinal_scale",
        opts=options(
            [
                "Appropriate attire",
                "slightly thicker clothing",
                "slightly thinner clothing",
            ]
        ),
        blocks=[10],
        when="at this moment",
        notes="Three ordered adequacy categories; printed order preserved with midpoint first.",
    )
    question(
        key,
        "part1.activity",
        "What is your activity for the past 15 minutes?",
        "behavioural",
        "prior_activity",
        "single_choice",
        opts=options(
            [
                "Static activity",
                "Low intensity activity",
                "Moderate intensity activity",
                "Intense activity",
            ]
        ),
        blocks=[11, 12],
        when="past 15 minutes",
    )
    question(
        key,
        "part2.sensation",
        "What is your current thermal sensation?",
        "thermal",
        "thermal_sensation",
        "ordinal_scale",
        opts=options(
            [
                "Very hot",
                "Hot",
                "Warm",
                "Slightly warm",
                "Neutral",
                "Slightly cool",
                "Cool",
                "Cold",
                "Very cold",
            ],
            [4, 3, 2, 1, 0, -1, -2, 3, -4],
        ),
        minimum=-4,
        maximum=4,
        blocks=[14, 15],
        notes="Cold is printed (3), duplicating Hot(3). Source code is preserved and explicitly flagged.",
    )
    question(
        key,
        "part2.comfort",
        "What is your current thermal comfort?",
        "thermal",
        "thermal_comfort",
        "ordinal_scale",
        opts=options(
            [
                "Comfortable",
                "Slightly comfortable",
                "Slightly uncomfortable",
                "Uncomfortable",
            ],
            [0, 1, 2, 3],
        ),
        minimum=0,
        maximum=3,
        blocks=[16, 17],
    )
    accept = options(
        [
            "Absolutely acceptable",
            "Acceptable",
            "Unacceptable",
            "Absolutely unacceptable",
        ],
        [1, 0.01, -0.01, -1],
    )
    question(
        key,
        "part2.acceptability",
        "What is your acceptable level for the current thermal environment?",
        "thermal",
        "thermal_acceptability",
        "ordinal_scale",
        opts=accept,
        minimum=-1,
        maximum=1,
        blocks=[18, 19],
    )
    stem = "How would you rate the various aspects of the thermal environment you are in at this time?"
    gid = group(key, "part2.aspect_acceptability", stem)
    for label, construct, category, block in [
        ("Wind speed", "wind_acceptability", "environmental", 21),
        ("Solar radiation", "solar_acceptability", "environmental", 22),
        ("Air temperature", "temperature_acceptability", "thermal", 23),
        ("Humidity", "humidity_acceptability", "environmental", 24),
    ]:
        question(
            key,
            "part2." + construct,
            stem,
            category,
            construct,
            "ordinal_scale",
            opts=accept,
            group_id=gid,
            subitem=label,
            origin="shared_stem_subitem",
            minimum=-1,
            maximum=1,
            blocks=[20, block],
            secondary=["thermal"] if category == "environmental" else [],
        )
    stem = "What is your preference for current meteorological parameters?"
    gid = group(key, "part2.preferences", stem)
    for label, construct, category, labels, block in [
        (
            "Air temperature",
            "temperature_preference",
            "thermal",
            ["Warmer", "No change", "Cooler"],
            26,
        ),
        (
            "Relative humidity",
            "humidity_preference",
            "environmental",
            ["Wetter", "No change", "Drier"],
            27,
        ),
        (
            "Wind speed",
            "wind_preference",
            "environmental",
            ["Higher", "No change", "Lower"],
            28,
        ),
        (
            "Solar radiation",
            "solar_preference",
            "environmental",
            ["Stronger", "No change", "Weaker"],
            29,
        ),
    ]:
        question(
            key,
            "part2." + construct,
            stem,
            category,
            construct,
            "ordinal_scale",
            opts=options(labels, [1, 0, -1]),
            group_id=gid,
            subitem=label,
            origin="shared_stem_subitem",
            minimum=-1,
            maximum=1,
            blocks=[25, block],
            secondary=["thermal"] if category == "environmental" else [],
        )
    for label, text, construct, blocks in [
        (
            "part3.facilities",
            "What is your evaluation of the facilities in the current environment?",
            "facilities_evaluation",
            [31, 32],
        ),
        (
            "part3.landscape",
            "What is your evaluation of the landscape in the current environment?",
            "landscape_evaluation",
            [33, 34],
        ),
    ]:
        question(
            key,
            label,
            text,
            "environmental",
            construct,
            "likert_scale",
            opts=options(["Excellent", "Good", "Average", "Poor"]),
            blocks=blocks,
        )
    issue(
        key,
        "part2.sensation",
        "source_numeric_code_anomaly",
        "The Word XML prints Cold(3), duplicating Hot(3), while adjacent cool categories have negative codes.",
        "Kept source_code=3 and numeric_code=3 for Cold. A likely intended -3 is discussed as an unresolved source clarification, never substituted.",
        status="needs_source_clarification",
    )
    issue(
        key,
        "part2.acceptability",
        "nonstandard_numeric_codes",
        "Acceptability categories are coded 1, 0.01, -0.01, -1.",
        "Preserved literal codes and ordinal ordering; numeric distances carry no interval-scale assumption.",
        severity="info",
    )


def main():
    lau()
    ma()
    xue()
    xiong()
    wang()
    manifest = {
        row["key"]: row
        for row in json.loads((OUT / "sources/manifest.json").read_text())
    }
    for key, record in PAPERS.items():
        source = manifest[key]
        evidence_id = source["evidence"][0]["evidence_id"]
        # Preserve the source header's left-to-right order before numbered items.
        header_order = {
            "XD6VK9K3": [
                "header.location",
                "header.time",
                "header.residence",
                "header.hometown",
                "header.sex",
                "header.age",
                "header.height",
                "header.weight",
            ],
            "NTXF2JYZ": [
                "header.date",
                "header.time",
                "header.location",
                "header.gender",
                "header.age",
                "hometown",
            ],
        }.get(key, [])
        ordered_headers = {label: index for index, label in enumerate(header_order)}
        if ordered_headers:
            record["questions"].sort(
                key=lambda q: (
                    0 if q["source_label"] in ordered_headers else 1,
                    ordered_headers.get(q["source_label"], q["item_order"]),
                )
            )
        for order, q in enumerate(record["questions"], 1):
            q["item_order"] = order
        for q in record["questions"]:
            if key == "DLMGBCJP" and q["source_label"] in {"5", "7", "9", "10"}:
                for response_option in q["options"]:
                    code = response_option["numeric_code"]
                    if code is not None and code > 0:
                        response_option["source_code"] = f"+{int(code)}"
            q["evidence_id"] = evidence_id
            if q["source_region"] is None:
                q["source_region"] = source.get("instrument_region_pt")
        for g in record["groups"]:
            g["evidence_id"] = evidence_id
    data = {
        "schema_version": "1.0.0",
        "pilot_size": 5,
        "categories": CATEGORIES,
        "response_types": TYPE_NOTES,
        "papers": list(PAPERS.values()),
        "quality_issues": ISSUES,
        "review_provenance": "Assistant source review after local OCR/XML extraction; independent human validation pending",
    }
    target = OUT / "data/curated-questionnaires.json"
    target.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    for p in data["papers"]:
        print(
            p["paper_id"],
            len(p["questions"]),
            "items",
            sum(len(q["options"]) for q in p["questions"]),
            "options",
        )
    print("QUALITY_ISSUES", len(ISSUES))


if __name__ == "__main__":
    main()
