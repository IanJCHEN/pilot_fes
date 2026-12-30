"""2026-12-30. Transcribe attached VR appendices from PDF pages 16–18.

Inputs prepared form evidence. Output extends the in-memory paper transcription.
Repeated scene response cells are stored as distinct atomic fields.
"""


def run(api, papers):
    _, q, _, issue, _ = api
    key = "ARWBQYRG"
    paper = papers[key]
    paper["notes"] = (
        "Six attached appendices transcribed, including thermal, realism, presence, affect, restoration and scene screening."
    )
    paper["instruments"] = [
        {
            "instrument_id": f"{key}-appendix{i}",
            "name": name,
            "source_locator": f"Appendix {i}",
        }
        for i, name in enumerate(
            [
                "The Realism Questionnaire",
                "The Igroup Presence Questionnaire",
                "The Thermal Environment Questionnaire",
                "The Positive and Negative Affect Schedule",
                "The Perceived Restorativeness Scale",
                "The Perceived Restorativeness Scale (Screening Scene)",
            ],
            1,
        )
    ]
    for item in paper["questions"]:
        item["instrument_id"] = f"{key}-appendix3"
        item["wording_status"] = "assistant_transcription_requires_independent_review"
    start = len(paper["questions"])
    q(key, "A1.gender", "Gender", "P", "text", page=16)
    q(key, "A1.age", "Age", "P", "num", page=16)
    for number, label in enumerate(
        ["Sky", "Tree", "Shrub", "Grass", "Water", "Bridge", "Shadow"], 1
    ):
        q(
            key,
            f"A1.{number}",
            "Please rate how realistic the virtual environment appeared to you from 1 to 7",
            "E",
            "ord",
            [
                "Completely Unrealistic",
                None,
                None,
                None,
                None,
                None,
                "Completely Realistic",
            ],
            list(range(1, 8)),
            sub=label,
            page=16,
            notes="Introductory text also gives Neutral with its numeric code omitted. Intermediate numeric positions have no item-specific verbal labels.",
        )
    presence = [
        (
            "I experience a strong sense of presence in the VR world.",
            "Completely disagree",
            "Totally agree",
        ),
        (
            "I perceive the virtual environment as encompassing and surrounding me.",
            "Completely disagree",
            "Totally agree",
        ),
        (
            "I feel that I am merely perceiving images.",
            "Completely disagree",
            "Totally agree",
        ),
        (
            "I lack a sense of actually being present in the virtual environment.",
            "Completely disagree",
            "Totally agree",
        ),
        (
            "A feeling of moving through the virtual space, rather than operating it externally.",
            "Completely disagree",
            "Totally agree",
        ),
        (
            "How much were you aware of the real world around you during the virtual experience? (e.g., sound, room temperature, other people, etc.)",
            "Keenly aware",
            "Totally unaware",
        ),
        (
            "I felt completely detached from the actual physical environment.",
            "Completely disagree",
            "Totally agree",
        ),
        (
            "I was fully immersed in the virtual world.",
            "Completely disagree",
            "Completely agree",
        ),
        (
            "I am completely immersed in the virtual world.",
            "Completely disagree",
            "Completely agree",
        ),
        (
            "How realistic did the virtual world appear to you?",
            "Extremely realistic",
            "Not at all realistic",
        ),
        (
            "To what extent was your experience in the virtual environment consistent with that in the real world?",
            "Not at all consistent",
            "Highly consistent",
        ),
        (
            "How realistic did the virtual world appear to you?",
            "Not at all realistic",
            "Indistinguishable from the real world",
        ),
        (
            "The virtual world appeared more realistic than the real world.",
            "Completely disagree",
            "Completely agree",
        ),
    ]
    for number, (text, low, high) in enumerate(presence, 1):
        q(
            key,
            f"A2.{number}",
            text,
            "Y",
            "likert",
            [low, None, None, None, None, None, high],
            list(range(-3, 4)),
            page=16 if number <= 2 else 17,
        )
    feelings = "Interested|Upset|Energetic|Distressed|Determined|Guilty|Scared|Hostile|Enthusiastic|Proud|Irritable|Attentive|Ashamed|Inspired|Nervous|Focused|Alert|Nervous|Lively|Afraid".split(
        "|"
    )
    for number, feeling in enumerate(feelings, 1):
        q(
            key,
            f"A4.{number}",
            feeling,
            "Y",
            "ord",
            "Not at all|Slightly|Moderately|Very|Extremely",
            page=17 if number <= 17 else 18,
            notes=(
                "Nervous is printed at both positions 15 and 18."
                if number in (15, 18)
                else None
            ),
        )
    restoration = [
        "I feel a sense of relief here.",
        "This scene helps me leave daily tasks behind and get some rest.",
        "Being here allows me to temporarily escape the stresses of everyday life and study.",
        "It helps me relax mentally.",
        "This scene helps me reduce unnecessary mental fatigue.",
        "I find this scene visually appealing.",
        "Many interesting things capture my attention here.",
        "I want to learn more about this scene.",
        "There is a lot to explore and discover here.",
        "I wish I could spend more time appreciating my surroundings",
        "This scene is boring.",
        "This scene is charming.",
        "There is nothing worth looking at closely here.",
        "There are too many elements competing for attention here.",
        "I feel confused here.",
        "Too many things distract me here.",
        "This scene feels chaotic.",
        "This scene suits me well.",
        "I can do things I enjoy here.",
        "I feel a sense of belonging here.",
        "I am able to experience joy here.",
        "I feel a sense of harmony with this scene.",
    ]
    agreement = "Strongly Disagree|Disagree|Neutral|Agree|Strongly Agree"
    for number, text in enumerate(restoration, 1):
        for scene in ("S1", "S2", "S3"):
            q(
                key,
                f"A5.{number}.{scene}",
                text,
                "Y",
                "likert",
                agreement,
                list(range(1, 6)),
                sub=scene,
                group=f"A5.{number}",
                page=18,
            )
    q(
        key,
        "A6.stress",
        "Which of the following options best describes your current life situation?",
        "Y",
        "ord",
        "No stress at all|Minimal stress|Moderate stress|Very high stress",
        list("ABCD"),
        page=18,
    )
    screening = [
        "I am able to temporarily escape from the stress of my daily routine here.",
        "I find this scene to have fascinating characteristics.",
        "I feel somewhat confused.",
        "I am able to experience joy and enjoyment here.",
    ]
    for group, scenes in enumerate(
        [["S1", "S2", "S3"], ["S4", "S5"], ["S6", "S7", "S8"], ["S8", "S9", "S10"]], 1
    ):
        q(
            key,
            f"A6.group{group}.favorite",
            (
                "Which of the two scenes do you like the most"
                if group in (2, 4)
                else "Which of the three scenes do you like the most"
            ),
            "E",
            "single",
            scenes,
            group=f"A6.group{group}",
            page=18,
            notes=(
                "Source requests writing the scene number. Last group prints three scene columns and refers to two scenes."
                if group == 4
                else "Source requests writing the scene number."
            ),
        )
        for number, text in enumerate(screening, 1):
            for scene in scenes:
                q(
                    key,
                    f"A6.group{group}.{number}.{scene}",
                    text,
                    "Y",
                    "likert",
                    agreement,
                    list(range(1, 6)),
                    sub=scene,
                    group=f"A6.group{group}.{number}",
                    page=18,
                )
    for item in paper["questions"][start:]:
        appendix = item["source_label"].split(".")[0][1:]
        item["instrument_id"] = f"{key}-appendix{appendix}"
        item["wording_status"] = "native_text_transcribed_by_assistant"
        for option in item["options"]:
            option["label_origin"] = (
                "unlabelled_numeric_position"
                if option["label"] is None
                else "source_native_text"
            )
    issue(
        key,
        "Appendix 4 repeats Nervous. Appendix 6 repeats S8 in the last group and says two scenes above three columns. Printed anomalies are retained.",
    )
