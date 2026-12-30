"""2026-12-30. Questionnaires in the fourth source-review batch."""


def run(api):
    p, q, study, issue, header = api
    k = p("X2HIMTTW")
    header(k, "date|time|location|gender|height|weight")
    q(k, "3", "Tg", "A", "num", unit="°C")
    q(
        k,
        "5",
        "The survey was completed under which of the following conditions:",
        "E",
        "single",
        "Under the sun|Part of the body in the sun|Under the tree|Under the shade of the building|Cloudy|At night",
    )
    q(
        k,
        "9",
        "What is your age?",
        "P",
        "ord",
        "<50 years old|51–60 years old|61–70 years old|71–80 years old|>81 years old",
    )
    q(k, "10", "Do you live nearby", "P", "single", "Yes|No|Other")
    q(
        k,
        "11",
        "Which of the following common chronic diseases do you have:",
        "H",
        "multi",
        "Respiratory disease|Cardiovascular disease|Allergic disease|None",
    )
    q(k, "12", "Your place of residence", "P", "text")
    for sub, opts in [
        (
            "Tops",
            "Short-sleeved|Long-sleeved|Thin coat|Thick coat|Autumn coat|Sweater|Vest",
        ),
        ("Top color", "Dark|Light"),
        ("Bottoms", "Shorts/skirts|Long trousers/long skirts|Johns|Cotton pants"),
        ("Bottom Color", "Dark|Light"),
        ("Whether to wear socks", "Yes|No"),
        ("Shoe", "Sandals/shoes|Single shoes|Cotton shoes"),
        (
            "Accessories",
            "Sunglasses|Sun hat|Warm hat|Scarf|Gloves|Sunscreen clothing|Other",
        ),
    ]:
        q(
            k,
            "13." + sub,
            "Your Recent Clothes Situation (multiple choices, check the clothes closest to what you’re wearing)",
            "B",
            "multi",
            opts,
            sub=sub,
            group="13",
        )
    for label, text in [
        ("14", "What activities are you doing?"),
        ("16", "What activity did you do half an hour ago?"),
    ]:
        q(k, label, text, "B", "single", "Sit|Stand|Walk|Exercise/Exercise|Other")
    q(
        k,
        "15",
        "How long have you been here?",
        "B",
        "ord",
        ">5 min|5–15 min|15–30 min|30 min–1 h|>1 h",
        notes="First displayed inequality appears >5 min, retained.",
    )
    q(
        k,
        "17",
        "Where were you half an hour ago?",
        "B",
        "single",
        "In the car|Indoor (with air conditioner)|Indoor (without air conditioner)|Other",
    )
    q(
        k,
        "18",
        "How is your heat feeling right now? (TSV)",
        "T",
        "ord",
        "Very hot|Hot|Slightly hot|Neutral (lukewarm)|Slightly cold|Cold|Very cold",
        [3, 2, 1, 0, -1, -2, -3],
    )
    q(
        k,
        "19",
        "How would you rate the comfort of the thermal environment at the moment? (TCV)",
        "T",
        "ord",
        "Very comfortable|Comfortable|Just comfortable|Not very comfortable|Very uncomfortable",
        [2, 1, 0, -1, -2],
    )
    q(
        k,
        "20",
        "Is the thermal environment acceptable to you at the moment?",
        "T",
        "ord",
        "Completely accepted|Just accepted|Just not accepted|Not accepted at all",
    )
    q(
        k,
        "21",
        "How would you like the thermal environment to change at the moment?",
        "T",
        "ord",
        "Cooler|No change required|Warmer",
    )
    for sub in [
        "Air temperature",
        "Relative humidity",
        "Wind speed",
        "Solar radiation",
    ]:
        q(
            k,
            "22." + sub,
            "What aspects of the current thermal environment do you think need to be improved?",
            "T" if sub == "Air temperature" else "E",
            "ord",
            "Increased|Unchanged|Decreased",
            sub=sub,
            group="22",
            notes="Printed grammatical variants normalized in this candidate; consult page for literal capitalization.",
        )
    q(
        k,
        "23",
        "Which of the following was the most important factor in your choice here? (Multiple choice)",
        "E",
        "multi",
        "Ventilated|Shady|Quiet|Dry|Others (such as watching fish, close to the residence, etc.)",
    )
    q(
        k,
        "24",
        "Your mental health status today",
        "Y",
        "ord",
        "normal|better than usual|worse than usual",
    )
    study(
        k,
        "Zhenjiang",
        "China",
        [
            "Dalongwangxiang historical district; three alley types with two instrument positions each"
        ],
        6,
        "18 August 2020; 27 December 2021",
        None,
        [3, 4, 5],
        season="summer and winter",
        count_unit="instrument positions in alleys; questionnaire sampling-site count may differ",
    )
    k = p("PDXNPVZY")
    header(k, "gender|height|weight")
    for label in ["Interviewer", "Test site No.", "Questionnaire No.", "Recorded Time"]:
        q(
            k,
            "header." + label,
            label,
            "A",
            "time" if label == "Recorded Time" else "text",
            page=18,
        )
    q(
        k,
        "1.age",
        "Age",
        "P",
        "ord",
        "Under 20|20–30|30–40|40–50|50–60|Over 60",
        page=18,
    )
    for sub, opts in [
        ("Tops", "Long sleeves|Short sleeves|Waistcoat|Others"),
        ("Bottoms", "Pants|Shorts|Leggings|Others"),
        ("Shoes", "Slippers|Sneakers|Sandals|Others"),
    ]:
        q(k, "2." + sub, "Clothing", "B", "multi", opts, sub=sub, group="2", page=18)
    q(k, "2.additional", "Additional information for clothing", "B", "text", page=18)
    q(
        k,
        "3",
        "Exercise types",
        "B",
        "single",
        "Standing leisurely|Running|Cycling|walking|Others",
        page=18,
    )
    q(k, "4", "How long have you been here in Shenzhen", "P", "text", page=18)
    q(
        k,
        "5",
        "How long have you stayed here in the coastal mountainside greenway",
        "B",
        "text",
        page=18,
    )
    for label, text, realm, opts, codes in [
        (
            "A1",
            "How do you describe your current thermal sensation?",
            "T",
            "cold|cool|slightly cool|neutral|slightly warm|warm|hot",
            list(range(-3, 4)),
        ),
        (
            "A2",
            "How do you feel about your current humidity sensation?",
            "E",
            "very dry|dry|neutral|moist|very moist",
            list(range(-2, 3)),
        ),
        (
            "A3",
            "How do you feel about the current wind speed?",
            "E",
            "very weak|weak|neutral|strong|very strong",
            list(range(-2, 3)),
        ),
        (
            "A4",
            "How do you feel about the global solar radiation?",
            "E",
            "very weak|weak|neutral|strong|very strong",
            list(range(-2, 3)),
        ),
        (
            "A5",
            "How do you feel about your current overall thermal comfort?",
            "T",
            "uncomfortable|acceptable|comfortable",
            [-1, 0, 1],
        ),
    ]:
        q(k, label, text, realm, "graphic", opts, codes, page=18)
    q(
        k,
        "B1",
        "Which factor do you think affect your thermal comfort most?",
        "E",
        "single",
        "Solar radiation|Wind speed|Air temperature|Relative humidity",
        page=18,
    )
    study(
        k,
        "Shenzhen",
        "China",
        ["Coastal mountainside greenway: slope site No.1", "Flat greenway site No.2"],
        2,
        None,
        "09:00–16:00",
        [2, 3],
        season="hot-humid survey",
        notes="Three measurement days per site; exact calendar dates unresolved.",
    )
    k = p("NE3BD523")
    q(
        k,
        "1",
        "Thermal Sensation Votes",
        "T",
        "ord",
        "cold|cool|slightly cool|neutral|slightly warm|warm|hot",
        [-3, -2, -1, 0, 1, 2, 3],
    )
    q(
        k,
        "2",
        "Thermal Comfort Votes",
        "T",
        "ord",
        "very uncomfortable|uncomfortable|slightly uncomfortable|neutral|comfortable|very comfortable",
        [-3, -2, -1, 0, 1, 2],
    )
    q(k, "3", "Thermal Acceptance", "T", "bin", "no|yes", [0, 1])
    for sub in [
        "head",
        "face",
        "neck",
        "chest",
        "back",
        "waist",
        "belly",
        "arm",
        "hand",
        "buttock",
        "thigh",
        "leg",
        "foot",
    ]:
        q(
            k,
            "4." + sub,
            "Local Thermal Sensation Votes",
            "T",
            "ord",
            "cold|neutral|hot",
            [-1, 0, 1],
            sub=sub,
            group="4",
        )
    for sub, opts in [
        ("Wind", "too weak|proper|too strong"),
        ("Sunlight", "too weak|proper|too strong"),
        ("Temperature", "too low|proper|too high"),
        ("Humidity", "too low|proper|too high"),
    ]:
        q(
            k,
            "5." + sub,
            "Comments on parameters (only in outdoor questionnaire)",
            "T" if sub == "Temperature" else "E",
            "ord",
            opts,
            [-1, 0, 1],
            sub=sub,
            group="5",
        )
    q(
        k,
        "6",
        "Preference (only in outdoor questionnaire)",
        "B",
        "ord",
        "Unbearable to stay outside|Prefer to stay indoors|No preference|Prefer to stay outside",
        [1, 2, 3, 4],
    )
    study(
        k,
        "Beijing",
        "China",
        ["Indoor preconditioning room and outdoor cement surface"],
        1,
        "24 April–5 June 2021; 2–25 May 2022; 24–26 September 2022",
        "08:00–11:00",
        [2, 3, 4],
        season="transitional seasons",
        design="controlled indoor/outdoor solar-exposure experiment",
        count_unit="experimental venue",
    )
    k = p("IKB6U5XZ")
    q(
        k,
        "unnumbered",
        "What is your current thermal perception (TSV)?",
        "T",
        "graphic",
        "Very Cold|Cool|Slightly cool|Neutral|Slightly warm|Warm|Hot|Vary hot",
        [-3, -2, -1, 0, 1, 2, 3, 4],
        notes="Source includes code +4 label although line shows -3..3; retained inconsistency.",
    )
    q(
        k,
        "1",
        "How is your current humidity perception (HSV)?",
        "E",
        "graphic",
        "Very dry|dry|Slightly dry|Not Dry or wet|Slightly wet|wet|Very wet",
        [-3, -2, -1, 0, 1, 2, 3],
    )
    q(
        k,
        "2",
        "What is your current wind perception (WSV)?",
        "E",
        "graphic",
        "No wind|The Breeze|The wind|Strong wind",
        [0, 1, 2, 3],
    )
    q(
        k,
        "3",
        "What is your current overall comfort perception (OCV)?",
        "T",
        "ord",
        "Very Uncomfortable|Uncomfortable|Slightly Uncomfortable|Neutral|Slightly Comfortable|Comfortable|Very Comfortable",
        [-3, -2, -1, 0, 1, 2, 3],
    )
    q(
        k,
        "4",
        "What are you wearing currently?",
        "B",
        "single",
        "Short trousers and short (T-)shirt/skirt|Long trousers and short (T-)shirt|Long trousers and thin coat|Long trousers and thick coat",
        [0.3, 0.5, 0.8, 1.0],
        unit="clo",
    )
    q(k, "5", "Please tell your gender", "P", "bin", "M|F")
    for sub in ["Weight", "Height", "age"]:
        q(
            k,
            "6." + sub,
            "Please tell your body conditions and age",
            "P",
            "num",
            sub=sub,
            group="6",
        )
    q(
        k,
        "7",
        "What was your activity condition 10 minutes ago?",
        "B",
        "single",
        "Steady sitting|Steady standing|Slightly walking|Fast walking|Running / Strong sports",
        [1.0, 1.4, 2.2, 3.0, 8.0],
    )
    q(
        k,
        "8",
        "What is your current location?",
        "A",
        "single",
        [f"{a}{n}" for a in "AB" for n in range(1, 9)],
    )
    q(k, "9.time", "What is the current time?", "A", "time", group="9")
    q(k, "9.date", "dd mm yyyy", "A", "date", group="9")
    study(
        k,
        "Mianyang",
        "China",
        ["Fujiang River bank sites, canopied group A and open group B, A1–A8/B1–B8"],
        16,
        "16–23 July 2023",
        "08:00–20:00; two positions per day",
        [3, 4, 5],
        season="summer",
        count_unit="measurement and questionnaire points",
    )
    k = p("LVTFCN9Z")
    for label, text, realm in [
        ("Q1", "How pleasant did you feel about the overall environment?", "E"),
        (
            "Q2",
            "How pleasant did you feel about the thermal environment (temperature, sunshine, wind, humidity)?",
            "T",
        ),
        ("Q3", "How pleasant did you feel about the visual environment?", "E"),
        (
            "Q4",
            "How pleasant did you feel about the acoustic (sound) environment?",
            "E",
        ),
    ]:
        q(
            k,
            label,
            text,
            realm,
            "graphic",
            "Very unpleasant|Unlabelled -2|Unlabelled -1|Unlabelled 0|Unlabelled 1|Unlabelled 2|Very pleasant",
            [-3, -2, -1, 0, 1, 2, 3],
        )
    q(
        k,
        "Q5",
        "How much do you like the environment you just experienced?",
        "E",
        "graphic",
        "Not at all|Unlabelled 2|Unlabelled 3|Unlabelled 4|Unlabelled 5|Unlabelled 6|Completely",
        [1, 2, 3, 4, 5, 6, 7],
    )
    q(
        k,
        "Q6",
        "To which extend do you feel present in the virtual environment, as if you were really there?",
        "Y",
        "graphic",
        "Not at all|Unlabelled 2|Unlabelled 3|Unlabelled 4|Unlabelled 5|Unlabelled 6|Completely",
        [1, 2, 3, 4, 5, 6, 7],
    )
    for sub, text in [
        (
            "Fascination",
            "This place is fascinating; it is large enough for me to discover and be curious about things.",
        ),
        (
            "Being-away",
            "This is a place which is away from the everyday life, where I would be able to relax and think about what I like.",
        ),
        (
            "Coherence",
            "This is a place where the activities and the items are ordered and organised.",
        ),
        (
            "Scope",
            "This is a place which is very large, with no restrictions to movements; it is a world of its own.",
        ),
        (
            "Compatibility",
            "In this place, it is easy to orient and move around so that I could do what I like.",
        ),
    ]:
        q(
            k,
            "Q7." + sub,
            text,
            "Y",
            "graphic",
            "Not at all|Unlabelled 2|Unlabelled 3|Unlabelled 4|Unlabelled 5|Unlabelled 6|Completely",
            [1, 2, 3, 4, 5, 6, 7],
            sub=sub,
            group="Q7",
        )
    for sub, ends in [
        ("Depressed–Elated", ("Depressed", "Elated")),
        ("Unsure–Confident", ("Unsure", "Confident")),
        ("Grouchy–Good natured", ("Grouchy", "Good natured")),
        ("Anxious–Relaxed", ("Anxious", "Relaxed")),
        ("Fatigued–Energetic", ("Fatigued", "Energetic")),
    ]:
        q(
            k,
            "Q8." + sub,
            "How would you describe the effect the environment has on you in terms of the following emotions?",
            "Y",
            "graphic",
            [ends[0]] + [f"Unlabelled {i}" for i in range(2, 9)] + [ends[1]],
            list(range(1, 10)),
            sub=sub,
            group="Q8",
        )
    study(
        k,
        None,
        "Australia",
        [
            "Two climate-controlled chambers representing an indoor workplace and a semi-outdoor VR setting"
        ],
        2,
        None,
        "Approximately 55-minute first session plus two-minute questionnaire; indoor post-test afterwards",
        [2, 4, 5],
        design="VR climate-chamber cross-cultural experiment",
        count_unit="climate chambers; two scene conditions",
        notes="Geographic city and calendar dates not established in reviewed methods; virtual scenarios are not physical survey sites.",
    )
    k = p("UK8GPTH2")
    q(k, "1.gender", "Biological Gender", "P", "bin", "Male|Female")
    q(k, "1.age", "Age", "P", "ord", "<18|18–24|25–30|31–40|41–50|51–60|>60")
    q(
        k,
        "1.weight",
        "Weight (kg)",
        "P",
        "ord",
        "<50|50–60|60–70|70–80|80–90|90–99|>99",
        unit="kg",
    )
    q(
        k,
        "1.height",
        "Height (cm)",
        "P",
        "ord",
        "<155|155–160|160–170|170–180|180–190|>190",
        unit="cm",
    )
    q(
        k,
        "2.climate",
        "Climate regions where participants lived before",
        "P",
        "single",
        "Af|Am|Aw|BWh|BWk|BSh|BSk|Csa|Csb|Csc|Cwa|Cwb|Cwc|Cfa|Cfb|Cfc|Dsa|Dsb|Dsc|Dsd|Dwa|Dwb|Dwc|Dwd|Dfa|Dfb|Dfc|Dfd|ET|EF",
    )
    q(k, "3.adaptation", "Adaptation", "P", "bin", "Yes|No")
    q(k, "3.duration", "How Long/Year", "P", "ord", "<1|1–2|2–3|>3", unit="years")
    q(
        k,
        "3.dissimilarity",
        "Dissimilarities",
        "E",
        "ord",
        "Very Similar|Similar|Neutral|Different|Very Different",
    )
    q(k, "3.changes", "Physical and Psychological Changes", "H", "bin", "Yes|No")
    q(
        k,
        "3.effect",
        "If Yes what is the effect",
        "H",
        "single",
        "Behavior problem|Health problems|Health and behavior problem",
        condition="Physical/psychological change reported",
    )
    q(
        k,
        "4.activity",
        "Recent Activity and Metabolic Rate",
        "B",
        "single",
        "Seated relaxed|Standing, light activity|Walking|Exercise|Running",
        [58, 93, 110, 360, 500],
        unit="W/m²",
    )
    q(
        k,
        "4.clothes",
        "Clothing Insulation Level (Clo)",
        "B",
        "multi",
        "T-shirt|Long-sleeved Shirt|Short-sleeved Shirt|Thermal Underwear|Knitwear|Hoodie|Jacket|Woolen Jacket|Wadded Jacket|Down Jacket|Shorts|Underwear|Thin Skirt|Dress|Thick Skirt|Thin Trouser|Thick Trouser|Thin Socks|Thick Socks|Boots|Leather Shoes|Slippers|Sandal",
        [
            0.15,
            0.19,
            0.25,
            0.1,
            0.28,
            0.3,
            0.35,
            0.45,
            0.5,
            0.55,
            0.08,
            None,
            0.15,
            0.2,
            0.25,
            0.24,
            0.28,
            0.02,
            0.05,
            0.08,
            0.06,
            0.02,
            0.02,
        ],
        unit="clo",
        notes="Source underwear value is obscured; left unconfirmed.",
    )
    q(
        k,
        "5.sensation",
        "Thermal Sensations Vote (TSV)",
        "T",
        "ord",
        "Very Cold|Cold|Cool|Slightly Cool|Neutral|Slightly Warm|Warm|Hot|Very Hot",
        [-3, -2, -1, -0.5, 0, 0.5, 1, 2, 3],
        page=10,
    )
    q(
        k,
        "5.comfort",
        "Thermal Comfort Vote (TCV)",
        "T",
        "ord",
        "Very Uncomfortable|Slightly Uncomfortable|Comfortable|Slightly Comfortable|Very Comfortable",
        [-2, -1, 0, 1, 2],
        page=10,
    )
    q(
        k,
        "5.accept",
        "Thermal Acceptability Vote (TAV)",
        "T",
        "ord",
        "Quite Unacceptable|Just Unacceptable|Quite Acceptable|Just Acceptable",
        [1, 2, 3, 4],
        page=10,
    )
    q(
        k,
        "6",
        "Adaptive Behaviors (AB)",
        "B",
        "multi",
        "Wearing Gloves|Utilizing Umbrella|Wearing a Hat|Staying Under the Sun|Going to the shaded place|Taking off clothes|Putting on Extra Clothes|No Changes",
        page=10,
    )
    study(
        k,
        "Wuhan",
        "China",
        ["25 urban measurement sites"],
        25,
        None,
        "08:00–20:00; survey windows 08:00–10:00, 13:00–15:00, 18:00–20:00",
        [5, 6],
        season="cold winter",
        notes="Fieldwork calendar dates require source-table confirmation.",
    )
    k = p(
        "XAFTYKTR",
        "Four-page attached instrument; symbolic transport options and affect matrix need image review for exact labels.",
    )
    header(k, "date|time|gender|height|weight")
    for f in ["Ta", "Tg", "Rh", "V"]:
        q(k, "header." + f, f, "A", "num")
    q(
        k,
        "exposure",
        "Sun Exposure",
        "E",
        "single",
        "Sun|Shade (Tree)|Shade (Structure)",
    )
    q(k, "position", "Position of interviewee", "B", "bin", "Sitting|Standing")
    q(
        k,
        "age",
        "Age Group",
        "P",
        "ord",
        "<21 yrs|21–30 yrs|31–40 yrs|41–50 yrs|51–60 yrs|>60 yrs",
    )
    q(
        k,
        "Q1",
        "At this moment you feel",
        "T",
        "graphic",
        "Very Cold|Cold|Cool|Neutral|Warm|Hot|Very Hot",
        [-3, -2, -1, 0, 1, 2, 3],
    )
    for sub, opts in [
        ("Wind Speed", "Stale|Little Wind|Ok|Windy|Too much wind"),
        ("Humidity", "Too dry|Dry|Ok|Sultry|Too sultry"),
        ("Sun", "Too weak|Weak|Ok|Strong|Too strong"),
    ]:
        q(
            k,
            "Q2." + sub,
            "What do you think of the following at the moment?",
            "E",
            "ord",
            opts,
            sub=sub,
            group="Q2",
        )
    q(
        k,
        "Q3",
        "Do you think the thermal environment is",
        "T",
        "bin",
        "Acceptable|Unacceptable",
    )
    q(
        k,
        "Q4",
        "Would you like the current environment to be...?",
        "T",
        "ord",
        "Cooler|No change|Warmer",
    )
    for sub, opts in [
        ("Wind Speed", "Lesser|No change|Higher"),
        ("Humidity", "Lesser|No change|Higher"),
        ("Sun", "Weaker|No change|Stronger"),
    ]:
        q(k, "Q5." + sub, "You would like the", "E", "ord", opts, sub=sub, group="Q5")
    q(
        k,
        "Q6",
        "How long have you been staying in Delhi?",
        "P",
        "ord",
        "Visitor|<3 months|<1 year|1–3 years|>3 years",
    )
    q(
        k,
        "Q7",
        "Purpose of your visit today is...",
        "B",
        "single",
        "Passage to another place|Social or cultural activity (Meeting Friends, Shopping, cultural event etc.)|Sightseeing|Rest|Work|Visit shrine",
    )
    q(
        k,
        "Q8",
        "How much time have you already spent in this space today",
        "B",
        "ord",
        "<15 mins|15–30 mins|30–60 mins|>60 mins",
    )
    q(
        k,
        "Q9",
        "How often you visit this place",
        "B",
        "single",
        "Daily|Few days/week|Few days/month|Rarely|First Visit",
    )
    q(
        k,
        "Q10",
        "Where were you in the last 15 mins prior to the survey?",
        "B",
        "single",
        "Outdoor in Sun|Outdoor in shade|Indoors in A/C|Indoors without A/C",
        page=2,
    )
    q(
        k,
        "Q11",
        "How did you arrive here?",
        "B",
        "choice",
        None,
        page=2,
        notes="Pictograms printed without text labels; alternatives require visual symbol coding.",
    )
    q(
        k,
        "Q12",
        "How did you spend the last 15 mins prior to the survey?",
        "B",
        "single",
        "Sitting|Standing|Walking|Running|Mixed",
        page=2,
    )
    q(
        k,
        "Q14",
        "What are your preferred visiting hours to this space",
        "B",
        "text",
        page=2,
    )
    q(
        k,
        "Q15",
        "What dictates your choice of visiting this space",
        "E",
        "multi",
        "Presence of Green|Easy Access|Associated activity",
        page=2,
    )
    q(
        k,
        "Q16",
        "Luminous environment of this Space is...",
        "E",
        "ord",
        "Very Bright|Bright|Neither bright nor dull|Dull|Very dull",
        page=2,
    )
    q(
        k,
        "Q17",
        "Do any of the surfaces appear particularly glaring to you",
        "E",
        "multi",
        "None|Ground/paving|Surrounding Buildings|Water Surface|Site Furniture",
        page=2,
    )
    q(
        k,
        "Q18",
        "Color of materials used in the space appear",
        "E",
        "ord",
        None,
        page=2,
        notes="Response swatches require source-image coding.",
    )
    q(
        k,
        "Q19",
        "How would you rate the visual appeal of the space",
        "E",
        "graphic",
        "Very Unpleasant|Unlabelled -1|Unlabelled 0|Unlabelled +1|Very Pleasant",
        [-2, -1, 0, 1, 2],
        page=2,
    )
    q(
        k,
        "Q20",
        "How would you rate the maintenance of the space",
        "E",
        "graphic",
        "Too Untidy|Unlabelled -1|Unlabelled 0|Unlabelled +1|Very clean",
        [-2, -1, 0, 1, 2],
        page=3,
    )
    q(
        k,
        "green",
        "Are you satisfied with the amount of green provided in the space",
        "E",
        "bin",
        "Yes|No",
        page=3,
    )
    q(
        k,
        "Q21",
        "What do you think of the proportions of the space",
        "E",
        "graphic",
        "Too Narrow|Unlabelled -1|Unlabelled 0|Unlabelled +1|Too Wide",
        [-2, -1, 0, 1, 2],
        page=3,
    )
    q(
        k,
        "Q22",
        "Rank in order of preference which the following factors influence your thermal perception (Top five)",
        "E",
        "rank",
        "Presence of shade|Presence of green|Presence of water|Presence of seats|Good View|Presence of beverage, snacks|Presence of pleasant sounds",
        page=3,
    )
    q(
        k,
        "Q23",
        "Rank in order how the following might improve the thermal environment of this space (Top five)",
        "E",
        "rank",
        "Addition of Water body/fountains|Addition of lawns|Addition of Flowering plants|Addition of Shrubs|Shading by trees|Shading by canopy|Color of surface|Surface finish|Addition of hard surfaces|Reduction of hard surfaces|Seating|Drinking water",
        page=3,
    )
    q(
        k,
        "Q24",
        "If you feel it is too hot in this place, what measures would you prefer to take in response?",
        "B",
        "multi",
        "Open Umbrella/wear hat, dupatta|Move to airy places|Move to shaded area (Tree/Canopy)|Reduce clothing|Drink hot/cold beverage|Change time of visiting Space|Nothing/Go away",
        page=3,
    )
    q(
        k,
        "Q25",
        "What among the following indicates your current emotional state?",
        "Y",
        "ord",
        None,
        page=3,
        notes="Bipolar affect matrix; stems and all response anchors require enlargement.",
    )
    q(
        k,
        "obs.clothing",
        "Clothing (Put a tick in box based on observation of the subject)",
        "B",
        "multi",
        "Sleeveless Shirt/Kurta|Short sleeves Shirt/Kurta/T-shirt|Long sleeves Shirt/Kurta/T-shirt|Blouse|Shorts|Trousers/Jeans/Churidar/Salwar|Skirt|Saree|Cardigan|Jacket|Overcoat|Shawl",
        page=4,
    )
    q(
        k,
        "obs.accessories",
        "Accessories",
        "B",
        "multi",
        "Sunglasses|Hat/Turban|Dupatta/Stole/Scarf|Umbrella|None",
        page=4,
    )
    study(
        k,
        "New Delhi",
        "India",
        [
            "Hanuman Mandir Square (HMS)",
            "Gurudwara Bangla Sahib (GBS); eight sample locations across the squares",
        ],
        2,
        "10–14 June 2017",
        "11:00–18:00",
        [2, 3, 4],
        season="summer",
        notes="Two squares and eight sampled locations are different spatial units.",
    )
    k = p(
        "T9W5V9HG",
        "Online retrospective biometeorological questionnaire, Word supplement Appendix 4.",
    )
    q(k, "I.sex", "Sex", "P", "single", "M|F|I don’t want to answer the question")
    q(k, "I.age", "Age", "P", "ord", "18–24|25–34|35–44|45–54|55–64|65+")
    q(
        k,
        "I.residence",
        "Have you lived in Novi Sad for the past six months?",
        "P",
        "bin",
        "Yes|No",
    )
    q(
        k,
        "I.neighborhood",
        "In which part of the city (neighborhood) do you live?",
        "P",
        "text",
    )
    q(
        k,
        "I.disease",
        "Have you had or are you suffering from a chronic disease?",
        "H",
        "single",
        "Yes|No|I don’t want to answer the question",
    )
    q(
        k,
        "I.disease_type",
        "If the answer to the previous question is YES, is it:",
        "H",
        "single",
        "Diseases of the cardiovascular system|Other chronic diseases",
        condition="Has chronic disease",
    )
    q(
        k,
        "II.mask_reason",
        "If you wear a mask outside, what is the main reason for it?",
        "B",
        "single",
        "For my own safety|For the safety of others|For my own safety and the safety of others|I am afraid of the virus|Other",
    )
    q(k, "II.mask_reason.other", "Other", "B", "text")
    for phase, window in [
        ("II", "morning (06:00–09:00 CEST)"),
        ("III", "midday (12:00–15:00 CEST)"),
        ("IV", "evening (18:00–21:00 CEST)"),
    ]:
        q(
            k,
            phase + ".sensation",
            f"If you wore a face mask outdoors in Novi Sad in the {window} during hot and sunny summer days, how was you feeling now in terms of thermal perception?",
            "T",
            "ord",
            "Cold|Cool|Slightly cool|Neutral|Slightly warm|Warm|Hot",
            [-3, -2, -1, 0, 1, 2, 3],
            condition="Skip if never worn a mask outside",
        )
    q(
        k,
        "V.comfort",
        "Generally, when you wear a mask do you feel:",
        "T",
        "ord",
        "Comfortable|Slightly uncomfortable|Uncomfortable|Very uncomfortable",
    )
    q(
        k,
        "V.sweat",
        "What is your facial skin like in terms of sweat when you wear a mask outdoors?",
        "H",
        "ord",
        "Very dry|Dry|Normal|Moist|Sweaty",
        [-2, -1, 0, 1, 2],
    )
    q(
        k,
        "V.breath",
        "When wearing a mask do you feel short of breath?",
        "H",
        "single",
        "Yes|No|Neutral",
    )
    q(
        k,
        "V.nonwear",
        "If you don’t wear a mask while staying outdoors, why is that?",
        "B",
        "single",
        "It makes me warmer than usual|My face is sweating|Due to skin irritation|Due to pain (e.g., around the ears)|I have difficulty breathing|I do not believe in the existence of the COVID-19 virus and disease|My glasses are foggy|Other",
    )
    q(k, "V.nonwear.other", "Other", "B", "text")
    q(k, "V.fear", "Are you afraid of COVID-19?", "Y", "single", "Yes|No|Neutral")
    q(
        k,
        "V.safe",
        "Where you feel safest to avoid the COVID-19 infection? Check all that apply.",
        "E",
        "multi",
        "In the apartment or in the house|In park|At river quay|At downtown|Other",
    )
    q(k, "V.safe.other", "Other", "E", "text")
    q(
        k,
        "V.habits",
        "Have you changed certain habits while staying outdoors during the COVID-19 pandemic?",
        "B",
        "single",
        "I walk less|I avoid cafes and restaurants|I avoid contact with people|Other",
    )
    q(k, "V.habits.other", "Other", "B", "text")
    q(
        k,
        "V.mood",
        "What is your mood today?",
        "Y",
        "ord",
        "Very bad|Bad|OK|Good|Very good",
        [0, 1, 2, 3, 4],
    )
    q(
        k,
        "V.mask_duration",
        "How long can you wear the face mask before taking it off due to heat and other reasons?",
        "B",
        "ord",
        "Less than 1 minute|1–5 minutes|6–10 minutes|11–20 minutes|21–30 minutes|More than 30 minutes",
    )
    study(
        k,
        "Novi Sad",
        "Serbia",
        ["Main square", "Urban park", "Danube River quay"],
        3,
        "Meteorological observations 27–30 August 2020; online questionnaire refers to summer 2020",
        "06:00–09:00, 12:00–15:00 and 18:00–21:00 CEST",
        [3, 4, 5],
        season="summer",
        design="retrospective online questionnaire plus site monitoring",
        notes="Online questionnaire completion dates are separate from four meteorological monitoring days.",
    )
    k = p(
        "YDVVCGZX",
        "Question wording and responses reproduced in section 2.3, with clothing checklist in Figure 3.",
    )
    q(
        k,
        "1",
        "Have you done this survey before?",
        "A",
        "bin",
        "Yes|No",
        notes="Terminate if Yes.",
    )
    q(
        k,
        "2",
        "Have you been staying in Hong Kong in the past 6 months?",
        "P",
        "bin",
        "Yes|No",
    )
    q(
        k,
        "3",
        "In the past 15 min prior to the survey, have you been to (or stayed in) air-conditioned indoor spaces (cooled or heated spaces including bus, taxi, minibus, etc.)?",
        "B",
        "bin",
        "Yes|No",
    )
    q(
        k,
        "4",
        "What were you doing in the past 15 min prior to the survey?",
        "B",
        "choice",
        "Waiting for people or cars|resting|standing|sitting|working|grocery shopping|shopping|doing exercises|others",
    )
    q(
        k,
        "5",
        "Why do you choose to sit/stand at this particular place? (can choose more than one item)",
        "E",
        "multi",
        "In shade|under tree-cover|under sunshine|breezy|fresh air|views|have an appointment|no particular reason|going to school or work|close to home or office or school or station|others",
    )
    q(
        k,
        "6",
        "How do you feel in terms of thermal perception?",
        "T",
        "ord",
        "Very hot|hot|slightly warm|neutral|slightly cool|cold|very cold",
        [3, 2, 1, 0, -1, -2, -3],
        page=4,
    )
    q(
        k,
        "7",
        "Is the subject’s head/body exposed to direct sunlight? (observation by interviewer)",
        "E",
        "bin",
        "Yes|No",
        page=4,
    )
    q(
        k,
        "8",
        "How do you feel about the exposure to the sun?",
        "E",
        "ord",
        "Sun makes me uncomfortable|just right|not enough, I’d like to get more sun",
        [1, 0, -1],
        page=4,
    )
    q(
        k,
        "9",
        "How do you feel about the wind?",
        "E",
        "ord",
        "Stagnant|still|slightly still|just right|slightly windy|windy|very windy",
        [3, 2, 1, 0, -1, -2, -3],
        page=4,
    )
    q(
        k,
        "10",
        "How do you feel about the air, in terms of humidity?",
        "E",
        "ord",
        "Humid|just right|dry",
        [1, 0, -1],
        page=4,
    )
    q(
        k,
        "11",
        "How is your skin, in terms of wetness?",
        "H",
        "ord",
        "Drops of sweat|moist|just right|dry|very dry",
        [2, 1, 0, -1, -2],
        page=4,
    )
    q(
        k,
        "12",
        "Overall, what would you say about this place?",
        "T",
        "ord",
        "Very comfortable|comfortable|uncomfortable|very uncomfortable",
        [2, 1, -1, -2],
        page=4,
    )
    header(k, "time|location|gender|age", page=4)
    q(k, "B.sky", "Sky conditions at the time of survey", "E", "text", page=4)
    q(
        k,
        "B.activity",
        "Activity checklist",
        "B",
        "single",
        "Sitting|standing|walking",
        [1, 1.2, 2],
        unit="met",
        page=4,
    )
    q(
        k,
        "B.clothes",
        "Garment checklist",
        "B",
        "multi",
        "Hat|Vest (No sleeves)|T-shirt (Short sleeves)|Shirt (Long sleeves)|Jacket, Coat (Suit)|Wind breaker|Dress (No sleeves)|Dress (With sleeves)|Pants (Thin)|Pants (Thick)|Short pants|Skirt|Socks|Shoes|Thongs",
        page=4,
    )
    study(
        k,
        "Hong Kong",
        "China",
        ["Diverse urban sites with shaded/unshaded, windy/stagnant sublocations"],
        None,
        "Pilot 18–30 August 2006; large-scale survey November 2006–August 2007",
        "Summer 07:00–09:00; 12:00–14:00; 17:00–19:00",
        [3, 4, 5],
        season="summer and winter",
    )
    k = p("SHNGCXEE", "Thermal-environment questionnaire extract only.")
    q(
        k,
        "state",
        "At the moment, do you find it:",
        "T",
        "ord",
        "very cold|cool|neither cool nor warm|warm|very hot",
    )
    q(
        k,
        "sun",
        "What do you think of the sun at this moment? (only asked if sunny)",
        "E",
        "ord",
        "You would prefer more|OK|too much sun",
        condition="Sunny",
    )
    q(
        k,
        "wind",
        "What do you think of the wind at this moment?",
        "E",
        "ord",
        "stale|little wind|OK|windy|too much wind",
    )
    q(
        k,
        "humidity",
        "What do you think of the humidity at this moment?",
        "E",
        "ord",
        "damp|OK|dry",
    )
    q(k, "comfort", "Are you feeling comfortable?", "T", "bin", "yes|no")
    study(
        k,
        "Athens; Thessaloniki; Milan; Fribourg; Kassel; Cambridge; Sheffield",
        "Greece; Italy; Switzerland; Germany; United Kingdom",
        ["Two case-study sites in each of seven European cities"],
        14,
        "2001 and 2002; seasonal survey rounds",
        None,
        [1, 2, 3, 4],
        season="summer, autumn, winter and spring",
        design="multi-country RUROS field survey",
    )
