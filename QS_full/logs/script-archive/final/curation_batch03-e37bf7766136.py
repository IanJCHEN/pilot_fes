"""2026-12-30. Source transcription for Amsterdam, Karlsruhe, Lai/Lam and VR studies."""


def run(api):
    p, q, study, issue, header = api
    k = p(
        "XVYZA4G3",
        "Table 2 covers the 2015 and 2016 survey versions; version-specific questions are flagged.",
    )
    header(k, "time|location|age|gender")
    q(k, "1c", "In sun or shade", "E", "bin", "Sun|shade")
    q(k, "2c", "How do you feel today?", "Y", "ord", "Very bad|bad|fair|good|very good")
    for sub, opts in [
        ("Upper body", "Sleeveless|short sleeves|long sleeves|shirtless"),
        ("Lower body", "Short trousers or skirt|long trousers or skirt"),
        ("Vest or jacket", "Vest|sweater|jacket|raincoat"),
        ("Accessories", "Sunglasses|cap|hat|umbrella"),
    ]:
        q(k, "2d." + sub, "Clothing", "B", "multi", opts, sub=sub, group="2d")
    q(
        k,
        "2e",
        "Activity level for the past 15 min",
        "B",
        "single",
        "Lying|sitting|standing|walking|running|biking",
    )
    q(k, "2f.i", "Do you live in Amsterdam?", "P", "bin", "Yes|no")
    q(k, "2f.ii", "What is your home country?", "P", "text")
    q(
        k,
        "2f.iii",
        "For how long are you in the Netherlands?",
        "P",
        "text",
        notes="Hours/days/years entry blanks.",
    )
    q(k, "2g.i", "For how long are you at this specific location?", "B", "text")
    q(k, "2g.ii", "Where were you before?", "B", "text")
    q(k, "2g.iii", "Were you outdoors 5 min ago?", "B", "bin", "Yes|no")
    q(
        k,
        "2g.iv",
        "Are you on your way to another destination or is this location your (temporary) destination?",
        "B",
        "bin",
        "On the way|destination",
        notes="2016 survey only.",
    )
    q(
        k,
        "3a",
        "How are you feeling now?",
        "T",
        "ord",
        "Cold|cool|slightly cool|neutral|slightly warm|warm|hot",
    )
    q(
        k,
        "3b",
        "Do you find this environment thermally:",
        "T",
        "ord",
        "Comfortable|slightly uncomfortable|uncomfortable|very uncomfortable",
    )
    q(
        k,
        "3c",
        "How would you prefer it to be now:",
        "T",
        "ord",
        "Cooler|no change|warmer",
    )
    q(
        k,
        "3d",
        "On thermal level, this environment is for me:",
        "T",
        "bin",
        "Acceptable|unacceptable",
    )
    q(
        k,
        "3e",
        "How many degrees do you think it is?",
        "T",
        "num",
        unit="°C",
        notes="2016 survey only.",
    )
    for label, text, opts in [
        (
            "3f",
            "How do you experience the sun at this moment?",
            "I prefer more|OK|too much sun",
        ),
        (
            "3g",
            "How do you experience the wind at this moment?",
            "Too little wind|OK|too much wind",
        ),
        (
            "3h",
            "How do you experience the humidity at this moment?",
            "Too damp|OK|too dry",
        ),
    ]:
        q(k, label, text, "E", "ord", opts, notes="2015 survey only.")
    study(
        k,
        "Amsterdam",
        "Netherlands",
        ["21 sunlit/shaded locations in parks, streets, squares and near water bodies"],
        21,
        "12 hot days during June–August 2015 and 2016; exact site/date schedule in Table 1",
        "Noon to late afternoon",
        [1, 2, 3, 4],
        season="summer",
    )
    k = p(
        "M3QDAIJD",
        "German source wording is retained. ISO references do not supply unprinted numeric codes.",
    )
    header(k, "date")
    q(k, "id", "ID", "A", "text")
    for phase in [
        "weniger als 5 Minuten außerhalb des Teststands",
        "15 Minuten außerhalb des Teststands",
        "30 Minuten außerhalb des Teststands",
    ]:
        for sub, text, opts in [
            (
                "1",
                "Wie empfinden Sie das Klima?",
                "kalt|kühl|etwas kühl|neutral|etwas warm|warm|heiß",
            ),
            (
                "2",
                "Wie beurteilen Sie das Klima? Ich hätte es lieber...",
                "viel wärmer|wärmer|etwas wärmer|weder wärmer noch kühler|etwas kühler|kühler|viel kühler",
            ),
        ]:
            q(k, phase + "." + sub, text, "T", "ord", opts, sub=phase, group=phase)
        q(k, phase + ".time", "Uhrzeit", "A", "time", sub=phase, group=phase)
        q(
            k,
            phase + ".wind",
            "Windgeschwindigkeit",
            "A",
            "num",
            unit="m/s",
            sub=phase,
            group=phase,
        )
        q(
            k,
            phase + ".wind_ws",
            "Windgeschwindigkeit (WS)",
            "A",
            "num",
            unit="m/s",
            sub=phase,
            group=phase,
        )
        q(
            k,
            phase + ".storm",
            "stürmisch",
            "E",
            "bin",
            "Ja|Nein",
            sub=phase,
            group=phase,
        )
    q(
        k,
        "clothing",
        "Bekleidung",
        "B",
        "choice",
        "Jacke|Fleece",
        notes="Clothing field visible in first phase.",
    )
    study(
        k,
        "Karlsruhe",
        "Germany",
        [
            "LOBSTER climate chamber and adjacent outdoor route at Karlsruhe Institute of Technology"
        ],
        1,
        "2015: winter 13 January–7 February; spring 7 April–30 May; summer 23 June–16 July; 36 sessions",
        "Indoor five-hour exposure; outdoor votes at <5, 15 and 30 minutes; indoor reference vote 12:30",
        [2, 3, 5, 7],
        season="winter, spring, summer",
        design="controlled indoor-to-outdoor acclimatization experiment",
        count_unit="test facility with adjacent route",
    )
    k = p("LXTM3BQY")
    header(k)
    q(
        k,
        "occupation",
        "Current occupation or occupation before retirement",
        "P",
        "text",
    )
    q(
        k,
        "activity",
        "Your current activity",
        "B",
        "single",
        "Exercising (Light)|Exercising (Medium)|Exercising (Heavy)|Chatting (Standing)|Chatting (Seated)|Strolling|Resting|Attending to Children",
        list(range(1, 9)),
    )
    q(
        k,
        "clothing",
        "What are you wearing right now?",
        "B",
        "multi",
        "T-Shirt (Short Sleeves)|T-Shirt (Long Sleeves)|Shorts OR Short Skirt|Long Pants OR Long Skirt|Vest|Sport Skirt|Jacket",
        list(range(1, 8)),
    )
    q(
        k,
        "clothing.other",
        "If you are wearing other clothing, please specify",
        "B",
        "text",
    )
    q(
        k,
        "sensation",
        "Please describe your current thermal sensation",
        "T",
        "ord",
        "Cold|Cool|Slightly Cool|Neutral|Slightly Warm|Warm|Hot",
        [-3, -2, -1, 0, 1, 2, 3],
    )
    for sub, opts in [
        ("Temperature", "Warmer|Unchanged|Lower"),
        ("Wind Speed", "Stronger|Unchanged|Weaker"),
        ("Humidity", "Damper|Unchanged|Drier"),
        ("Solar Radiation", "Stronger|Unchanged|Weaker"),
    ]:
        q(
            k,
            "preference." + sub,
            "What are your preferences in regard to the following meteorological parameters?",
            "T" if sub == "Temperature" else "E",
            "ord",
            opts,
            sub=sub,
            group="preference",
        )
    q(
        k,
        "comfort",
        "Please describe your overall comfort level",
        "T",
        "ord",
        "Uncomfortable|Acceptable|Comfortable",
        [-1, 0, 1],
    )
    study(
        k,
        "Tianjin",
        "China",
        ["Fenghu Park, city-center public park"],
        1,
        "11 field surveys between 13 March 2012 and 8 January 2013",
        "10:00–16:00",
        [1, 2, 3],
        season="cold, shoulder and hot seasons",
    )
    k = p("DLE68VCC", "Figure 3 displays the selected part of a questionnaire.")
    header(k, "date|time|gender")
    q(k, "location", "Location", "A", "bin", "The Park|The Square", [1, 2])
    q(k, "exposure", "Under", "E", "bin", "Sun|Shade", [1, 2])
    q(
        k,
        "age",
        "Age",
        "P",
        "ord",
        "<10|11–20|21–35|36–50|41–50|51–65|66–80|>81",
        list(range(1, 9)),
        notes="Printed age bins overlap at 41–50; retain source anomaly.",
    )
    q(
        k,
        "activity",
        "Activity: for the LAST 30 MINUTES, you’ve been mainly:",
        "B",
        "single",
        "Attending Children (Seated)|Attending Children (Standing)|Charting (Seated)|Charting (Standing)|Exercising|Strolling|Playing|Other (Please specify)",
        list(range(1, 9)),
    )
    q(k, "activity.other", "Other (Please specify)", "B", "text")
    q(
        k,
        "clothing",
        "Clothing: please tick the clothes you are wearing at this moment (Multiple choices)",
        "B",
        "multi",
        "T-Shirt (Short sleeves)|T-Shirt (Long sleeves)|Shorts OR short skirt|Long Pants OR long skirt|Vest|Sport Skirt|Jacket|Other (Please specify)",
        list(range(1, 9)),
    )
    q(k, "clothing.other", "Other clothing (Please specify)", "B", "text")
    for sub, opts in [
        ("Temperature", "Cold|Neutral|Hot"),
        ("Humidity", "Dry|Neutral|Humid"),
        ("Wind", "Weak|Pleasant|Windy"),
        ("Sun", "Weak|Pleasant|Strong"),
    ]:
        q(
            k,
            "weather." + sub,
            "Please tick your feeling about the following weather conditions at this moment",
            "T" if sub == "Temperature" else "E",
            "ord",
            opts,
            [1, 2, 3],
            sub=sub,
            group="weather",
        )
    q(
        k,
        "comfort",
        "How do you feel?",
        "T",
        "ord",
        "Uncomfortable|Acceptable|Comfortable",
        [1, 2, 3],
    )
    q(
        k,
        "frequency",
        "How often will you come to outdoors?",
        "B",
        "single",
        "Seldom|1 or 2 times per week|Once a day|Twice a day|Other (Please indicate)",
        [1, 2, 3, 4, 5],
    )
    q(k, "frequency.other", "Other (Please indicate)", "B", "text")
    q(
        k,
        "duration",
        "How long will you stay in this place?",
        "B",
        "ord",
        "<15 min|15–30 min|30–60 min|>1 hour",
        [1, 2, 3, 4],
    )
    q(
        k,
        "reasons",
        "Why did you choose this place? (Multiple choice)",
        "E",
        "multi",
        "Thermal comfort|Convenience (close to home, shop, etc.)|Functionality|Quiet|Air Quality|Beauty|Safety|Other (Please specify)",
        list(range(1, 9)),
    )
    q(k, "reasons.other", "Other (Please specify)", "E", "text")
    study(
        k,
        "Wuhan",
        "China",
        ["Housing-community park", "Housing-community square"],
        2,
        "20 August–27 November 2011",
        "Mainly 08:00–12:00 and 15:00–21:00; confirm exact interview schedule in methods",
        [2],
        season="summer and autumn",
    )
    k = p("GWB283AN")
    header(k, "date|age|gender|height|weight")
    for sub, opts in [
        ("Hat", "thick|thin|none"),
        ("Dress shirt", "long-sleeved|short-sleeved|none"),
        ("Sweaters", "thick|thin|none"),
        ("Hoodie", "thick|thin|none"),
        ("Jacket", "insulated|thick|thin|none"),
        ("Trousers", "sweatpants|jeans thick|jeans thin|shorts"),
        ("Socks", "ankle length|calf length|knee length|none"),
        ("Shoes", "boots|basics|slippers"),
    ]:
        q(
            k,
            "clothes." + sub,
            "Please circle the clothes you wear",
            "B",
            "single",
            opts,
            sub=sub,
            group="clothes",
        )
    q(
        k,
        "clothes.other",
        "Please indicate other clothes if not included above",
        "B",
        "text",
    )
    q(k, "colour", "Color of your jacket and trousers", "B", "text")
    q(
        k,
        "sensation",
        "Thermal sensation can be described as follows",
        "T",
        "graphic",
        "Cold|Cool|Slightly Cool|Neutral|Slightly Warm|Warm|Hot",
        [-3, -2, -1, 0, 1, 2, 3],
        minimum=-3,
        maximum=3,
        notes="Continuous responses explicitly permitted, e.g. 0.7 or −2.3; indoors every 10 min, outdoors every 5 min.",
    )
    study(
        k,
        "Tianjin; West Lafayette",
        "China; USA",
        ["Tianjin test site", "West Lafayette test site"],
        2,
        "West Lafayette 6 March–25 September 2016; Tianjin 21 May–14 December 2016",
        None,
        [2, 3],
        season="cold, mild and hot conditions",
        design="indoor-to-outdoor physiological experiment",
    )
    k = p("PJB2LSFL")
    header(k, "date|time|location")
    q(
        k,
        "weather",
        "Weather condition",
        "E",
        "single",
        "sunny|partly cloudy|cloudy",
        [1, 2, 3],
    )
    q(k, "gender", "Gender", "P", "bin", "Male|Female", [1, 0])
    q(k, "age", "Age", "P", "ord", "17–24|25–44|45–64|65+", [1, 2, 3, 4])
    q(k, "origin", "Origin (Province and city)", "P", "text")
    q(
        k,
        "residence",
        "How long have you been to Guangzhou/Zhuhai?",
        "P",
        "ord",
        "<3 months|3–12 months|1–3 yrs|3–10 yrs|>10 yrs",
        [1, 2, 3, 4, 5],
    )
    for label, text in [
        (
            "Q1",
            "How do you feel about the temperature right now? (please circle only one)",
        ),
        ("Q2", "How would you like to feel right now? (please circle only one)"),
    ]:
        q(
            k,
            label,
            text,
            "T",
            "ord",
            "Cold|Cool|Slightly cool|Neutral|Slightly warm|Warm|Hot",
            [-3, -2, -1, 0, 1, 2, 3],
        )
    q(
        k,
        "Q3",
        "How do you feel about the humidity now? (Tick only one option)",
        "E",
        "ord",
        "Very dry|Dry|Neutral|Humid|Very humid",
        [-2, -1, 0, 1, 2],
    )
    q(
        k,
        "Q4",
        "How do you feel about the wind now? (Tick only one option)",
        "E",
        "ord",
        "No wind|Little wind|Neutral|Windy|Too much wind",
        [-2, -1, 0, 1, 2],
    )
    q(
        k,
        "Q5",
        "For the current spot you are at now, would you like it to be...?",
        "E",
        "ord",
        "More humid|No change|Less humid",
        [1, 0, -1],
        sub="humidity",
    )
    q(
        k,
        "Q6",
        "For the current spot you are at now, would you like it to be...?",
        "E",
        "ord",
        "More windy|No change|Less windy",
        [1, 0, -1],
        sub="wind",
    )
    q(
        k,
        "Q7",
        "Right now, how do you feel overall?",
        "T",
        "ord",
        "Very comfortable|Comfortable|Uncomfortable|Very comfortable",
        [1, 2, 3, 4],
        notes="Source repeats Very comfortable at opposite endpoint; retained and flagged.",
    )
    q(
        k,
        "Q8",
        "In the past 15 min, have you been mainly...? (Tick only one option)",
        "B",
        "single",
        "Lying down|Sitting|Standing|Walking|Running|Other (specify)",
        [1, 2, 3, 4, 5, 6],
    )
    q(k, "Q8.other", "Other (specify)", "B", "text")
    q(
        k,
        "Q9",
        "In the past 15 min, have you been mainly...? (Tick only one option)",
        "B",
        "single",
        "Outdoor, exposed|Outdoor, shaded|Indoor (no air con)|Indoor (air-con)",
        [1, 2, 3, 4],
    )
    study(
        k,
        "Guangzhou; Zhuhai",
        "China",
        [
            "Sun Yat-sen University Guangzhou campus (two sites)",
            "Panyu campus (two sites)",
            "Zhuhai campus (two sites)",
        ],
        6,
        "3–16 September 2018",
        None,
        [4, 5],
        season="hot-humid September",
    )
    k = p(
        "7L43E6XI",
        "Two questionnaire versions are preserved under Melbourne and Guangzhou/Zhuhai prefixes; one root paper entry.",
    )
    for prefix in ["Melbourne", "Guangzhou_Zhuhai"]:
        for field in ["date", "time", "location"]:
            q(
                k,
                prefix + "." + field,
                field.capitalize(),
                "A",
                field if field != "location" else "text",
                group=prefix,
            )
        q(
            k,
            prefix + ".gender",
            "Gender",
            "P",
            "bin",
            "Male|Female",
            [1, 0],
            group=prefix,
        )
        q(
            k,
            prefix + ".age",
            "Age",
            "P",
            "ord",
            (
                "18–24|25–44|45–64|65+"
                if prefix == "Melbourne"
                else "17–24|25–44|45–64|65+"
            ),
            [1, 2, 3, 4],
            group=prefix,
        )
        q(
            k,
            prefix + ".origin",
            (
                "Country /Postcode"
                if prefix == "Melbourne"
                else "Origin (Province and city)"
            ),
            "P",
            "text",
            group=prefix,
        )
    q(
        k,
        "Melbourne.Q1",
        "Please circle how you feel now",
        "T",
        "ord",
        "Cold|Cool|Slightly cool|Neutral|Slightly warm|Warm|Hot",
        [-3, -2, -1, 0, 1, 2, 3],
    )
    q(
        k,
        "Melbourne.Q1b",
        "Would you like to be",
        "T",
        "ord",
        "Warmer|No change|Cooler",
        [1, 0, -1],
    )
    q(
        k,
        "Melbourne.Q2",
        "For today, would you like to be",
        "E",
        "ord",
        "More in the shade|No change|Less in the shade",
        [1, 0, -1],
    )
    q(
        k,
        "Melbourne.Q2b",
        "Which garden location would you like more shade?",
        "E",
        "text",
    )
    q(
        k,
        "Melbourne.Q3",
        "Please tick ALL clothing of the person",
        "B",
        "multi",
        "Hat|Vest|Singlet top|Jumper|Jacket|Long sleeved shirt|Short sleeved shirt / T-shirt|Shorts|Short skirt|Jeans|Other long pants|Long skirt|Shoes|Socks|Sandals|Thongs",
    )
    q(
        k,
        "Melbourne.Q4",
        "For the last 5–10 minutes have you been mainly",
        "B",
        "single",
        "Lying down|Sitting|Standing|Walking|Running|Other (please specify)",
        [1, 2, 3, 4, 5, 6],
    )
    q(k, "Melbourne.Q4.other", "Other (please specify)", "B", "text")
    q(
        k,
        "Melbourne.Q5",
        "For the last 5–10 minutes were you mainly in",
        "B",
        "single",
        "Outdoor, exposed (in the sun)|Outdoor, shaded (including tree shade)|Indoor (no air conditioning)|Air-conditioned",
        [1, 2, 3, 4],
    )
    q(
        k,
        "Melbourne.Q6",
        "What is your main reason of visiting the garden? (Choose one option)",
        "B",
        "single",
        "relaxation|garden’s scenery|time with family/friends|enjoy outdoors|exercise|view plant species|Other reasons (please specify)",
        [1, 2, 3, 4, 5, 6, 7],
    )
    q(k, "Melbourne.Q6.other", "Other reasons (please specify)", "B", "text")
    q(
        k,
        "Guangzhou_Zhuhai.weather",
        "Weather condition",
        "E",
        "single",
        "sunny|partly cloudy|cloudy",
        [1, 2, 3],
    )
    q(
        k,
        "Guangzhou_Zhuhai.residence",
        "How long have you been to Guangzhou/Zhuhai?",
        "P",
        "ord",
        "<3 months|3–12 months|1–3 yrs|3–10 yrs|>10 yrs",
        [1, 2, 3, 4, 5],
    )
    for label, text in [
        ("Q1", "How do you feel about the temperature right now?"),
        ("Q2", "How would you like to feel right now?"),
    ]:
        q(
            k,
            "Guangzhou_Zhuhai." + label,
            text,
            "T",
            "ord",
            "Cold|Cool|Slightly cool|Neutral|Slightly warm|Warm|Hot",
            [-3, -2, -1, 0, 1, 2, 3],
        )
    for label, text, opts in [
        (
            "Q3",
            "How do you feel about the humidity now?",
            "Very dry|Dry|Neutral|Humid|Very humid",
        ),
        (
            "Q4",
            "How do you feel about the wind now?",
            "No wind|Little wind|Neutral|Windy|Too much wind",
        ),
    ]:
        q(k, "Guangzhou_Zhuhai." + label, text, "E", "ord", opts, [1, 2, 3, 4, 5])
    q(
        k,
        "Guangzhou_Zhuhai.Q5",
        "Are you under shade now?",
        "E",
        "bin",
        "Yes|No",
        [1, 2],
    )
    q(
        k,
        "Guangzhou_Zhuhai.Q6",
        "How are you feeling now about the sunlight?",
        "E",
        "ord",
        "Too dark|dark|Slightly dark|Neutral|Slightly bright|Bright|Too bright",
        [-3, -2, -1, 0, 1, 2, 3],
    )
    for label, sub, opts in [
        ("Q7", "brightness", "Brighter|No change|Darker"),
        ("Q8", "shade", "More in the shade|No change|Less in the shade"),
        ("Q9", "humidity", "More humid|No change|Less humid"),
        ("Q10", "wind", "More windy|No change|Less windy"),
    ]:
        q(
            k,
            "Guangzhou_Zhuhai." + label,
            "For the current spot you are at now, would you like it to be…?",
            "E",
            "ord",
            opts,
            [1, 2, 3],
            sub=sub,
        )
    q(
        k,
        "Guangzhou_Zhuhai.Q11",
        "Right now, how do you feel overall?",
        "T",
        "ord",
        "Very comfortable|Comfortable|Uncomfortable|Very comfortable",
        [0, 1, 2, 3],
        notes="Duplicate printed endpoint retained.",
    )
    q(
        k,
        "Guangzhou_Zhuhai.Q12",
        "In the past 15 minutes, have you been mainly…?",
        "B",
        "single",
        "Lying down|Sitting|Standing|Walking|Running|Other (please specify)",
        [1, 2, 3, 4, 5, 6],
    )
    q(k, "Guangzhou_Zhuhai.Q12.other", "Other (please specify)", "B", "text")
    q(
        k,
        "Guangzhou_Zhuhai.Q13",
        "In the past 15 minutes, were you mainly…?",
        "B",
        "single",
        "Outdoor, exposed (in the sun)|Outdoor, shaded (including tree shade)|Indoor (no air con)|Air-con",
        [1, 2, 3, 4],
    )
    q(
        k,
        "Guangzhou_Zhuhai.attire",
        "Tick all appropriate boxes to indicate respondent’s current attire",
        "B",
        "multi",
        "Singlet top|Short sleeved shirt|Long sleeved shirt|Topless|Hat|Headscarf|Jacket|Sunglasses|Shorts|Yoga pants/tights|Jeans|Other long pants|Short skirt|Long skirt|Shoes|Socks|Sandals|Slippers",
    )
    study(
        k,
        "Guangzhou; Zhuhai; Melbourne",
        "China; Australia",
        [
            "Six university-campus sites in Guangzhou/Panyu/Zhuhai",
            "Four Royal Botanic Garden Melbourne sites",
        ],
        10,
        "Guangzhou/Zhuhai September 2018; Melbourne January–February 2014",
        None,
        [2, 3, 4, 8],
        season="local summer",
        notes="Cross-study reused field datasets; site count combines six campus sites and four garden sites.",
    )
    k = p("GV8ZSGQL")
    header(k, "date|time|location|gender")
    q(k, "age", "Age", "P", "ord", "18–24|25–44|45–64|65+", [1, 2, 3, 4])
    q(k, "origin", "Country / Postcode", "P", "text")
    q(
        k,
        "1",
        "Please circle how you feel now",
        "T",
        "ord",
        "Cold|Cool|Slightly cool|Neutral|Slightly warm|Warm|Hot",
        [-3, -2, -1, 0, 1, 2, 3],
    )
    q(
        k,
        "1b",
        "Would you like to be",
        "T",
        "ord",
        "Warmer|No change|Cooler",
        [1, 0, -1],
    )
    q(
        k,
        "2",
        "For today, would you like to be",
        "E",
        "ord",
        "More in the shade|No change|Less in the shade",
        [1, 0, -1],
    )
    q(k, "2b", "Which garden location would you like more shade?", "E", "text")
    q(
        k,
        "3",
        "Please tick ALL clothing of the person",
        "B",
        "multi",
        "Hat|Vest|Singlet top|Jumper|Jacket|Long sleeved shirt|Short sleeved shirt / T-shirt|Shorts|Short skirt|Jeans|Other long pants|Long skirt|Shoes|Socks|Sandals|Thongs",
    )
    q(
        k,
        "4",
        "For the last 5–10 minutes have you been mainly",
        "B",
        "single",
        "Lying down|Sitting|Standing|Walking|Running|Other (please specify)",
        [1, 2, 3, 4, 5, 6],
    )
    q(k, "4.other", "Other (please specify)", "B", "text")
    q(
        k,
        "5",
        "For the last 5–10 minutes were you mainly in",
        "B",
        "single",
        "Outdoor, exposed (in the sun)|Outdoor, shaded (including tree shade)|Indoor (no air conditioning)|Air-conditioned",
        [1, 2, 3, 4],
    )
    q(
        k,
        "6",
        "What is your main reason of visiting the garden? (Choose one option)",
        "B",
        "single",
        "relaxation|garden’s scenery|time with family/friends|enjoy outdoors|exercise|view plant species|Other reasons (please specify)",
        [1, 2, 3, 4, 5, 6, 7],
    )
    q(k, "6.other", "Other reasons (please specify)", "B", "text")
    study(
        k,
        "Melbourne",
        "Australia",
        ["Royal Botanic Garden Melbourne: four survey locations including Fern Gully"],
        4,
        "5–16 February 2014, Wednesdays/Fridays/weekends; 7–9 February ended early",
        "10:00–15:00; 7–9 February stopped at 12:00 due to heat-health concerns",
        [1, 3],
        season="summer",
    )
    k = p("UCA28PGZ")
    header(k, "date|time|location|hometown|gender|age|height|weight")
    q(
        k,
        "1",
        "Please tick the clothing combination you are wearing at this moment",
        "B",
        "multi",
        "Hat|Scarf|Sleeveless Vest|Short-sleeve T-shirt|Long-sleeve T-shirt|Long underwear top|Sweater|Dress|Jack/Coat|Long underwear bottoms|Shorts|Straight trousers (thin)|Straight trousers (thick)|Short skirts|Long skirts|Short sleeve dress|Long sleeve dress|Socks|Shoes|Boots",
    )
    q(k, "1.other", "If this subject wear other clothes please specify", "B", "text")
    q(
        k,
        "2",
        "What have you been doing for the past 20 minutes?",
        "B",
        "single",
        "Intense activity|Moderate intensity activity|Low intensity activity",
    )
    q(
        k,
        "3",
        "What is your current thermal sensation?",
        "T",
        "ord",
        "Cold|Cool|Slightly cool|Neutral|Slightly warm|Warm|Hot",
        [-3, -2, -1, 0, 1, 2, 3],
    )
    q(
        k,
        "4",
        "What is your current thermal comfort?",
        "T",
        "ord",
        "Very comfortable|Uncomfortable|Slightly uncomfortable|Neutral|Slightly comfortable|Comfortable|Very Comfortable",
        [-3, -2, -1, 0, 1, 2, 3],
        notes="First endpoint printed Very comfortable at -3, likely typo. Preserved.",
    )
    q(
        k,
        "5",
        "What is your acceptable level for the current thermal environment?",
        "T",
        "bin",
        "Unacceptable|Acceptable",
        [-1, 1],
    )
    for sub, opts in [
        ("Air temperature", "Warmer|No change|Cooler"),
        ("Relative humidity", "Wetter|No change|Drier"),
        ("Wind speed", "Higher|No change|Lower"),
        ("Solar radiation", "Stronger|No change|Weaker"),
    ]:
        q(
            k,
            "6." + sub,
            "What is your preference for current meteorological parameters?",
            "T" if sub == "Air temperature" else "E",
            "ord",
            opts,
            [1, 0, -1],
            sub=sub,
            group="6",
        )
    q(
        k,
        "7",
        "How long have you lived in the local area?",
        "P",
        "ord",
        "0–5 years|6–10 years|11–20 years|21–30 years|More than 30 years",
    )
    q(
        k,
        "8",
        "Are you coming alone or with a companion?",
        "S",
        "bin",
        "Single|Multiplayer",
    )
    q(
        k,
        "9",
        "What is your purpose here?",
        "B",
        "choice",
        "Socializing|Exercise|Passing by/Short stay|Sunbathing etc.",
    )
    q(
        k,
        "10",
        "How satisfied are you with the current space?",
        "E",
        "ord",
        "Dissatisfied|Moderate|Satisfied",
        [-1, 0, 1],
    )
    q(
        k,
        "11",
        "What is your household income?",
        "P",
        "ord",
        "Below 30,000 yuan|30,000–50,000 yuan|50,000–100,000 yuan|100,000–200,000 yuan|200,000–300,000 yuan|300,000–400,000 yuan|400,000–5000,000 yuan|5,000,000 yuan or more",
        notes="Income interval inconsistencies retained.",
    )
    q(
        k,
        "12",
        "Do you suffering from one or more of the following diseases:",
        "H",
        "multi",
        "Hypertension|Coronary heart disease|High cholesterol|Heart disease|Rhinitis|Cough|Pneumonia|Asthma|Bronchitis|Diabetes|Osteoporosis|Obesity|Gout|Thyroid disease|Health",
    )
    for sub, opts in [
        (
            "Cold",
            "Moving to sunshine|Adding clothes|Taking exercise|Drinking hot water",
        ),
        (
            "Hot",
            "Moving to the shade|Removing clothing|Using umbrella|Putting hat on|Drinking water",
        ),
    ]:
        q(
            k,
            "13." + sub,
            "In the current season, when you feel cold/hot outside, without returning indoors, you will:",
            "B",
            "multi",
            opts,
            sub=sub,
            group="13",
        )
    study(
        k,
        "Zhangjiakou",
        "China",
        ["Age-friendly community outdoor spaces including pavilion corridor space"],
        None,
        "16, 19–23, 27–28 December 2023; 21, 22, 25, 26, 29 March and 8, 13 April 2024; 9, 10, 17, 18, 28 June and 10 July 2024",
        None,
        [2, 3],
        season="winter, spring and summer",
    )
    k = p(
        "ARWBQYRG",
        "Appendix 3 thermal instrument extracted; adjacent presence/PANAS/PRS instruments are distinct additional instruments and identified for follow-up expansion.",
    )
    header(k, "gender|age|height|weight")
    q(
        k,
        "1",
        "How would you describe your current thermal sensation?",
        "T",
        "ord",
        "Very Cold|Cold|Cool|Neutral|Warm|Hot|Very Hot",
        [-3, -2, -1, 0, 1, 2, 3],
    )
    q(
        k,
        "2",
        "How would you rate your current thermal comfort?",
        "T",
        "ord",
        "Very Uncomfortable|Uncomfortable|Slightly Uncomfortable|Neutral|Slightly Comfortable|Comfortable|Very Comfortable",
        [-3, -2, -1, 0, 1, 2, 3],
    )
    for sub in ["Air Temperature", "Wind velocity", "Humidity", "Solar radiation"]:
        q(
            k,
            "3." + sub,
            "How pleasurable do you find the current thermal environment?",
            "T" if sub == "Air Temperature" else "E",
            "ord",
            "Very Unpleasurable|Unpleasurable|Slightly Unpleasurable|Neutral|Slightly Pleasurable|Pleasurable|Very Pleasurable",
            [-3, -2, -1, 0, 1, 2, 3],
            sub=sub,
            group="3",
        )
    q(
        k,
        "4",
        "How would you prefer the thermal environment to change at this moment?",
        "T",
        "ord",
        "Much Cooler|Cooler|Slightly Cooler|No Change|Slightly Warmer|Warmer|Much Warmer",
        [-3, -2, -1, 0, 1, 2, 3],
    )
    q(
        k,
        "5",
        "How satisfied are you with the current overall thermal environment?",
        "T",
        "ord",
        "Dissatisfied|Neutral|Satisfied",
        [-1, 0, 1],
    )
    study(
        k,
        None,
        "China",
        ["Climate-chamber VR exposure to ten waterfront landscape scenes"],
        1,
        "Calendar dates of participant experiment not established from reviewed methods",
        "Three-minute scene exposure; background meteorological screening July 10:00–12:00/14:00–17:00 and January 14:00–16:00",
        [3, 5, 6, 7, 8],
        design="climate-chamber virtual-reality experiment",
        count_unit="laboratory; ten virtual scenes",
        notes="Background site monitoring and actual participant experiment have different times. Do not equate them.",
    )
