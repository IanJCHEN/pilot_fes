"""2026-12-30. Remaining six questionnaires and contextual data for pilot papers."""


def run(api):
    p, q, study, issue, header = api
    k = p("KGNEW4RS")
    header(k, "location|time|residence|gender|age|height|weight")
    q(
        k,
        "1",
        "Academic background",
        "P",
        "ord",
        "Junior high school students / Below the junior middle school|Senior high school student / Secondary students|Junior college student|Undergraduate|Postgraduate",
    )
    q(
        k,
        "2",
        "Monthly income",
        "P",
        "ord",
        "≤1000|1000–3000|3000–5000|5000–8000|8000–10000|≥10000",
    )
    q(
        k,
        "3",
        "Please tick the clothing combination you are wearing at this moment",
        "B",
        "multi",
        "Short-sleeve T-shirt|Long-sleeve T-shirt|Sleeveless Vest|Jacket/Coat|Straight trousers (thin)|Short skirts|Long skirts|Short-sleeve dress|Long-sleeve dress|Shorts|Straight trousers (thin)|Socks|Shoes|Boots|Hat",
        notes="Straight trousers (thin) appears twice in the source checklist.",
    )
    q(k, "3.other", "If you wear other clothes, please specify", "B", "text")
    q(
        k,
        "4",
        "Your major activities in the past 20 min",
        "B",
        "single",
        "Sitting|Standing|Walking, tai chi, dancing, fishing, singing, etc.|Square dancing, brisk walking, etc.|Jogging, fast running, ball sports, etc.",
        [1, 2, 3, 4, 5],
    )
    q(
        k,
        "5",
        "Please describe your current thermal sensation",
        "T",
        "graphic",
        "Cold|Cool|Slightly cool|Neutral|Slightly warm|Warm|Hot",
        [-3, -2, -1, 0, 1, 2, 3],
        notes="Labels and numeric anchors require confirmation from small Word-embedded graphic.",
    )
    q(
        k,
        "6",
        "Please describe your thermal comfort level",
        "T",
        "graphic",
        None,
        notes="Response line embedded as Word drawing; anchor labels pending drawing inspection.",
    )
    for sub, opts in [
        ("Air Temperature", "Warmer|No change|Cooler"),
        ("Relative Humidity", "Wetter|No change|Drier"),
        ("Wind Speed", "Stronger|No change|Weaker"),
        ("Solar Radiation", "Stronger|No change|Weaker"),
    ]:
        q(
            k,
            "7." + sub,
            "How would you prefer the following meteorological parameters to be?",
            "T" if sub == "Air Temperature" else "E",
            "ord",
            opts,
            sub=sub,
            group="7",
        )
    q(
        k,
        "8",
        "Please describe your acceptable level for current thermal environment",
        "T",
        "bin",
        "Unacceptable|Acceptable",
    )
    q(
        k,
        "9",
        "How often do you come to/pass this place?",
        "B",
        "single",
        "Every Day|Every Week|Every Month|Rarely|First time",
    )
    q(
        k,
        "10",
        "How long do you spend outdoors every day?",
        "B",
        "ord",
        "0–3 hours|3–6 hours|6–9 hours|≥9 hours",
    )
    q(
        k,
        "11",
        "How long have you spent in this particular outdoor place?",
        "B",
        "ord",
        "<15 min|15–30 min|30–60 min|>60 min",
    )
    q(
        k,
        "12.heating",
        "What is your daily heating / cooling mode?",
        "B",
        "choice",
        "heating equipment|air conditioning|electric heating equipment (electric fan, electric mattress)",
        sub="Heating method",
        group="12",
    )
    q(
        k,
        "12.cooling",
        "What is your daily heating / cooling mode?",
        "B",
        "choice",
        "air conditioner|electric fan|fan",
        sub="Cooling mode",
        group="12",
    )
    q(
        k,
        "13",
        "How many days per week do you use heating / cooling equipment?",
        "B",
        "ord",
        "≤1 day|1–3 days|more than 3 days|every day",
    )
    q(
        k,
        "14",
        "How many hours do you use heating / cooling equipment indoors every day?",
        "B",
        "ord",
        "0 hours|0–3 hours|3–6 hours|more than 6 hours",
    )
    q(
        k,
        "15",
        "What is your main reason of visiting the space?",
        "B",
        "single",
        "Social (Social network, appointment, habit)|Physical (doing exercise, health condition, activity)|Design (design of park, facilities, greenery)|Spatial (live nearby, passing by)",
        [1, 2, 3, 4],
    )
    q(
        k,
        "16",
        "Are you satisfied with this space?",
        "E",
        "ord",
        "Slightly dissatisfied|Moderate|Dissatisfied|Slightly satisfied|Satisfied",
        notes="Nonmonotonic printed order retained.",
    )
    for sub, opts in [
        (
            "Cold",
            "Moving into sunlight|Adding clothes|Taking exercises|Drinking hot water",
        ),
        (
            "Hot",
            "Moving to tree shade|Moving to building shade|Opening an umbrella|Removing clothes|Drinking water|Wearing sun hats|Reducing exercise",
        ),
    ]:
        q(
            k,
            "17." + sub,
            "In the current season, when you feel cold/hot outdoors, without returning indoors, you will:",
            "B",
            "multi",
            opts,
            sub=sub,
            group="17",
        )
    study(
        k,
        "Xi’an region",
        "China",
        [
            "Hengda residential district: RB, LP, EP and WP",
            "Wangshang village: RB, LP, EP and WP",
        ],
        8,
        "19 December 2021; 1–3 April 2022; 6–8 July 2022",
        None,
        [5, 6],
        season="winter, spring and summer",
        count_unit="four space types in each of two settlements",
    )
    k = p("GTDJZRWB")
    header(k, "gender|height|weight", page=28)
    q(k, "2", "Age", "P", "ord", "≤20|20–30|31–40|41–50|51–60|≥61", page=28)
    q(
        k,
        "3",
        "Reason for being in the village",
        "B",
        "single",
        "Working|Resident|Sightseeing",
        page=28,
    )
    q(
        k,
        "4",
        "How long have you lived in the village",
        "P",
        "single",
        "Local resident|≥5 years|1–5 years|1–12 months|1–7 days|Within 1 day",
        page=28,
    )
    q(
        k,
        "5",
        "Your clothing",
        "B",
        "multi",
        "Sleeveless vest|Short-sleeve T-shirt|Short-sleeve shirt|Long-sleeve shirt|Sun-protective jacket|Light jacket|Shorts|Cropped pants|Thin long pants|Tights/Leggings|Long skirt|Short skirt|Sleeveless dress|Short-sleeve dress|Long-sleeve dress|Short socks|Long socks|Slippers/Sandals|Flats|Sneakers|Boots|Hat|Mask|Gloves|Scarf|Cooling arm sleeves",
        page=28,
    )
    q(
        k,
        "6",
        "What has been your main activity during the past 15 minutes?",
        "B",
        "single",
        "Sitting|Standing|Walking|Taking care of a child|Exercising",
        page=28,
    )
    for sub in ["Weekdays", "Weekends"]:
        q(
            k,
            "7." + sub,
            "Please circle the time period when you usually engage in outdoor activities.",
            "B",
            "time_interval",
            None,
            sub=sub,
            group="7",
            page=28,
            notes="Time-range selection on an hourly line from 05:00 through 21:00; no single discrete option list.",
        )
    q(
        k,
        "8",
        "How do you feel about the thermal sensation at this moment?",
        "T",
        "ord",
        "Cold|Cool|Slightly cool|Neutral|Slightly warm|Warm|Hot",
        [-3, -2, -1, 0, 1, 2, 3],
        page=28,
    )
    q(
        k,
        "9",
        "How comfortable do you feel in this place?",
        "T",
        "ord",
        "Comfortable|Slightly uncomfortable|Uncomfortable|Very uncomfortable|Extremely uncomfortable",
        [0, 1, 2, 3, 4],
        page=28,
    )
    locations = "Historic street|In front of houses|Riverside path|Memorial square|Waterfront pier|Under old trees|Village green space|On the bridge"
    q(
        k,
        "10",
        "In summer, which places in the village do you think are cooler and more comfortable?",
        "E",
        "multi",
        locations,
        page=28,
    )
    q(
        k,
        "11",
        "Where do you usually carry out outdoor leisure activities in summer?",
        "B",
        "multi",
        locations + "|No outdoor activities",
        page=28,
    )
    study(
        k,
        "Wuxi",
        "China",
        ["Yaogeli Village", "Zhu Village", "Huangtutang Ancient Village"],
        3,
        "3–5 July 2025",
        "09:00–18:00",
        [1, 3, 12],
        season="summer",
        count_unit="villages; public-space sublocations require separate count",
    )
    k = p("KCN2BXUJ")
    for label, text, realm, opts in [
        (
            "Q1",
            "Temperature sensation",
            "T",
            "Cool|Unlabelled -1|Unlabelled 0|Unlabelled +1|Hot",
        ),
        (
            "Q2",
            "Humidity sensation",
            "E",
            "Dry|Unlabelled -1|Unlabelled 0|Unlabelled +1|Humid",
        ),
        (
            "Q3",
            "Breeze sensation",
            "E",
            "Breezy|Unlabelled -1|Unlabelled 0|Unlabelled +1|Breezeless",
        ),
        (
            "Q4",
            "Comfort",
            "T",
            "Uncomfortable|Unlabelled -1|Unlabelled 0|Unlabelled +1|Comfortable",
        ),
        (
            "Q5",
            "Sweatless",
            "H",
            "Sweating|Unlabelled -1|Unlabelled 0|Unlabelled +1|Without Sweat",
        ),
        (
            "Q6",
            "Demand for cooling",
            "T",
            "Week|Unlabelled -1|Unlabelled 0|Unlabelled +1|Strong",
        ),
        (
            "Q7",
            "Demand for dehumidify",
            "E",
            "Week|Unlabelled -1|Unlabelled 0|Unlabelled +1|Strong",
        ),
        (
            "Q8",
            "Demand for breeze",
            "E",
            "Week|Unlabelled -1|Unlabelled 0|Unlabelled +1|Strong",
        ),
    ]:
        q(
            k,
            label,
            text,
            realm,
            "ord",
            opts,
            [-2, -1, 0, 1, 2],
            notes="Intermediate numeric positions are unlabeled; Week is the printed endpoint spelling.",
        )
    q(k, "gender", "Gender", "P", "bin", "Male|Female")
    q(
        k,
        "location.longitude",
        "Questionnaire Location",
        "A",
        "num",
        sub="longitude",
        group="location",
    )
    q(
        k,
        "location.latitude",
        "Questionnaire Location",
        "A",
        "num",
        sub="latitude",
        group="location",
    )
    study(
        k,
        "Zhengzhou",
        "China",
        ["Western-bank green area of Longzi River Park, 19.3 ha"],
        1,
        "July–August 2023; individual survey dates shown in Figure 3",
        "17:00–19:00",
        [3, 4],
        season="summer",
        count_unit="park study area; questionnaires spatially positioned",
    )
    k = p("L4CRHQIN")
    header(k, "time|location|gender|hometown|age|height|weight")
    q(k, "industry", "Industry", "P", "text")
    q(k, "company", "You are here", "S", "bin", "Alone|With a companion")
    q(
        k,
        "transport",
        "Transportation",
        "B",
        "single",
        "Walking|Self-driving|Rental car|Town bus|Subway|Bike (Scooter)",
    )
    q(
        k,
        "education",
        "Education",
        "P",
        "ord",
        "Secondary school|Junior High School|Junior High School|Bachelor|Graduate",
        notes="Duplicate Junior High School printed; retained as separate ordered options.",
    )
    q(
        k,
        "income",
        "Monthly income",
        "P",
        "ord",
        "<3000|3000–5000|5000–8000|8000–10000|>10000",
    )
    q(
        k,
        "outfits",
        "Outfits",
        "B",
        "multi",
        "Short sleeve Shirt|Hoodie|Jacket|Long sleeve|Sweater|Dress|Long pants|Short skirt|Stocking|Shorts|Long skirt|Sneakers|Canvas shoes|Lady’s shoes|Flip-flops|Leather shoes|Hat|Headscarf|Sunglasses",
    )
    q(k, "outfits.other", "Other (e.g., umbrella, etc.)", "B", "text")
    q(
        k,
        "1",
        "How long have you been living in Dalian?",
        "P",
        "ord",
        "<1 month|1–6 months|0.5–1 year|1–3 years|>3 years",
    )
    q(
        k,
        "2",
        "How often do you visit this location?",
        "B",
        "single",
        "First visit|Several times a year|Several times a month|Several times a week|Every day",
    )
    q(
        k,
        "3.duration",
        "How long have you been outside?",
        "B",
        "ord",
        "<15 minutes|15–30 minutes|30–60 minutes|>60 minutes",
        notes="Source numbering repeats 3.",
    )
    q(
        k,
        "3.purpose",
        "What is the purpose of your visit?",
        "B",
        "choice",
        "Doing exercise|Singing|Sightseeing|Walking|Dating|Traveling|Walking",
        notes="Source repeats Walking and source question number 3.",
    )
    q(
        k,
        "4",
        "What were your main activities in the last 20 minutes?",
        "B",
        "single",
        "Sitting quietly (walking, playing with mobile phones, reading books, etc.)|Standing (chatting, playing with mobile phones, sightseeing, etc.)|Low-intensity exercise (walking, walking a dog, singing, etc.)|Medium-intensity exercise (slow dancing, Tai Chi, brisk walking, doing parent-child activities, etc.)|High-intensity exercise (vigorous dancing, fast running, etc.)",
    )
    q(
        k,
        "5",
        "How comfortable do you think the overall environment is at present?",
        "E",
        "graphic",
        "Uncomfortable|Slightly uncomfortable|Netural|Slightly comfortable|Comfortable",
        [-2, -1, 0, 1, 2],
    )
    q(
        k,
        "6",
        "How do you feel about the current thermal environment?",
        "T",
        "graphic",
        "Very cold|Cold|Cool|Slightly cool|Netural|Slightly warm|Warm|Hot|Very hot",
        [-4, -3, -2, -1, 0, 1, 2, 3, 4],
    )
    q(
        k,
        "7",
        "Do you feel comfortable with the current thermal environment?",
        "T",
        "graphic",
        "Uncomfortable|Slightly uncomfortable|Netural|Slightly comfortable|Comfortable",
        [-2, -1, 0, 1, 2],
    )
    q(
        k,
        "8",
        "How receptive are you to the current thermal environment?",
        "T",
        "ord",
        "Completely unacceptable|Unacceptable|Acceptable|Completely acceptable",
    )
    study(
        k,
        "Dalian",
        "China",
        [
            "14 built-environment study areas, LCZ classifications, 36 measurement points"
        ],
        14,
        "1–12 August 2023",
        "09:00–17:00",
        [1, 4, 7],
        season="summer",
        notes="14 study areas and 36 individual measurement points retained separately.",
    )
    k = p("GRYPZX57")
    q(
        k,
        "1.sensation",
        "What is your current thermal perception (TSV)?",
        "T",
        "graphic",
        "Very cold|Cool|Slightly cool|Neutral|Slightly warm|Warm|Hot|Very hot",
        [-3, -2, -1, 0, 1, 2, 3, 4],
    )
    q(
        k,
        "1.comfort",
        "What is your current thermal comfort level (TCV)?",
        "T",
        "graphic",
        "Comfortable|Just acceptable|Slightly uncomfortable|Uncomfortable|Very uncomfortable",
        [0, 1, 2, 3, 4],
        notes="Source repeats item number 1.",
    )
    q(
        k,
        "2",
        "What are you wearing currently?",
        "B",
        "single",
        "Short trousers and short (T-)shirt/skirt|Long trousers and short (T-)shirt|Long trousers and thin coat|Long trousers and thick coat",
        [0.3, 0.5, 0.8, 1.0],
        unit="clo",
    )
    q(k, "3", "Please tell your gender", "P", "bin", "M|F")
    for sub in ["Weight", "Height", "age"]:
        q(
            k,
            "4." + sub,
            "Please tell your body conditions and age",
            "P",
            "num",
            sub=sub,
            group="4",
        )
    q(
        k,
        "5",
        "What was your activity condition 10 min ago?",
        "B",
        "single",
        "Steady sitting|Steady standing|Slightly walking|Fast walking|Running/Strong sports",
        [1.0, 1.4, 2.2, 3.0, 8.0],
    )
    q(
        k,
        "6",
        "You want the temperature at this time:",
        "T",
        "ord",
        "Lower|No change|Higher",
    )
    q(
        k,
        "7",
        "What you’re looking for:",
        "E",
        "ord",
        "More shade|No change|More sunshine",
    )
    q(
        k,
        "8",
        "What changes would you like to see along the river to improve your thermal sensation?",
        "E",
        "choice",
        "More tree canopies|More artificial canopies|More water surfaces|No change",
    )
    q(
        k,
        "9",
        "How do you wish to move towards the water surface?",
        "B",
        "ord",
        "Farther|Far|No change|Near|Closer",
        [-2, -1, 0, 1, 2],
    )
    q(
        k,
        "10",
        "Satisfaction with surface thermal regulation?",
        "E",
        "ord",
        "Very dissatisfied|Not satisfied|Slightly dissatisfied|Neutral|Slightly|Satisfied|Very satisfied",
        [-3, -2, -1, 0, 1, 2, 3],
    )
    q(
        k,
        "11",
        "What is your current location?",
        "A",
        "single",
        [f"{a}{n}" for a in "AB" for n in range(1, 9)],
    )
    q(k, "12.time", "What is current time?", "A", "time", group="12")
    q(k, "12.date", "dd mm yyyy", "A", "date", group="12")
    study(
        k,
        "Mianyang",
        "China",
        [
            "Fujiang River subsites either side of DFH, groups A and B with eight points each"
        ],
        16,
        "16–23 July 2023",
        "08:00–20:00",
        [3, 4, 5],
        season="summer",
        count_unit="sampling points across two subsites",
    )
    k = p(
        "8IIMRKJE",
        "Figure 4 supplies park-visiting questions; the paper also discusses a thermal survey whose complete form is unprinted.",
    )
    rows = [
        ("1", "Just got here?", "B", "single", "yes|a short while|a long time"),
        ("2", "How did you get here?", "B", "single", "walk|cycle|bus"),
        (
            "3",
            "Do you come here every day?",
            "B",
            "single",
            "yes|usually|sometimes|pass by",
        ),
        (
            "4",
            "What is the most important factor in choosing this location? (Multiple choices are allowed)",
            "E",
            "multi",
            "there is shade|nice and cool|good natural ventilation|many people and lively|close to home|this is the only one park nearly",
        ),
        (
            "5",
            "How far is it from here to your home?",
            "B",
            "ord",
            "within 15 minutes on foot|within 30 minutes on foot|within 45 minutes on foot|more than 45 minutes on foot",
        ),
        (
            "7",
            "What is the main reason for coming to the park? (Multiple choices are allowed)",
            "B",
            "multi",
            "exercise|stroll|play with others|there are many people and lively|cool|other",
        ),
        (
            "8",
            "Does the hot weather not affect your coming here?",
            "B",
            "ord",
            "no|a little|yes",
        ),
    ]
    for label, text, realm, kind, opts in rows:
        q(k, label, text, realm, kind, opts)
    q(
        k,
        "6.morning",
        "What time do you usually go out?",
        "B",
        "choice",
        "around 5 o’clock|around 6 o’clock|around 7 o’clock|around 8 o’clock|around 9 o’clock|around 10 o’clock|other time",
        sub="Morning",
        group="6",
    )
    q(
        k,
        "6.afternoon",
        "What time do you usually go out?",
        "B",
        "choice",
        "around 5 o’clock|around 5 o’clock|around 5 o’clock|around 5 o’clock|around 5 o’clock|other time",
        sub="Afternoon",
        group="6",
        notes="The displayed afternoon row repeats 5 o’clock across five entries; source anomaly preserved.",
    )
    header(k, "date|time")
    q(k, "point", "Measuring point", "A", "text")
    q(k, "investigator", "Investigator", "A", "text")
    study(
        k,
        "Anyang",
        "China",
        ["People’s Park tree-shaded and open spaces"],
        1,
        "27 June–5 July 2023; 2 July excluded; source reports seven survey days",
        "06:00–11:00 and 15:00–19:00",
        [2, 3, 4],
        season="summer",
        count_unit="park; several shade/open microenvironments",
    )
    # Extend the pilot records with context from their full papers.
    study(
        "DLMGBCJP",
        "Hong Kong",
        "China",
        [
            "15 sites in pedestrian streets (8), residential estates (4), parks/open spaces (3)"
        ],
        15,
        "June–September 2017, clear summer days",
        "10:00–16:00",
        [2, 3, 4],
        season="summer",
    )
    study(
        "XD6VK9K3",
        "Xi’an",
        "China",
        ["Urban park spaces ES, WS, PG and EP"],
        4,
        "2–4 January 2020; 4–6 July 2020",
        "Winter 08:30–17:00; summer 08:30–17:30",
        [2, 3, 4],
        season="winter and summer",
        count_unit="spaces within one urban park",
    )
    study(
        "NTXF2JYZ",
        "Shanghai",
        "China",
        ["University campus grand lawn", "Lakeside lawn", "Shaded place"],
        3,
        "Six field surveys, 1 May–3 November 2019",
        None,
        [2, 3, 5, 6],
        season="May–November",
        count_unit="campus survey settings",
    )
    study(
        "BFVKR4WF",
        "Mianyang",
        "China",
        ["SWUST campus lake, east and west banks; 18 lakeshore measurement points"],
        18,
        "July and September 2022; per-point dates in Table 1, including 20/25 July and 18 September",
        "09:00–20:00",
        [2, 3, 4],
        season="summer and late hot season",
        count_unit="lakeshore measurement points",
        notes="Site triplets on questionnaire differ from nine east/nine west positions described in methods; retain count basis.",
    )
    study(
        "WJIG5IUR",
        "Huangshan",
        "China",
        ["Community park, six measured spaces S1, S2, L3, L4, M5 and I6"],
        6,
        "16, 17, 18, 19 and 29 January; 2 February 2023",
        "09:00–12:00 and 13:00–16:00",
        [2, 3],
        season="winter",
        count_unit="measurement spaces in one 0.7-ha park",
    )
