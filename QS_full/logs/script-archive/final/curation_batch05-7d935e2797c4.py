"""2026-12-30. Source transcription for the fifth group of questionnaires."""


def run(api):
    p, q, study, issue, header = api
    k = p(
        "ZHC3RAQL",
        "Tables 2 and 5 show questionnaire parts 1 and 2. Clothing A/B/C refers to illustrated ensembles; detailed images need separate indexing.",
    )
    header(k, "age")
    q(k, "1", "Sex", "P", "bin", "F|M")
    q(k, "2", "Exposure", "E", "bin", "Sun|Shade")
    q(k, "3", "Company", "S", "bin", "Alone|Not alone")
    q(
        k,
        "4",
        "Activity",
        "B",
        "single",
        "Rest|Read/Write|Talk|Walk slowly|Walk fast|Other",
    )
    q(k, "4.other", "Other activity", "B", "text")
    q(
        k,
        "5",
        "Clothing",
        "B",
        "single",
        "A|B|C",
        notes="A/B/C ensemble definitions refer to Figure 4; code labels retained, descriptions unconfirmed here.",
    )
    q(
        k,
        "5.extra",
        "Extra-elements",
        "B",
        "multi",
        "Long coat|Thick coat|Thick sweater|Boots|Sleeveless coat|Scarf|Hat|Gloves|Skirt|Short sleeves|Shorts|Other",
    )
    q(k, "5.other", "Other clothing", "B", "text")
    q(k, "6.position", "Position", "B", "single", "Standing|Sitting|Lying down")
    for sub in ["Sitting", "Lying down"]:
        q(
            k,
            "6.surface." + sub,
            "Position surface",
            "B",
            "single",
            "Bench|Grass|Floor|Other",
            sub=sub,
            group="6.surface",
        )
    q(k, "7", "Other characteristics", "P", "multi", "Pale skin|Dark skin|Fat|Thin")
    for label, text in [
        ("9", "Place of birth"),
        ("10", "Residency"),
        ("11", "For how long"),
        ("12", "Professional activity"),
    ]:
        q(k, label, text, "P", "text")
    q(k, "13", "Do you smoke?", "P", "bin", "Yes|No")
    q(
        k,
        "14",
        "For how long have you been in this place",
        "B",
        "ord",
        "<5 min|5 to 15 min|15 to 30 min|30 min to 1 hour|>1 hour",
    )
    q(
        k,
        "15",
        "Where were you before coming here (last hour)",
        "B",
        "single",
        "Own car|Public transport|Inside a building|At home|On the street/outside|Others",
    )
    q(
        k,
        "16",
        "Reasons to be in this place",
        "B",
        "multi",
        "Rest|Walking by|Recreational activity|Meeting friends|Work (break time)|Passage to another place|Taking care of children|Shopping|Other",
    )
    q(
        k,
        "17",
        "How often do you come here?",
        "B",
        "single",
        "First time|1 or 2 times per year/occasionally|1 or 2 times per year|1 or 2 times per week|More than 2 times per week",
        notes="Two annual-frequency labels appear similar in print; preserve source.",
    )
    q(
        k,
        "18.1",
        "Do you have any of these diseases?",
        "H",
        "multi",
        "Asthma|Bronchitis|Rhinitis|Pulmonary obstructive disease|Another respiratory disease|Other Allergy|Diabetics|Rheumatism|Arthritis|Another bone-related disease|Eczema|Another skin problem|Cardiac/cardiovascular disease|Other",
    )
    q(
        k,
        "18.2",
        "How do you feel now in relation to your health conditions?",
        "H",
        "ord",
        "Very uncomfortable, symptoms aggravated|Uncomfortable, disease manifestation|Well, comfortable|Very well, no symptoms",
    )
    weather = [
        ("Temperature", "Cold/cool|Warm/pleasant|Hot|Very hot"),
        ("Humidity", "Dry|Neutral|Humid|Very humid"),
        ("Solar radiation", "Gloomy|Pleasant|Sun is a little strong|Sun is too strong"),
        ("Wind", "No wind|Pleasant|Windy|Very windy"),
        ("Precipitation", "No rain|Raining|Heavy rain|Thunderstorm"),
    ]
    for sub, opts in weather:
        q(
            k,
            "18.3." + sub,
            "What type of weather aggravates your health conditions?",
            "H",
            "choice",
            opts,
            sub=sub,
            group="18.3",
        )
    for sub, opts in weather[:4]:
        q(
            k,
            "19." + sub,
            "At this moment, how do you feel the weather parameters in this area?",
            "T" if sub == "Temperature" else "E",
            "ord",
            opts,
            sub=sub,
            group="19",
            page=8,
        )
    q(
        k,
        "20",
        "What is the most unpleasant weather parameter at this moment?",
        "E",
        "single",
        "Temperature|Humidity|Solar radiation|Wind|None",
        list("abcde"),
        page=8,
    )
    q(
        k,
        "21",
        "How do you feel overall?",
        "T",
        "ord",
        "Very uncomfortable|Uncomfortable|Comfortable|Very Comfortable",
        page=8,
    )
    for sub in ["Temperature", "Humidity", "Solar radiation", "Wind"]:
        q(
            k,
            "22." + sub,
            "Do you think the climatic conditions would improve if:",
            "T" if sub == "Temperature" else "E",
            "ord",
            "Much lower|Lower|The same|Higher|Much higher",
            sub=sub,
            group="22",
            page=8,
        )
    study(
        k,
        "Lisbon",
        "Portugal",
        ["Open public leisure area in Belém by the Tagus River"],
        1,
        "12 March and 23 April; year not explicit in reviewed date statements",
        "Approximately noon–17:00; Table 1 gives 12 March 12:30–16:50",
        [2, 3, 4],
        season="late winter and spring",
        notes="Calendar year should be confirmed from original fieldwork description before assigning.",
    )
    k = p("Q8KKBM33")
    q(
        k,
        "I.1",
        "The questionnaire is accomplished:",
        "E",
        "single",
        "Under the shade|Exposed to sun|Cloudy weather",
    )
    q(k, "I.2", "Place of residence", "P", "single", "Local|Not local|Abroad")
    q(k, "I.3", "Gender", "P", "bin", "Male|Female")
    q(k, "I.4", "Age", "P", "ord", "<20|21–35|36–45|46–55|56–65|>65")
    q(k, "I.5", "Height", "P", "ord", "<1.60|1.61–1.70|1.71–1.80|1.81–1.90|>1.90")
    q(k, "I.6", "Weight", "P", "ord", "<50|51–60|61–70|71–80|>80")
    for sub, opts in [
        ("Shirts/Tshirts", "Short sleeves|Long sleeves|Sleeveless"),
        ("Trousers", "Shorts|Pants|Dress"),
        ("Shoes", "Sandals|Shoes|Boots"),
        ("Jacket", "Sweater|Jacket|Coat"),
        ("Head", "Hat|Scarf|Parasol"),
    ]:
        q(k, "I.7." + sub, "Type of Clothing", "B", "multi", opts, sub=sub, group="I.7")
    q(k, "I.7.other", "Other clothing", "B", "text")
    q(
        k,
        "I.8",
        "Why you are here (Reason to be in this place)?",
        "B",
        "choice",
        "Working|Resting/Meeting people|Passing by|Shopping",
    )
    q(
        k,
        "I.9",
        "How long have you been in this place?",
        "B",
        "ord",
        "<5 min|5–15 min|15–30 min|30 min–1 h|>1 h",
    )
    q(
        k,
        "I.10",
        "Where have you been in the last (15 min–30 min) before visiting this place?",
        "B",
        "single",
        "Outdoor in the sun|Outdoor in the shade|Indoor with AC|Indoor without AC",
    )
    q(
        k,
        "I.11",
        "What activity have you done in the last (15 min–30 min)?",
        "B",
        "single",
        "Seating|Standing relaxed|Walking|Other",
    )
    q(k, "I.11.other", "Other activity", "B", "text")
    q(
        k,
        "I.12",
        "What measure would you take if you feel too hot in this place?",
        "B",
        "choice",
        "Move to shade|Drink beverages|Reduce clothing|Nothing/leave the place",
    )
    q(
        k,
        "II.1",
        "How do you feel in this place (currently)?",
        "T",
        "ord",
        "cold|cool|Slightly cool|Neutral|slightly warm|warm|hot",
    )
    q(
        k,
        "II.2",
        "Would you rate your thermal satisfaction please?",
        "T",
        "ord",
        "Very satisfied|Satisfied|Slightly satisfied|Neutral|Slightly dissatisfied|Dissatisfied|Very Dissatisfied",
    )
    for label, text, realm in [
        ("III.1", "Do you have any health problems or chronicle diseases?", "H"),
        ("III.2", "Were you infected by the COVID-19?", "H"),
        (
            "III.3",
            "Did curfew time affected your usage and attendance in this place?",
            "B",
        ),
        (
            "III.4",
            "Did social distancing influence your planned activities in this place?",
            "B",
        ),
        (
            "III.5",
            "Do you feel thermally comfortable wearing face mask in this place?",
            "T",
        ),
    ]:
        q(k, label, text, realm, "bin", "Yes|No")
    study(
        k,
        "Constantine",
        "Algeria",
        [
            "Si El Haoues place (C1)",
            "La Brèche Esplanade (C2)",
            "Hadj Ahmed Bey place (C3)",
        ],
        3,
        "Summer 2021; exact individual field dates require Table 2 confirmation",
        "07:00–19:00",
        [1, 2, 3, 4],
        season="summer",
    )
    k = p(
        "N6KIE29K",
        "Caregiver and child assessments retain parallel versions, plus physical-sign observations.",
    )
    header(k, "location|time|date|gender|age|height|weight|residence")
    q(
        k,
        "I.1",
        "What is your child wearing at this moment",
        "B",
        "text",
        notes="Open clothing field in displayed form.",
    )
    q(
        k,
        "I.2",
        "What are your child’s main activities in the past 20 mins",
        "B",
        "choice",
        "Resting, sitting at ease|Playing with sands, walking|High-speed running, riding and skate-boarding|Swing, rocking on a chair|Climbing, sliding",
    )
    for prefix in ["II.caregiver", "III.child"]:
        q(
            k,
            prefix + ".1",
            (
                "What’s your child’s current thermal sensation:"
                if prefix.startswith("II.")
                else "How do you feel now?"
            ),
            "T",
            "ord",
            "Very cold|Cold|Cool|Neutral|Warm|Hot|Very hot",
            group=prefix,
        )
        q(
            k,
            prefix + ".2",
            (
                "What’s your child’s thermal comfort level:"
                if prefix.startswith("II.")
                else "Do you feel comfortable?"
            ),
            "T",
            "ord",
            "Uncomfortable|Neutral|Comfortable",
            group=prefix,
        )
        q(
            k,
            prefix + ".3",
            (
                "Can your child accept current thermal environment?"
                if prefix.startswith("II.")
                else "Can you accept the current thermal environment?"
            ),
            "T",
            "bin",
            "Unacceptable|Acceptable",
            group=prefix,
        )
        for sub, opts in [
            ("Temperature", "Cooler|No change|Warmer"),
            ("Wind speed", "Lower|No change|Higher"),
            ("Solar radiation", "Stronger|No change|Weaker"),
        ]:
            q(
                k,
                prefix + ".4." + sub,
                (
                    "How do the weather factors change will make your child feel better?"
                    if prefix.startswith("II.")
                    else "Which change will make you feel better?"
                ),
                "T" if sub == "Temperature" else "E",
                "ord",
                opts,
                sub=sub,
                group=prefix + ".4",
            )
        q(
            k,
            prefix + ".5.hot",
            (
                "What would you recommend your child to do when they feel hot outdoors in summer?"
                if prefix.startswith("II.")
                else "What do you want to do when you feel hot outdoors in summer?"
            ),
            "B",
            "multi",
            "Playing under tree shade|Playing with water|Drinking cold drinks|Using umbrella|Wearing a sun hat|Wearing fewer clothes|Using a fan",
            group=prefix,
        )
        q(
            k,
            prefix + ".5.cold",
            "What would you recommend your child to do when they feel cold outdoors in winter?",
            "B",
            "multi",
            "Playing under sunshine|Increasing activity intensity|Drinking hot water|Wearing gloves|wearing more clothes",
            group=prefix,
            notes="Child version repeats caregiver-addressed source wording.",
        )
    q(
        k,
        "IV.hot",
        "Physical signs: Hot",
        "H",
        "multi",
        "Blushing|Sweating|Screaming|Irritability|Temper tantrums|Moist hands and feet",
    )
    q(
        k,
        "IV.cold",
        "Physical signs: Cold",
        "H",
        "multi",
        "Runny nose|Sneezing|Cold shivers|Cold skin|Unresponsiveness",
    )
    study(
        k,
        "Wuhan",
        "China",
        [
            "Shahu Park playgrounds A1–A4",
            "Wangjiadun Park playground B",
            "Zhangzhidong Sports Park playgrounds",
        ],
        7,
        "20 September 2021; 2 and 15 January 2022 are printed for Shahu Park; full site/date table retained",
        None,
        [2, 3, 4],
        season="summer and winter",
        count_unit="playgrounds across three parks",
    )
    k = p(
        "FLT3RHNW",
        "Summer questionnaire sample; publication analyses encompass four seasons.",
    )
    header(k, "date|time|location|gender|age|height|weight")
    q(
        k,
        "5",
        "Do you have any health issues? Are you pregnant?",
        "H",
        "bin",
        "Yes|No",
        notes="Compound source prompt combines health and pregnancy in one yes/no field.",
    )
    q(k, "6", "Time of residence", "P", "bin", "less than 6 months|more than 6 months")
    q(k, "7", "Time spent outdoors", "B", "num", unit="minutes")
    q(
        k,
        "8",
        "For the last half hour have you been mainly:",
        "B",
        "single",
        "sleeping|sitting|standing|walking|doing sports|other (please specify)",
    )
    q(k, "8.other", "Other (please specify)", "B", "text")
    q(
        k,
        "9",
        "Your current activity",
        "B",
        "single",
        "sitting|standing|walking|doing sports|other (please specify)",
    )
    q(k, "9.other", "Other (please specify)", "B", "text")
    q(
        k,
        "10",
        "What are you wearing right now?",
        "B",
        "single",
        "trousers, short-sleeve shirt|trousers, long-sleeve shirt|trousers, long-sleeve shirt, suit jacket|trousers, long-sleeve shirt, suit jacket, vest, T-shirt|trousers, long-sleeve shirt, long-sleeve sweater, T-shirt|knee-length skirt, short-sleeve shirt (sandals)|knee-length skirt, long-sleeve shirt, full slip|knee-length skirt, long-sleeve shirt, half slip, long-sleeve sweater|knee-length skirt, long-sleeve shirt, half slip, suit jacket|ankle-length skirt, long-sleeve shirt, suit jacket|walking shorts, short-sleeve shirt|sweat pants, long-sleeve sweatshirt",
    )
    q(
        k,
        "11",
        "How do you feel at this precise moment?",
        "T",
        "ord",
        "cold|cool|slightly cool|neutral|slightly warm|warm|hot",
    )
    study(
        k,
        "Rome",
        "Italy",
        ["Sapienza University main campus and Engineering campus cloister"],
        2,
        "Surveys throughout one year; explicit calendar-year endpoints not established in reviewed methods",
        "08:00–11:59; 12:00–14:59; 15:00–17:59; 18:00–20:59",
        [4, 5],
        season="spring, summer, autumn, winter",
        count_unit="campus contexts",
    )
    for key, display in [("UIWKUGWW", "Table 2"), ("FWIPXB9T", "Figure 4")]:
        k = p(key, display + " reproduces thermal and nonthermal survey questions.")
        header(k, "date|time")
        q(k, "code", "Code", "A", "text")
        q(
            k,
            "age",
            "Age",
            "P",
            "ord",
            (
                "Under 18|18–30|31–45|46–60|>61"
                if key == "UIWKUGWW"
                else "Under 18|18–30|31–45|46–60|Above 60"
            ),
        )
        q(
            k,
            "residence.birth",
            "How long have you lived in Melbourne? Since birth?",
            "P",
            "bin",
            "Yes|No",
        )
        q(
            k,
            "residence.duration",
            "If not since birth, years and months",
            "P",
            "text",
            condition="Not resident since birth",
        )
        q(k, "origin", "Where is the place of birth/last residency?", "P", "text")
        q(
            k,
            "purpose",
            "What brings you here (in this particular outdoor place)?",
            "B",
            "multi",
            "Having a break/resting|Getting fresh air|Playing|Passage to another place|Change of environment|Having lunch/snack|Read/write|Meeting/waiting for someone|Others (please specify)",
        )
        q(k, "purpose.other", "Others (please specify)", "B", "text")
        q(
            k,
            "frequency",
            "How often do you come to/pass this place?",
            "B",
            "single",
            "Daily|Several times/week|A few times/week|A few times/month|Rarely|First time",
        )
        q(
            k,
            "activity",
            "How have you spent your last 30–60 minutes prior to this survey?",
            "B",
            "single",
            "Walking|Standing|Sitting|Sleeping|Playing/riding|Others (please specify)",
        )
        q(k, "activity.other", "Others (please specify)", "B", "text")
        q(
            k,
            "previous",
            "Where were you 15 minutes prior to this survey?",
            "B",
            "single",
            "Indoor non-ventilated space|Indoor-conditioned space|Outdoor-under shade|Outdoor-exposed to sunlight",
        )
        q(
            k,
            "duration",
            "If you were outdoors, how long have you spent in this particular outdoor place?",
            "B",
            "ord",
            "Less than 5 minutes|5–10 minutes|10–30 minutes|More than 30 minutes",
        )
        q(
            k,
            "sensation",
            "How do you perceive the temperature at the moment?",
            "T",
            "ord",
            "cold|cool|slightly cool|neutral|slightly warm|warm|hot",
            [-3, -2, -1, 0, 1, 2, 3],
        )
        q(
            k,
            "comfort",
            "I find this environment:",
            "T",
            "ord",
            "Very uncomfortable|Moderately uncomfortable|Slightly uncomfortable|Just right|Slightly comfortable|Moderately comfortable|Very comfortable",
        )
        for sub in ["Air temperature", "Sunlight", "Wind speed", "Humidity"]:
            q(
                k,
                "accept." + sub,
                "I find the:",
                "T" if sub == "Air temperature" else "E",
                "bin",
                "Unacceptable|Acceptable",
                sub=sub,
                group="accept",
                notes=(
                    "Table extract prints Unacceptable alone; complete pair is visible in related reproduced Figure 4."
                    if key == "UIWKUGWW"
                    else None
                ),
            )
        for sub, opts in [
            ("temperature", "Cooler|No change|Warmer"),
            ("wind speed", "Lower|No change|Higher"),
            ("solar radiation", "Weaker|No change|Stronger"),
            ("humidity", "Lower|No change|Higher"),
        ]:
            q(
                k,
                "pref." + sub,
                "Please indicate your preference at the moment: I want the "
                + sub
                + " to be",
                "T" if sub == "temperature" else "E",
                "ord",
                opts,
                sub=sub,
                group="preference",
                notes=(
                    "The table extract lists first alternative; full alternatives need source confirmation within this paper."
                    if key == "UIWKUGWW"
                    else None
                ),
            )
        q(
            k,
            "adapt",
            "What measures would you take to feel more comfortable?",
            "B",
            "multi",
            "Use umbrella/hat|Move to shade/sunlight|Reduce/add clothing|No change|Others (please specify)",
        )
        q(k, "adapt.other", "Others (please specify)", "B", "text")
        q(
            k,
            "opinion",
            "Which of the following statements about this particular place is close to your opinion?",
            "E",
            "likert",
            "Agree that more natural green spaces should be established|Have no idea about establishment of natural green spaces|Disagree that more natural green spaces should be established",
        )
        q(
            k,
            "features",
            "Which feature(s) do you find attractive in this place?",
            "E",
            "multi",
            "Plants and exposure to nature|An environment with better ambient conditions|Beauty of the place compared to other environments|Convenient access and closeness to my school/workplace|Others (please specify)",
        )
        q(k, "features.other", "Others (please specify)", "E", "text")
        study(
            k,
            "Melbourne",
            "Australia",
            ["Three university-campus open spaces"],
            3,
            "November 2014, February 2015 and May 2015",
            "10:00–17:00" if key == "UIWKUGWW" else "09:00–17:00",
            [1, 3, 4, 5],
            season="spring, summer and autumn",
            notes="Related publications use the same three-round dataset; retain paper-specific reported start time.",
        )
    k = p("FHQ3AUJ7")
    header(k, "date|time|gender")
    q(
        k,
        "1.sensation",
        "Dressed as you are at the moment, please tick the scale to indicate how YOU currently feel.",
        "T",
        "graphic",
        "Cold|Cool|Slightly Cool|Neutral|Slightly Warm|Warm|Hot",
        [-3, -2, -1, 0, 1, 2, 3],
    )
    q(
        k,
        "1.preference",
        "Would you like to be (circle appropriate answer)?",
        "T",
        "ord",
        "Warmer|No change|Cooler",
    )
    q(
        k,
        "2",
        "Would you like (circle appropriate answer):",
        "E",
        "ord",
        "More air movement|No change|Less air movement",
        sub="WIND",
    )
    q(
        k,
        "3",
        "Would you like (circle appropriate answer):",
        "E",
        "ord",
        "More sun|No change|more shade",
        sub="SUN",
    )
    q(
        k,
        "4",
        "Circle ALL the items closest to what you are wearing at this moment:",
        "B",
        "multi",
        "Shorts OR short skirt|Jeans OR other long pants OR long skirt|Jumper AND/OR Jacket|Vest OR singlet top|Short sleeved shirt|Long sleeved shirt|Shoes AND/OR socks|Sandals OR thongs",
    )
    q(
        k,
        "4.colour",
        "Are your clothes mainly LIGHT or DARK in colour (circle appropriate answer).",
        "B",
        "bin",
        "LIGHT|DARK",
    )
    q(
        k,
        "5",
        "For the last half hour have you been mainly (circle appropriate answer):",
        "B",
        "single",
        "Sleeping|Sitting|Standing|Walking",
    )
    study(
        k,
        "Sydney",
        "Australia",
        [
            "Outdoor and semi-outdoor sites including railway platforms, sports field sidelines and recreational parks"
        ],
        None,
        "Summer and winter campaigns; explicit years require methods confirmation",
        None,
        [6, 7],
        season="summer and winter",
    )
    k = p("MES3FGQF")
    header(k, "location|time|residence|hometown|gender|age|height|weight")
    q(k, "company", "You are here", "S", "bin", "Alone|With others")
    q(
        k,
        "transport",
        "Means of transportation",
        "B",
        "single",
        "Self-driving|Tour bus|Subway|Bus|Walking|Bike",
    )
    q(
        k,
        "education",
        "Education",
        "P",
        "ord",
        "Postgraduate|Undergraduate|Junior college student|Senior high school student / Secondary students|Junior high school students / Below the junior middle school",
    )
    q(
        k,
        "income",
        "Monthly income",
        "P",
        "ord",
        "<3000|3000–5000|5000–8000|8000–10000|≥10000",
        notes="First inequality needs visual confirmation; OCR reads >3000.",
    )
    q(
        k,
        "1",
        "Please tick the clothing combination you are wearing at this moment",
        "B",
        "multi",
        "Sleeveless Vest|Short-sleeve T-shirt|Long-sleeve T-shirt|Jacket/Coat|Shorts|Straight trousers (thin)|Short skirts|Long skirts|Short-sleeve dress|Long-sleeve dress|Socks|Shoes|Boots|Hat",
    )
    q(k, "1.other", "If you wear other clothes, please specify", "B", "text")
    q(
        k,
        "2",
        "Your major activities in the past 20 min",
        "B",
        "single",
        "Jogging, fast running, ball sports, etc.|Square dancing, brisk walking, etc.|Fast walking, singing, etc.|Walking|Standing|Siting",
        [1, 2, 3, 4, 5, 6],
    )
    q(
        k,
        "3",
        "How often do you come to/pass this place?",
        "B",
        "single",
        "Every Day|Every Week|Every Month|Rarely|First time",
    )
    q(
        k,
        "4",
        "If you were outdoors, how long have you spent in this particular outdoor place?",
        "B",
        "ord",
        "<15 min ago|15–30 min|30–60 min|>60 min",
    )
    q(
        k,
        "5",
        "What is your main reason of visiting the scenic?",
        "B",
        "choice",
        "Relaxation|With family/friends|Scenic spot|Cultural attraction|Enjoy outdoors|Exercise|Other reasons",
    )
    q(
        k,
        "6",
        "Did you enjoy your trip in this scenic spot?",
        "E",
        "ord",
        "Dissatisfied|Slightly dissatisfied|Moderate|Slightly satisfied|Satisfied",
    )
    q(
        k,
        "7",
        "Please describe your current thermal sensation",
        "T",
        "graphic",
        "Cold|Cool|Slightly cool|Neutral|Slightly warm|Warm|Hot",
        [-3, -2, -1, 0, 1, 2, 3],
    )
    q(
        k,
        "8",
        "Please describe your thermal comfort level",
        "T",
        "graphic",
        "Discomfort|Slightly discomfort|Neutral|Slightly comfort|Comfort",
        [-2, -1, 0, 1, 2],
    )
    for sub, opts in [
        ("Air Temperature", "Warmer|No change|Cooler"),
        ("Relative Humidity", "Wetter|No change|Drier"),
        ("Wind Speed", "Stronger|No change|Weaker"),
        ("Solar Radiation", "Stronger|No change|Weaker"),
    ]:
        q(
            k,
            "9." + sub,
            "How would you prefer the following meteorological parameters to be?",
            "T" if sub == "Air Temperature" else "E",
            "ord",
            opts,
            sub=sub,
            group="9",
        )
    q(
        k,
        "10",
        "Please describe your acceptable level for current thermal environment",
        "T",
        "bin",
        "Unacceptable|Acceptable",
    )
    for sub, opts in [
        (
            "Cold",
            "Moving into sunlight|Adding clothes|Taking exercises|Drinking hot water",
        ),
        (
            "Hot",
            "Moving to tree shade|Moving to building shade|Removing clothes|Drinking water|Wearing sun hats|Opening an umbrella",
        ),
    ]:
        q(
            k,
            "11." + sub,
            "In the current season, when you feel cold/hot outdoors, without returning indoors, you will:",
            "B",
            "multi",
            opts,
            sub=sub,
            group="11",
        )
    study(
        k,
        "Xi’an",
        "China",
        ["Four open scenic spaces EP, TP, OP and FP"],
        4,
        "1–3 January 2021; 16–18 April 2021; summer dates require completion from methods",
        None,
        [2, 3, 4],
        season="winter, spring and summer",
    )
    k = p("QKMDGZCD", "Dynamic thermal-walk questionnaire extract.")
    for sub, opts in [
        ("Temperature", "Cold|Cool|Neither warm nor cool|Warm|Hot"),
        ("Wind", "No wind|Breeze|OK|Windy|Too windy"),
        ("Sun", "Would like more|OK|too much sun"),
    ]:
        q(
            k,
            "1." + sub,
            "How do you find the thermal environment at this precise moment?",
            "T" if sub == "Temperature" else "E",
            "ord",
            opts,
            list("abcde")[: len(opts.split("|"))],
            sub=sub,
            group="1",
        )
    q(
        k,
        "2",
        "Do you feel a thermal variation in relation to your previous sensation?",
        "T",
        "ord",
        "Colder|Cooler|No variation|Warmer|Hotter",
        list("abcde"),
    )
    q(
        k,
        "3",
        "You find this:",
        "T",
        "ord",
        "Uncomfortably cold|Uncomfortably cool|Comfortable|Uncomfortably warm|Uncomfortably hot",
        list("abcde"),
    )
    study(
        k,
        "London; Rome",
        "United Kingdom; Italy",
        [
            "London route Seven Dials–Covent Garden",
            "Rome route of connected urban squares; six focal points per route",
        ],
        2,
        "Summer 2012 and winter 2013",
        "Walks repeated at 12:00 and 14:00; each 30–40 minutes",
        [2, 3, 4],
        season="summer and winter",
        design="thermal-walk field survey",
        count_unit="city routes; six focal points on each",
    )
    k = p("QTSARLNB")
    q(
        k,
        "TSV",
        "Thermal sensation vote (TSV)",
        "T",
        "ord",
        "Cold|Cool|Slightly cool|Neutral|Slightly warm|Warm|Hot",
        [-3, -2, -1, 0, 1, 2, 3],
    )
    q(
        k,
        "TCV",
        "Thermal comfort vote (TCV)",
        "T",
        "ord",
        "Very uncomfortable|Uncomfortable|Just so so|Comfortable|Very comfortable",
        [1, 2, 3, 4, 5],
    )
    for text, realm, kind in [
        ("Age", "P", "num"),
        ("Gender", "P", "text"),
        ("Height", "P", "num"),
        ("Weight", "P", "num"),
        ("Activity", "B", "text"),
        ("Description of the clothing", "B", "text"),
    ]:
        q(k, "basic." + text, text, realm, kind)
    study(
        k,
        "Hong Kong",
        "China",
        [
            "Lei Hing Estate (LHE)",
            "Jordan Valley Park (JVP); five public outdoor spaces across areas",
        ],
        5,
        "December 2023–April 2024; LHE 10 field days and JVP 8 field days; specific dates in Table 2",
        "09:00–17:30",
        [2, 3, 4],
        season="winter and spring",
        notes="Two study areas and five observed POS are different count units.",
    )
