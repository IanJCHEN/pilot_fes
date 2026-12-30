"""2026-12-30. Source transcription for the sixth set of ten paper entries."""


def run(api):
    p, q, study, issue, header = api
    k = p("32D8Q5SH")
    q(k, "guardian.1", "Is your child a boy or a girl", "P", "bin", "Boy|Girl")
    for label, text, unit in [
        ("2", "How old is your child (years)", "years"),
        ("3", "What is your child’s height (cm)", "cm"),
        ("4", "How much does your child weigh (kg)", "kg"),
    ]:
        q(k, "guardian." + label, text, "P", "num", unit=unit)
    q(
        k,
        "guardian.5",
        "How long have you been here with your child",
        "B",
        "bin",
        "<15 mins|>15 mins",
    )
    q(
        k,
        "guardian.6",
        "How your child is dressed",
        "B",
        "multi",
        "Short-sleeved T-shirts|Long-sleeved T-shirts|Long-sleeved shirts|Fall clothes|Sweaters|Outerwear (thin)|Outerwear (thick)|Long outer pants|Fall pants|Short outer pants or skirts",
    )
    q(
        k,
        "child.1",
        "How do you feel now (thermal sensation vote)",
        "T",
        "ord",
        "cold|cool|medium|slightly hot|hot",
        [-2, -1, 0, 1, 2],
    )
    q(
        k,
        "child.2",
        "Are you comfortable now with (thermal comfort vote)",
        "T",
        "ord",
        "Comfortable|Slightly uncomfortable|Uncomfortable|Extremely uncomfortable",
    )
    q(k, "experimenter.1", "Time", "A", "time")
    q(k, "experimenter.2", "The child’s ongoing activities", "B", "text")
    q(
        k,
        "experimenter.3",
        "The thermal resistance of the children’s clothing is",
        "A",
        "num",
    )
    study(
        k,
        "Guangzhou",
        "China",
        ["Unshaded university campus square, 35 m × 91 m"],
        1,
        "29 October 2022; 7 July, 23–24 September, 2, 23 and 26 December 2023; 10 January 2024",
        "29 October 10:00–12:00/16:00–18:00; other dates afternoon, 16:00–20:00 depending on day",
        [4],
        season="autumn, summer and winter",
        notes="Eight fieldwork occasions; full per-day schedule in Table 1.",
    )
    k = p("N7YM6PD7")
    header(k, "date|time|location|age|gender|height|weight")
    q(k, "header.number", "No.", "A", "text")
    q(
        k,
        "activity",
        "Current activity",
        "B",
        "single",
        "Reclining|Seated quiet|Standing relaxed|Light activity|Medium activity|High activity",
    )
    q(k, "nationality", "Nationality", "P", "text")
    q(
        k,
        "clothing",
        "What is your clothing now?",
        "B",
        "single",
        "Shorts|Casual clothing|Light summer cloths|Street suit|Suit and cotton coat|Winter suit and coat|Other",
    )
    q(k, "clothing.other", "Other clothing", "B", "text")
    for label, text, realm, opts in [
        (
            "II.1a",
            "How do you experience/feel the present temperature?",
            "T",
            "Cold|Cool|Slightly cool|Neutral|Slightly warm|Warm|Hot",
        ),
        (
            "II.1b",
            "How would you prefer the temperature to be?",
            "T",
            "Much warmer|A bit warmer|No change|A bit cooler|Much cooler",
        ),
        (
            "II.2a",
            "How do you experience the air movement (windiness)?",
            "E",
            "Very high|High|Slightly high|Neither high nor low|Slightly low|Low|Very low",
        ),
        (
            "II.2b",
            "How would you prefer to have the air movement?",
            "E",
            "Much more air movement|A bit more air movement|No change|A bit less air movement|Much less air movement",
        ),
        (
            "II.3a",
            "How do you experience the humidity (wetness fraction)?",
            "E",
            "Very humid|Humid|Slightly humid|Neither humid nor dry|Slightly dry|Dry|Very dry",
        ),
        (
            "II.3b",
            "How would you prefer the humidity to be?",
            "E",
            "Much drier|A bit drier|No change|A bit more humid|Much more humid",
        ),
        (
            "II.4",
            "How would you rate your overall comfort at this moment?",
            "T",
            "Very comfortable|Moderately comfortable|Slightly comfortable|Neutral|Slightly uncomfortable|Moderately uncomfortable|Very uncomfortable",
        ),
    ]:
        q(
            k,
            label,
            text,
            realm,
            "ord",
            opts,
            page=13 if label in ["II.3b", "II.4"] else 12,
        )
    q(
        k,
        "II.5",
        "What measures would you prefer to take if you felt it is too hot?",
        "B",
        "choice",
        "Move to shaded place|Open umbrella/wear hat|Get more to drink|Reduce clothing|Nothing/go away",
        page=13,
    )
    for label, text in [
        ("III.1", "If you are not Dutch, how long have you been in The Netherlands?"),
        ("III.2", "Why do you come to this specific location at the campus?"),
        ("III.3", "How long have you been to this specific location?"),
        ("III.4", "How often do you come to this specific location?"),
        ("III.5", "Where have you been in the last 15/20 minutes?"),
        ("III.6", "What activities have you done in the last 15/20 minutes?"),
    ]:
        q(k, label, text, "P" if label == "III.1" else "B", "text", page=13)
    study(
        k,
        "Groningen",
        "Netherlands",
        ["Five green-space locations at Zernike Campus"],
        5,
        "Summer 2014; exact field dates require methods/table confirmation",
        None,
        [1, 2, 3, 5],
        season="warm/cloudless summer days",
    )
    k = p(
        "M7BHCHPC",
        "Appendix is explicitly marked Winter Edition although methods describe summer fieldwork; preserve version mismatch.",
    )
    q(k, "I.1", "Gender", "P", "bin", "Male|Female", list("AB"))
    q(
        k,
        "I.2",
        "Age",
        "P",
        "ord",
        "18 years old and below|19–35 years old|36–60 years old|60 years old and above",
        list("ABCD"),
    )
    q(
        k,
        "I.3",
        "Identity",
        "P",
        "single",
        "Local resident (within 5 years, more than 5 years)|Tourist",
        list("AB"),
    )
    for sub, opts in [
        (
            "Upper Garment",
            "Long-sleeved Shirt|Cotton/Knitwear|Sweater|Thick Coat|Cotton Padded Jacket|Down Jacket",
        ),
        ("Lower Garment", "Long Skirt|Capri Pants|Long Pants|Cotton Pants"),
        ("Headwear", "Sun Hat|Sun Umbrella|Knitted Hat|Cotton Hat"),
        (
            "Footwear",
            "Sports Shoes|Canvas Shoes|Sneakers|Leather Shoes|Cotton Shoes|Snow Boots",
        ),
    ]:
        q(
            k,
            "I.4." + sub,
            "Clothing when receiving the questionnaire",
            "B",
            "multi",
            opts,
            sub=sub,
            group="I.4",
        )
    q(
        k,
        "I.5",
        "Spatial situation of the location at the time of the survey",
        "E",
        "single",
        "Street|Alley|Riverside",
        list("ABC"),
    )
    q(
        k,
        "I.6",
        "Greenery situation of the location at the time of the survey (multiple choices)",
        "E",
        "multi",
        "Under Deciduous Trees|Next to Shrubs|Next to Lawns|No Greenery",
        list("ABCD"),
    )
    q(
        k,
        "I.7",
        "Building shading situation of the location at the time of the survey",
        "E",
        "single",
        "No shading|Open-air Style|Veranda Style|Arcade Style|Eaves Style",
        list("ABCDE"),
    )
    q(
        k,
        "I.8",
        "Water body situation of the location at the time of the survey",
        "E",
        "bin",
        "With water body (within 1 m, about 3 m away)|Without water body",
        list("AB"),
    )
    q(
        k,
        "I.9",
        "Direction of the water body at the location at the time of the survey",
        "E",
        "single",
        "East|South|West|North|Below",
        list("ABCDE"),
    )
    q(
        k,
        "I.10",
        "The physical activity before the test is",
        "B",
        "single",
        "Sedentary sitting|Sitting with minimal activity|Stationary standing|Standing with minimal activity|Intense exercise|Slow walking|Fast walking",
    )
    for label, text, realm, opts in [
        (
            "II.1",
            "thermal sensation",
            "T",
            "Hot|Warm|Slightly warm|Neutral|Slightly cool|Cool|Very cold",
        ),
        (
            "II.2",
            "moisture sensation",
            "E",
            "Very humid|Humid|Slightly humid|Neutral|Slightly dry|Dry|Very dry",
        ),
        (
            "II.3",
            "perception of air velocity",
            "E",
            "Very Strong|Strong|Slightly Strong|Neutral|Slightly Weak|Quite Weak|Very Weak",
        ),
        (
            "II.4",
            "Sunlight intensity",
            "E",
            "Very Strong|Strong|Slightly Strong|Neutral|Slightly Weak|Quite Weak|Very Weak",
        ),
        (
            "II.5",
            "Thermal comfort",
            "T",
            "Extremely Comfortable|Relatively Comfortable|Comfortable|Neutral|Uncomfortable|Relatively Uncomfortable|Extremely Uncomfortable",
        ),
    ]:
        q(k, label, text, realm, "ord", opts, [3, 2, 1, 0, -1, -2, -3])
    header(k, "date|time|location")
    for f in [
        "Air temperature",
        "Relative Humidity",
        "Air velocity",
        "Black Globe Temperature",
    ]:
        q(k, "record." + f, f, "A", "num")
    study(
        k,
        "Nanxun (Huzhou)",
        "China",
        ["Three typical waterfront spaces in Nanxun Ancient Town"],
        3,
        "Methods state July 16–18, 2021 and four measurement days; day-count/date-span conflict retained",
        "09:00–18:00",
        [2, 3, 4],
        season="summer fieldwork; Winter Edition appendix",
        notes="One space tested per day with fourth day checking missing data; dates require clarification.",
    )
    k = p("XLQJEM3W")
    q(
        k,
        "1.sensation",
        "Please tick the scale to indicate how you feel at the moment.",
        "T",
        "graphic",
        "Cold|Cool|Slightly cool|Neutral|Slightly Warm|Warm|Hot",
        [-3, -2, -1, 0, 1, 2, 3],
    )
    q(
        k,
        "1.pref",
        "Would you like to be (circle appropriate answer)?",
        "T",
        "ord",
        "Warmer|No change|Cooler",
    )
    q(
        k,
        "2",
        "Would you like (circle appropriate answer)?",
        "E",
        "ord",
        "More air movement|No change|Less air movement",
        sub="Wind",
    )
    q(
        k,
        "3",
        "Would you like (circle appropriate answer)?",
        "E",
        "ord",
        "More sun|No change|More shade",
        sub="Sun",
    )
    q(
        k,
        "4",
        "Circle all the items closest to what you are wearing at this moment.",
        "B",
        "multi",
        "Shorts OR short skirts|Jeans OR other long pants OR long skirts|Jumper OR/AND jacket|Vest OR single top|Short sleeved shirt|Long sleeved shirt|Shoes OR/and socks|Sandals OR thongs",
    )
    q(
        k,
        "4.colour",
        "Are your cloths mainly light or dark?",
        "B",
        "single",
        "Light|Neutral|Dark",
    )
    q(
        k,
        "5",
        "Please tick the scale to indicate how you feel at the moment.",
        "T",
        "graphic",
        "Very comfortable|Comfortable|Slightly uncomfortable|Uncomfortable",
        [0, 1, 2, 3],
    )
    study(
        k,
        "Guangzhou",
        "China",
        [
            "South China University of Technology campus, six points including distributor square, pilotis and lawns"
        ],
        6,
        "4–6 July 2010",
        None,
        [2, 3],
        season="summer",
        count_unit="measurement points within one campus",
    )
    k = p("K22ZCYRE")
    header(k, "age|gender|height|weight|date|time|location")
    q(k, "name", "Name", "P", "text")
    q(
        k,
        "1",
        "Overall thermal sensation vote",
        "T",
        "graphic",
        "unbearably cold|very cold|cold|cool|slightly cool|neutral|slightly warm|warm|hot|very hot|unbearably hot",
        list(range(-5, 6)),
    )
    q(
        k,
        "2",
        "Overall thermal comfort vote",
        "T",
        "graphic",
        "very uncomfortable|uncomfortable|slightly uncomfortable|neutral|slightly comfortable|comfortable|very comfortable",
        list(range(-3, 4)),
    )
    q(
        k,
        "3",
        "Physical fitness index",
        "H",
        "graphic",
        "very tired|tired|slightly tired|neutral|slightly energetic|energetic|very energetic",
        list(range(-3, 4)),
    )
    q(
        k,
        "4",
        "Emotional valence index",
        "Y",
        "graphic",
        "very bored|bored|slightly bored|neutral|slightly pleased|pleased|very pleased",
        list(range(-3, 4)),
    )
    q(
        k,
        "5",
        "Thermal acceptability vote",
        "T",
        "graphic",
        "completely unacceptable|unacceptable|acceptable|completely acceptable",
        [-2, -1, 1, 2],
    )
    for sub in [
        "Forehead",
        "chest",
        "back",
        "forearm",
        "upper arm",
        "hand",
        "thigh",
        "calf",
        "foot",
        "neck",
        "ear",
    ]:
        q(
            k,
            "local." + sub,
            "Local thermal sensation vote",
            "T",
            "graphic",
            "unbearably cold|very cold|cold|cool|slightly cool|neutral|slightly warm|warm|hot|very hot|unbearably hot",
            list(range(-5, 6)),
            sub=sub,
            group="local",
        )
    study(
        k,
        "Harbin",
        "China",
        ["Stalin Waterfront Park sunshine and tree-shaded strolling pathways"],
        2,
        "22–23 June 2019; 9–10 January 2020",
        "Morning preparation 09:30, outdoor walk 10:00–11:00; afternoon session 12:30–14:30; questionnaires every 5 minutes",
        [4, 6, 7],
        season="summer and winter",
        design="repeated physiological/psychological park-walk experiment",
        count_unit="pathway conditions within one park",
    )
    k = p("2FYB6QCC")
    header(k, "age|gender|height|weight|date|time")
    for text in ["Serial number", "SIM", "Body’s core temperature"]:
        q(
            k,
            "header." + text,
            text,
            "A",
            "text" if text in ["Serial number", "SIM"] else "num",
        )
    q(
        k,
        "overall",
        "Overall thermal sensation vote",
        "T",
        "graphic",
        "very cool|cool|slightly cool|neutral|slightly hot|hot|very hot",
        list(range(-3, 4)),
    )
    q(
        k,
        "comfort",
        "Thermal comfort vote",
        "T",
        "graphic",
        "very uncomfortable|uncomfortable|slightly uncomfortable|neutral|slightly comfortable|comfortable|very comfortable",
        list(range(-3, 4)),
    )
    q(
        k,
        "fitness",
        "Physical fitness index vote",
        "H",
        "graphic",
        "very active|active|slightly active|neutral|slightly tired|tired|very tired",
        list(range(-3, 4)),
    )
    q(
        k,
        "pleasure",
        "Thermal pleasure index vote",
        "T",
        "graphic",
        "very unpleasant|unpleasant|slightly unpleasant|neutral|slightly pleasant|pleasant|very pleasant",
        list(range(-3, 4)),
    )
    for sub in [
        "forehead",
        "neck",
        "breast",
        "back",
        "upper arm",
        "thigh",
        "lower arm",
        "lower leg",
        "hand",
        "foot",
    ]:
        q(
            k,
            "local." + sub,
            "Local thermal sensation vote",
            "T",
            "graphic",
            "very cool|cool|slightly cool|neutral|slightly hot|hot|very hot",
            list(range(-3, 4)),
            sub=sub,
            group="local",
            notes="Local chart labels copied from displayed sensation categories; numeric ticks are not explicit at each local point.",
        )
    study(
        k,
        "Harbin",
        "China",
        ["Stalin Park sunny pathway", "Stalin Park tree-shaded pathway"],
        2,
        None,
        "10:00–12:00 and 12:30–14:30; each experiment two hours, outdoor stage one hour",
        [4, 6, 7],
        season="summer",
        design="small-sample physiological pathway experiment",
        count_unit="pathways within one park",
    )
    k = p("R25P482S")
    q(k, "gender", "Gender", "P", "bin", "male|female", [1, 2])
    q(k, "age", "Age", "P", "ord", "<17|18–40|41–65|>65", [1, 2, 3, 4])
    q(
        k,
        "activity",
        "Activity in last 10 mins",
        "B",
        "single",
        "sitting|standing|walking|running|other",
        [1, 2, 3, 4, 5],
    )
    q(
        k,
        "comfort",
        "Thermal comfort",
        "T",
        "ord",
        "uncomfortable|slightly uncomfortable|neutral|slightly comfortable|comfortable",
        [-4, -2, 0, 2, 4],
    )
    q(
        k,
        "sensation",
        "Thermal sensation",
        "T",
        "ord",
        "much cool|cool|slightly cool|neutral|slightly warm|warm|much warm",
        [-4, -3, -2, 0, 2, 3, 4],
    )
    q(
        k,
        "facilities",
        "More shading/Cooling facilities required?",
        "E",
        "bin",
        "yes|no",
        [1, 2],
    )
    q(
        k,
        "facility_type",
        "Shading facilities prefer",
        "E",
        "bin",
        "plants|shade structures",
        [1, 2],
    )
    study(
        k,
        "Hangzhou",
        "China",
        [
            "Four Hangzhou Canal waterfront green spaces; Sanbao Waterfront Green Space used for validation"
        ],
        4,
        "October–November 2023",
        "13:30–18:00",
        [1, 4, 6],
        season="autumn",
        notes="Additional validation space is named; distinguish four primary spaces from separate validation site.",
    )
    k = p("5U2TNVMD")
    rows = [
        (
            "1",
            "What is the most accurate description of your thermal sensation feeling at this moment?",
            "T",
            "Very cold|Cold|Cool|Slightly cool|Neutral|Slightly warm|Warm|Hot|Very hot",
        ),
        (
            "2",
            "What is the sun’s relative position to you?",
            "E",
            "In front of me|Behind me|At my left side|At my right side|Cloudy/Shaded by buildings/Shaded by trees",
        ),
        (
            "3",
            "What is the most accurate description of your thermal comfort status at this moment?",
            "T",
            "I feel very uncomfortable|I feel uncomfortable|I feel neither comfortable nor uncomfortable|I feel comfortable|I feel very comfortable",
        ),
        (
            "4",
            "What is your evaluation of the air temperature at this moment?",
            "T",
            "Very low|Low|A little bit low|Just right|A little bit high|High|Very high",
        ),
        (
            "5",
            "What is your evaluation of the sunlight at this moment?",
            "E",
            "Very weak|Weak|A little bit weak|Just right|A little bit strong|Strong|Very strong",
        ),
        (
            "6",
            "What is your evaluation of the wind speed at this moment?",
            "E",
            "Very weak|Weak|A little bit weak|Just right|A little bit strong|Strong|Very strong",
        ),
        (
            "7",
            "What is your evaluation of the humidity at this moment?",
            "E",
            "Very dry|Dry|A little bit dry|Just right|A little bit humid|Humid|Very humid",
        ),
        (
            "8",
            "What is the most accurate description of your level of acceptability for the current thermal environment?",
            "T",
            "Very unacceptable, I would like to go indoors immediately|Slightly unacceptable, but I can bear with it for a while|There is no feeling of unacceptance, I neither hate it nor like it|Very acceptable, I would like to stay here for a bit longer",
        ),
    ]
    for label, text, realm, opts in rows:
        q(
            k,
            label,
            text,
            realm,
            "single" if label == "2" else "ord",
            opts,
            list("ABCDEFGHI")[: len(opts.split("|"))],
        )
    study(
        k,
        "Beijing",
        "China",
        ["Tsinghua University campus walking route with nine stopping points"],
        9,
        "April–August 2021; five spring dates and seven summer dates",
        "10:00–13:00; three one-hour experiments per day",
        [3, 4],
        season="spring and summer",
        design="dynamic outdoor thermal-walk experiment",
        count_unit="stopping points on one route",
    )
    k = p("XAHVYPMQ")
    header(k, "date|time|age|gender|height|weight", page=20)
    q(k, "spot", "Spot", "A", "single", "1|2|3|4|5|6", page=20)
    q(
        k,
        "1",
        "How long have you been here?",
        "B",
        "ord",
        "Less than 5 min|5–10 min|More than 5 min",
        page=20,
        notes="Overlapping duration categories printed; retained.",
    )
    q(
        k,
        "2",
        "What was the main activity in the past 15 min?",
        "B",
        "single",
        "Stand|Sit|Light activity (walking, walking the dog, stretching)|Appropriate exercise (equipment, brisk walking, jogging, dancing)|Vigorous exercise (running, skipping, ball games)",
        page=21,
    )
    q(
        k,
        "3",
        "How hot or cold do you feel right now?",
        "T",
        "ord",
        "Very cold|Cold|Cool|Neutral|Warm|Hot|Very hot",
        [-3, -2, -1, 0, 1, 2, 3],
        page=21,
    )
    q(
        k,
        "4",
        "How comfortable do you feel about the current climate?",
        "T",
        "ord",
        "Very uncomfortable|Uncomfortable|Neutral|Comfortable|Very comfortable",
        [-2, -1, 0, 1, 2],
        page=21,
    )
    q(
        k,
        "5",
        "How do you feel about the outdoor air quality now?",
        "E",
        "ord",
        "Good|Fair|Moderate|Poor|Severe",
        [-2, -1, 0, 1, 2],
        page=21,
    )
    q(
        k,
        "6",
        "How do you accept the current climate environment?",
        "T",
        "ord",
        "Completely unacceptable|Unacceptable|Moderate|Acceptable|Completely acceptable",
        page=21,
    )
    for sub, ends in [
        ("temperature", ("Colder", "Hotter")),
        ("wind", ("Less wind", "More wind")),
        ("humidity", ("Drier", "More moist")),
        ("shade", ("More shade", "Less shade")),
    ]:
        q(
            k,
            "7." + sub,
            "What are your expectations for the current environment?",
            "T" if sub == "temperature" else "E",
            "ord",
            [ends[0], "Unlabelled -1", "Unlabelled 0", "Unlabelled +1", ends[1]],
            [-2, -1, 0, 1, 2],
            sub=sub,
            group="7",
            page=21,
        )
    q(
        k,
        "8",
        "What are the main factors that influence your choice of activity venue within the community? (Multiple selections allowed)",
        "E",
        "multi",
        "Comfortable temperature|Sunshine|Breeze|Good green environment|Short distance (high accessibility)|Activity facilities|Commercial services|Leisure facilities|Open space|Private space",
        page=21,
    )
    q(k, "9", "Do you have a regular fitness routine?", "B", "bin", "Yes|No", page=21)
    q(
        k,
        "10",
        "How much time do you spend in the community on average every day?",
        "B",
        "ord",
        "0–15 min|15–30 min|30–60 min|1–2 h|More than 3 h",
        page=21,
    )
    q(k, "10.period", "Activity time period from to o’clock", "B", "text", page=21)
    q(
        k,
        "11",
        "Where do you most often go for activities or sports in the community in this season?",
        "B",
        "choice",
        "Relatively open main square of the community|Open space between residential buildings|Community trails|Building overhead|Fitness equipment area|Leisure seats/pavilions next to green landscapes|Basketball courts/badminton courts/other professional sports venues|Leisure space near commercial areas",
        page=21,
    )
    q(
        k,
        "11.activity",
        "What is your main activity?",
        "B",
        "single",
        "Light activities: sitting quietly, walking, chatting|Moderate-intensity activities: brisk walking, dancing|High-intensity activities: jogging, skipping, cycling|Others",
        page=21,
    )
    q(
        k,
        "11.frequency",
        "How often do you do activities?",
        "B",
        "single",
        "1–2 times a week|3–5 times a week|Almost every day",
        page=21,
    )
    study(
        k,
        "Wuhan",
        "China",
        [
            "Six typical community monitoring points per questionnaire; multiple residential communities"
        ],
        6,
        "Winter 20–23 January 2024 and summer 27–30 July 2024; paper describes three measurement days per season",
        "08:00–18:00",
        [3, 4, 6],
        season="winter and summer",
        count_unit="typical monitoring points",
        notes="Six total field days and four-day calendar spans need reconciliation; retain both source statements.",
    )
    k = p("X9W76WKA")
    header(k, "date|age|gender")
    q(
        k,
        "2",
        "Where is your former place of residence?",
        "P",
        "single",
        "Urban Areas|Town|Suburbs|Industrial Estates|Rural Areas",
        list("ABCDF"),
    )
    q(k, "3", "How long have you lived in Nanjing?", "P", "num", unit="months")
    q(k, "4", "What are you wearing now?", "B", "bin", "Jacket|T-shirt", list("AB"))
    q(
        k,
        "5",
        "What do you think the maximum temperature is?",
        "T",
        "ord",
        "≤26|27–29|29–31|31–33|33–35|35–37|37–39|39–41|41–43|43–45|45–47|47–49|49–51|≥51",
        list("ABCDEFGHIJKLMN"),
        unit="°C",
    )
    q(
        k,
        "6",
        "Rate the comfort level of this weather.",
        "T",
        "ord",
        "Very comfortable|Comfortable|Normal|Uncomfortable|Very uncomfortable",
        list("ABCDE"),
    )
    q(
        k,
        "7",
        "What is your perception of humidity today?",
        "E",
        "ord",
        "Very damp|Damp|Normal|Dry|Very low",
        list("ABCDE"),
    )
    q(
        k,
        "8",
        "What do you think about the strength of the solar radiation today?",
        "E",
        "ord",
        "Very weak|Weak|Normal|Strong|Very strong",
        list("ABCDE"),
    )
    q(
        k,
        "9",
        "What do you think of the wind speed today?",
        "E",
        "ord",
        "Comparatively high|High|Normal|Low|Very low",
        list("ABCDE"),
    )
    q(
        k,
        "10.duration",
        "For how long do you exercise at a time (on average)?",
        "B",
        "ord",
        "≤20|20–40|40–60|60–80|80–100|100–120|≥120",
        list("ABCDEFG"),
        unit="minutes",
        condition="Not applicable if does not exercise",
    )
    q(
        k,
        "10.frequency",
        "How often do you exercise?",
        "B",
        "ord",
        "1 day|2 days|3 days|4 days|5 days|6 days|1–2 weeks|≥2 weeks",
        list("ABCDEFGH"),
    )
    q(
        k,
        "11",
        "Do you have any of the following conditions?",
        "H",
        "single",
        "Cold|Stomach Upset|Respiratory Disease|None",
        list("ABCD"),
    )
    q(
        k,
        "12",
        "Do you have any of the following conditions? (Multiple-Choice Questions)",
        "H",
        "multi",
        "Myocarditis|Coronary Disease|Hypertension|Hyperglycaemia|Hyperlipidemia|Heart Disease|Cerebrovascular Disease|Pneumonia|Diabetes|None",
        list("ABCDEFGHIJ"),
    )
    q(k, "13", "How do you feel?", "Y", "bin", "Bad|Not Bad", list("AB"))
    study(
        k,
        "Nanjing",
        "China",
        ["Sports field at Nanjing University of Information Science & Technology"],
        1,
        None,
        None,
        [2, 3],
        season="summer",
        notes="Exact field dates and time windows require table/methods confirmation.",
    )
