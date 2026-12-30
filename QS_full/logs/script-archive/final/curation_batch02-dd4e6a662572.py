"""2026-12-30. Full-set source transcription, second ten-paper evidence batch."""


def run(api):
    p, q, study, issue, header = api
    k = p(
        "L36BH58M",
        "Table 7 reproduces question wording alongside outcome statistics. Only printed response alternatives are retained.",
    )
    q(k, "1", "(By observation) Gender", "P", "bin", "Female|Male")
    q(
        k,
        "2",
        "Which of the following age group are you in?",
        "P",
        "ord",
        "<15|15–24|25–44|45–64|>64",
    )
    q(
        k,
        "3",
        "How many and what types of garments are you wearing?",
        "B",
        "text",
        notes="Table reports derived clothing insulation statistics; garment-response checklist is not reproduced.",
    )
    for sub in ["height", "weight"]:
        q(
            k,
            "4." + sub,
            "What is your height and weight?",
            "P",
            "num",
            sub=sub,
            group="4",
            notes="BMI categories in the results are derived groups and not respondent options.",
        )
    q(k, "5", "Did you do any physical exercise today?", "B", "bin", "No|Yes")
    q(
        k,
        "6",
        "How long have you been living in Hong Kong?",
        "P",
        "ord",
        "<5|5–10|10–15|15–20|>25",
        unit="years",
        notes="Preserve gap between printed 15–20 and >25 categories; original unbinned answers may have been grouped for analysis.",
    )
    q(
        k,
        "7",
        "How long have you been staying outdoor?",
        "B",
        "ord",
        "<10|11–20|21–30|31–60|>60",
        unit="min",
    )
    q(
        k,
        "8",
        "How often do you come to this park?",
        "B",
        "single",
        "First time|Weekly|Monthly|Yearly|Less than once a year",
    )
    q(
        k,
        "9",
        "Which kind of lifestyle do you prefer?",
        "P",
        "single",
        "City (e.g. shopping)|No preference|Nature (e.g. hiking)",
    )
    for label, sub in [
        ("10", "sunlight and glare"),
        ("11", "air quality"),
        ("12", "acoustic environment"),
        ("13", "smell of the environment"),
    ]:
        q(k, label, f"Do you feel uncomfortable with the {sub}?", "E", "bin", "No|Yes")
    q(
        k,
        "14",
        "What is your thermal sensation at this moment?",
        "T",
        "ord",
        "Very cold|Cold|Cool|Slight cool|Neutral|Slightly warm|Warm|Hot|Very hot",
        list(range(-4, 5)),
    )
    q(
        k,
        "15",
        "Do you prefer the thermal environment to be cooler, warmer or no change?",
        "T",
        "ord",
        "Want cooler|Want no change|Want warmer",
        [-1, 0, 1],
    )
    q(
        k,
        "16",
        "Do you find the present thermal environment acceptable?",
        "T",
        "bin",
        "Acceptable|Unacceptable",
        [1, 0],
        page=7,
    )
    q(
        k,
        "17",
        "If you were asked to stay at this location for one hour from now, will you find the thermal environment too cold, too hot or acceptable?",
        "T",
        "single",
        "Too cold|Too hot|Acceptable",
        [-1, 1, 0],
        page=7,
        notes="Initially acceptable/unacceptable; if unacceptable, follow-up distinguishes too cold/too hot.",
    )
    study(
        k,
        "Hong Kong",
        "China",
        ["Zero Carbon Building urban park, Kowloon Bay; four survey positions"],
        4,
        "Three consecutive days each month, April 2017–March 2018",
        "07:00 to sunset",
        [3, 4],
        season="year-round",
        count_unit="survey positions within one park",
    )
    k = p(
        "V4LYLRC6",
        "Bilingual English/Chinese form; English response labels transcribed.",
    )
    rows = [
        (
            "1",
            "Thermal sensation vote",
            "T",
            "Cold|Cool|Slightly Cool|Neutral|Slightly Warm|Warm|Hot",
        ),
        (
            "2",
            "Solar sensation vote",
            "E",
            "Very Weak|Weak|Slightly Weak|Neutral|Slightly Strong|Strong|Very Strong",
        ),
        (
            "3",
            "Wind sensation vote",
            "E",
            "Very Weak|Weak|Slightly Weak|Neutral|Slightly Strong|Strong|Very Strong",
        ),
        (
            "4",
            "Humidity sensation vote",
            "E",
            "Very Dry|Dry|Slightly Dry|Neutral|Slightly Humid|Humid|Very Humid",
        ),
        (
            "5",
            "Thermal comfort",
            "T",
            "Very Uncomfortable|Uncomfortable|Comfortable|Very Comfortable",
        ),
        (
            "6",
            "Convenience perception",
            "E",
            "Very Inconvenient|Inconvenient|Neutral|Convenient|Very Convenient",
        ),
        (
            "7",
            "Visual comfort perception",
            "E",
            "Very Unpleasant|Unpleasant|Neutral|Pleasant|Very Pleasant",
        ),
        (
            "8",
            "Acoustic comfort perception",
            "E",
            "Very Noisy|Noisy|Neutral|Quiet|Very Quiet",
        ),
        ("9", "Air quality perception", "E", "Very Poor|Poor|Neutral|Good|Very Good"),
        ("10", "Safety Perception", "E", "Very Unsafe|Unsafe|Neutral|Safe|Very Safe"),
    ]
    for label, text, realm, opts in rows:
        q(
            k,
            label,
            text,
            realm,
            "ord",
            opts,
            notes="English labels read across the bilingual table; no printed numeric code assigned.",
        )
    study(
        k,
        "Hong Kong",
        "China",
        [
            "12 diverse urban settings including housing estates, Central streets, Hong Kong Park and Central Pier"
        ],
        12,
        "16 hot sunny survey days between June and September 2017",
        "10:00–16:00",
        [2, 3, 7],
        season="summer",
    )
    k = p("KNMHEVS8")
    header(k, "date")
    q(k, "header.time", "Time", "A", "single", "09:00–09:30|12:00–12:30|16:00–16:30")
    q(k, "header.section", "Section No.", "A", "text")
    q(k, "1", "Gender", "P", "bin", "Male|Female", list("ab"))
    q(
        k,
        "2",
        "Age",
        "P",
        "ord",
        "Under 18 yrs|19–25 yrs|25–34 yrs|35–54 yrs|over 55 yrs",
        list("abcde"),
    )
    for sub, opts, codes in [
        ("Upper wear", "Vests|T-shirts|Long-sleeved shirts|Thin jackets", list("abcd")),
        ("Bottom", "Shorts/Short skirts|Pants/Long skirts", list("ab")),
        ("Foot wear", "Slippers/Sandals|Sneakers/Leather Shoes", list("ab")),
    ]:
        q(k, "3." + sub, "Dress", "B", "multi", opts, codes, sub=sub, group="3")
    q(
        k,
        "4",
        "Preferred time to come here",
        "B",
        "choice",
        "06:00–08:00|08:00–10:00|10:00–12:00|12:00–14:00|14:00–16:00|16:00–18:00|after 18:00",
        list("abcdefg"),
    )
    q(
        k,
        "5",
        "The main activity purpose to come here",
        "B",
        "choice",
        "Sitting for rest|Touring for entertainment|Walking|Jogging|Cycling|Dating",
        list("abcdef"),
    )
    for label, text, realm, opts in [
        (
            "6",
            "Current thermal sensation vote",
            "T",
            "Cold|Cool|Slightly cool|Neutral|Slightly warm|Warm|Hot",
        ),
        (
            "7",
            "Current thermal comfort vote",
            "T",
            "Comfortable|Slightly uncomfortbale|Uncomfortable|Very uncomfortable|Unbearable",
        ),
        (
            "8",
            "How do you like the current wind speed",
            "E",
            "Weak|Slightly weak|Neutral|Slightly strong|Strong",
        ),
        (
            "9",
            "How do you like the current relative humidity",
            "E",
            "Dry|Slightly dry|Neutral|Slightly wet|Wet",
        ),
        (
            "10",
            "How do you like the current air temperature",
            "T",
            "Low|Slightly low|Neutral|Slightly high|High",
        ),
        (
            "11",
            "How do you like the current solar radiation",
            "E",
            "Weak|Slightly weak|Neutral|Slightly heavy|Heavy",
        ),
    ]:
        q(k, label, text, realm, "ord", opts, list("abcdefg")[: len(opts.split("|"))])
    study(
        k,
        "Qingdao",
        "China",
        [
            "Maidao Road–Haiyou Road section of Laoshan District Coastal Walkway; sections A–I"
        ],
        9,
        "11 and 12 September 2021",
        "09:00–09:30; 12:00–12:30; 16:00–16:30",
        [3, 4, 5],
        season="early autumn",
        count_unit="landscape sections along one 1.5-km walkway",
    )
    k = p(
        "QIJ4G3DE",
        "English transcription of the Spanish digital ODK instrument, four parts in Figures 4–5.",
    )
    q(
        k,
        "1.1",
        "How do you feel at this precise moment? Choose a point on the scale",
        "T",
        "graphic",
        "cold|cool|slightly cool|neutral|slightly warm|warm|hot",
        [-3, -2, -1, 0, 1, 2, 3],
    )
    for sub in ["Temperature", "Sunlight", "Wind speed", "Humidity"]:
        q(
            k,
            "1.2." + sub,
            "At this precise moment, do you find it the...?",
            "T" if sub == "Temperature" else "E",
            "bin",
            "pleasant|unpleasant",
            sub=sub,
            group="1.2",
        )
    q(
        k,
        "1.3",
        "On a scale of 1 to 5, where 1 is uncomfortable and 5 is comfortable, right now how do you find the weather on this site?",
        "T",
        "ord",
        "Uncomfortable|Unlabelled point 2|Unlabelled point 3|Unlabelled point 4|Comfortable",
        [1, 2, 3, 4, 5],
    )
    for sub, opts in [
        ("temperature", "A colder temperature|no changes|warmer temperature"),
        ("sunlight", "more sunlight|no changes|more shade"),
        ("wind", "more wind|no changes|less wind"),
        ("humidity", "more humidity|no changes|less humidity"),
    ]:
        q(
            k,
            "1.4." + sub,
            "At this precise moment, in this site, would you prefer...",
            "T" if sub == "temperature" else "E",
            "ord",
            opts,
            sub=sub,
            group="1.4",
        )
    q(
        k,
        "1.5",
        "On a personal level, how do you judge the local climate at this riverbank?",
        "T",
        "bin",
        "Generally acceptable|Generally unacceptable",
    )
    q(
        k,
        "1.6",
        "On a scale of 1 to 5, where 1 is intolerable and 5 is tolerable, habitually the climate at this riverbank is...",
        "T",
        "ord",
        "Intolerable|Unlabelled point 2|Unlabelled point 3|Unlabelled point 4|Tolerable",
        [1, 2, 3, 4, 5],
    )
    q(
        k,
        "1.7",
        "What measures would you take right now to feel more comfortable?",
        "B",
        "multi",
        "Use a parasol or a hat|Use an umbrella|Use more clothing|Use less clothing|Move to shade|Move to sunlight|No changes",
    )
    q(
        k,
        "2.1a",
        "What activity were you performing during the last 30–60 minutes?",
        "B",
        "single",
        "Exercising|Standing|Reclining|Walking|Seated|Sleeping",
    )
    q(
        k,
        "2.1b",
        "Fifteen minutes ago you were...?",
        "B",
        "single",
        "Indoors|Outdoors in shade|Outdoors in sunlight",
    )
    q(
        k,
        "2.1c",
        "If you were outdoors: What time in minutes has it been since you are outside?",
        "B",
        "ord",
        "less than 5|5 to 10|10 to 30|more than 30 minutes",
        condition="Outdoors previously",
    )
    q(
        k,
        "2.2",
        "How often do you come by here?",
        "B",
        "single",
        "First occasion|Few times a month|Many times a week|Rarely|Few times a week|Daily",
    )
    q(
        k,
        "2.3",
        "What activity have you come to do at this riverbank?",
        "B",
        "choice",
        "Tourism|Sports|Work|Eat a snack|Walking|Study|Take a break|Make a picnic",
    )
    for sub, opts in [
        ("pleasantness", "pleasant|unpleasant"),
        ("safety", "safe|unsafe"),
        ("acoustics", "calm|noisy"),
    ]:
        q(
            k,
            "2.4." + sub,
            "How do you perceive this urban environment on the riverbank?",
            "E",
            "bin",
            opts,
            sub=sub,
            group="2.4",
        )
    q(
        k,
        "2.5",
        "For you, the mobility to reach this place is...",
        "E",
        "bin",
        "easy access|difficult to access",
    )
    q(
        k,
        "2.5.transport",
        "Usually how do you move here?",
        "B",
        "single",
        "Walking|Bicycle|Car-Motorcycle|Public transport",
    )
    for sub in [
        "Trees providing shade",
        "The benches and covered spaces",
        "The green areas and gardens",
        "Business and local commerce",
    ]:
        q(
            k,
            "2.6." + sub,
            "Do you consider that in this riverbank environment...",
            "E",
            "bin",
            "Increment|Keep without changes",
            sub=sub,
            group="2.6",
        )
    q(
        k,
        "3.1a",
        "Do you reside in Cuenca since your birth?",
        "P",
        "bin",
        "Yes|No",
        page=6,
    )
    q(
        k,
        "3.1b",
        "If not, since when do you reside in the city of Cuenca?",
        "P",
        "text",
        page=6,
        condition="Not resident since birth",
        notes="Years/months/days printed.",
    )
    q(
        k,
        "3.1c",
        "If you were not born in Cuenca, what is your place of birth?",
        "P",
        "text",
        page=6,
    )
    q(
        k,
        "3.2",
        "What is your age?",
        "P",
        "ord",
        "Between 13–17 years old|Between 18–39 years old|Between 40–65 years old|More than 65 years old",
        page=6,
    )
    for label, text in [
        ("3.3", "How tall are you?"),
        ("3.4", "How much do you weigh?"),
    ]:
        q(k, label, text, "P", "num", page=6)
    q(
        k,
        "3.5",
        "What is your level of education?",
        "P",
        "ord",
        "School|High School|Graduate|Master degree|Ph.D.|No studies",
        page=6,
    )
    q(
        k,
        "3.6a",
        "What is your current daily activity?",
        "P",
        "single",
        "Study|Work|Study & Work|Retired|Housewife|Unemployed|Other (please specify)",
        page=6,
    )
    q(
        k,
        "3.6a.other",
        "Other (please specify)",
        "P",
        "text",
        condition="Other occupation",
        page=6,
    )
    q(
        k,
        "3.6b",
        "On a scale of 1 to 5 where 1 is dissatisfied and 5 is satisfied, how do you feel now with your main daily activity?",
        "Y",
        "ord",
        "Dissatisfied|Unlabelled point 2|Unlabelled point 3|Unlabelled point 4|Satisfied",
        [1, 2, 3, 4, 5],
        page=6,
    )
    for label, text, realm, opts in [
        ("4.1", "The respondent was...", "P", "Man|Woman"),
        ("4.2", "The respondent was...", "S", "Alone|With more people"),
        ("4.3", "The respondent was...", "E", "Under shade|Under sunlight"),
        ("4.4", "The respondent’s position was...", "B", "Standing|Reclining|Seated"),
        ("4.5", "Skin tone...", "P", "Very light|Light|Medium|Dark"),
    ]:
        q(
            k,
            label,
            text,
            realm,
            "single" if len(opts.split("|")) > 2 else "bin",
            opts,
            page=6,
        )
    for sub, opts in [
        ("T-shirts", "Short sleeve|Long sleeve"),
        ("Shirt or blouse", "Short sleeve|Long sleeve"),
        ("Sweater", "Lightweight|Normal|Heavy|Vest"),
        ("Jackets", "Lightweight|Normal|Coat"),
        ("Pants", "Of cloth|Jeans|Shorts|Sports"),
        ("Skirts", "Lightweight|Heavyweight"),
        ("Shoes", "Thin sole|Thick sole|Boots"),
    ]:
        q(
            k,
            "4.6." + sub,
            "Mark the necessary options to describe the respondent’s clothing pattern...",
            "B",
            "multi",
            opts,
            sub=sub,
            group="4.6",
            page=6,
        )
    q(k, "geo", "GEOREFERENCED LOCATION (DIGITAL)", "A", "text", page=6)
    study(
        k,
        "Cuenca",
        "Ecuador",
        [
            "Central Campus (CC), University of Cuenca riverbank",
            "Paraiso Campus (CP), University of Cuenca riverbank",
        ],
        2,
        "23–29 January, 17–23 April and 3–9 July 2017",
        "08:30–17:30",
        [3, 4],
        season="warm, intermediate and cold representative months",
    )
    k = p("3YEBNH4R")
    header(k, "date|time|gender|height|weight")
    q(
        k,
        "header.location",
        "Location",
        "A",
        "single",
        "Unshaded space|Shaded space|Tall tree|Low tree|Chinese corridor|Western corridor|Chinese pavilion|General pavement|Open ground",
    )
    q(
        k,
        "4",
        "Year",
        "P",
        "ord",
        "<10|11–20|21–30|31–40|41–50|51–60|61–70|71–80|>81",
        notes="Age categories printed under Year.",
    )
    q(k, "5", "The purpose of being here", "B", "single", "Fallow|Fitness|Journey|Work")
    q(
        k,
        "6",
        "The frequency of coming here",
        "B",
        "text",
        notes="Blank field; no alternatives printed.",
    )
    q(
        k,
        "7",
        "Length of stay (minutes)",
        "B",
        "ord",
        "30|60|90|120|150|180",
        unit="minutes",
    )
    q(
        k,
        "8",
        "Ongoing activities",
        "B",
        "choice",
        "Chat (site)|Chat (sit)|Rest|Go for a walk|Play chess|Badminton|Table tennis|Running|Square dance|Shadowboxing",
        list(range(1, 11)),
    )
    q(
        k,
        "9",
        "Mood",
        "Y",
        "ord",
        "Very negative|More negative|normal|More active|Very positive",
        [1, 2, 3, 4, 5],
    )
    q(
        k,
        "10",
        "Please describe how you feel now",
        "T",
        "ord",
        "Cold|Cool|Slightly cool|Neutral|Slightly warm|Warm|Warm",
        [-3, -2, -1, 0, 1, 2, 2],
        notes="The source repeats Warm and +2 at the final two positions.",
    )
    q(
        k,
        "11",
        "Please describe your current thermal acceptability",
        "T",
        "ord",
        "Unacceptable|Slightly Unacceptable|Neutral|Slightly Acceptable|Acceptable",
        [-2, -1, 0, 1, 2],
    )
    q(
        k,
        "12",
        "Please describe your current thermal comfort",
        "T",
        "ord",
        "Very Uncomfortable|Uncomfortable|Slightly Uncomfortable|Neutral|Slightly Comfortable|Comfortable|Very Comfortable",
        [-3, -2, -1, 0, 1, 2, 3],
    )
    for sub in ["Temperature", "Humidness", "Solar radiation", "Wind"]:
        q(
            k,
            "13." + sub,
            "How do you want the following meteorological environment parameters to change (-1 means need to be reduced, 0 means need not change, 1 means need to increase)",
            "T" if sub == "Temperature" else "E",
            "ord",
            "Need to be reduced|Need not change|Need to increase",
            [-1, 0, 1],
            sub=sub,
            group="13",
        )
    for sub, opts in [
        ("Top", "Short-sleeved|Long-sleeved|Sun-protective clothing"),
        ("Bottoms", "Shorts|Skirts|Trousers|Long skirts"),
        ("Shoes", "Low tops (Sandals or not)|High tops"),
        ("Other clothing", "Hat|Sunglasses|Mouth/Mask|Ice sleeves"),
    ]:
        q(
            k,
            "14." + sub,
            "What you’re wearing now",
            "B",
            "multi",
            opts,
            sub=sub,
            group="14",
        )
    q(k, "14.more", "More clothes", "B", "text")
    study(
        k,
        "Xi’an",
        "China",
        ["Xi’an Park around City; nine setting types shown on form"],
        None,
        "July and August 2021 and 2022; 15 days in 2021 and 11 days in 2022",
        "09:30–18:00",
        [4, 5],
        season="summer",
        notes="Nine setting labels describe contexts; the unique geographic survey-site count needs confirmation from Figure 3.",
    )
    k = p("YA4ANBW5")
    header(k, "date|time")
    q(k, "bracelet", "Bracelet number", "A", "text")
    q(k, "temperature", "Tc", "A", "num", unit="°C")
    q(k, "response_time", "Response time", "A", "text")
    q(
        k,
        "sensation",
        "How you feel (single choice)",
        "T",
        "ord",
        "very hot|hot|a little hot|neutral|a little cold|cold|very cold",
    )
    q(
        k,
        "accept",
        "Your heat acceptability (single choice)",
        "T",
        "bin",
        "Acceptable|Not Acceptable",
    )
    q(
        k,
        "comfort",
        "Your thermal comfort (single choice)",
        "T",
        "ord",
        "Comfortable|Average|Uncomfortable",
    )
    q(
        k,
        "adaptation",
        "Your heat acclimatisation behaviours (which of the following behaviours would make you feel cooler) (ranked, 1 being the most desired, 7 being the least desired)",
        "B",
        "rank",
        "Drink water|Shading|Using the fan|Undress|Spray cooling|Ice cooling|Longer breaks",
        notes="Rank all seven alternatives from 1 to 7; this is a ranking question.",
    )
    study(
        k,
        "Zhuzhou",
        "China",
        ["Primary-school outdoor exercise campus"],
        1,
        "Daytime 10–11 and 17–18 May 2025; nighttime 12–16 May 2025; pre-experiment 9 May",
        "Daytime 09:00–18:00; nighttime 19:15–22:00",
        [3, 5, 6],
        season="May",
        design="day/night physical-activity field experiment",
    )
    k = p("NUCF9HM4")
    header(k, "location|time|date|gender|age|height|weight|hometown|residence", page=15)
    q(
        k,
        "I.1",
        "Please check all of the subject’s current clothing (multiple choice)",
        "B",
        "multi",
        "Sleeveless vest|Long-sleeved T-shirt|Short-sleeved T-shirt|Jacket|Short trousers|Long trousers|Thin trousers|Thick trousers|Short skirt|Long skirt|Long-sleeved dress|Short-sleeved dress|Socks|Shoes|Boots|Hat|Mouthpieces",
        page=15,
    )
    q(
        k,
        "I.1.other",
        "If this subject wears other clothes, please describe specifically",
        "B",
        "text",
        page=15,
    )
    q(
        k,
        "I.2",
        "What was the subject doing in the last 20 minutes (single choice)",
        "B",
        "single",
        "High-intensity exercise (Ball sports)|Medium-intensity exercise (Jogging)|Low-intensity exercise (Walking)|Standing (Standing PE formation)|Seated (Classroom lessons)|Reclining (Naps)",
        page=15,
    )
    q(
        k,
        "II.1",
        "Please describe your current thermal sensation",
        "T",
        "ord",
        "Very cold|Cold|Cool|Neutral|Warm|Hot|Very hot",
        page=15,
    )
    q(
        k,
        "II.2",
        "Please describe your thermal comfort level",
        "T",
        "ord",
        "Uncomfortable|Just so-so|Comfortable",
        page=15,
    )
    q(
        k,
        "II.3",
        "Please describe your acceptable level for current thermal environment",
        "T",
        "bin",
        "Unacceptable|Acceptable",
        page=15,
    )
    for sub, opts in [
        ("Temperature", "Warmer|No change|Cooler"),
        ("Wind speed", "Higher|No change|Lower"),
        ("Solar radiation", "Stronger|No change|Weaker"),
    ]:
        q(
            k,
            "II.4." + sub,
            "How would you prefer the following meteorological parameters to be?",
            "T" if sub == "Temperature" else "E",
            "ord",
            opts,
            sub=sub,
            group="II.4",
            page=15,
        )
    q(
        k,
        "II.5",
        "In summer, when you feel hot outdoors, without returning indoors, you will:",
        "B",
        "multi",
        "Move to tree shade|Use umbrella|Put hat on|Remove clothes|Drink water",
        page=15,
    )
    q(
        k,
        "III.1",
        "What type of arborvitae do you like?",
        "E",
        "choice",
        "Deciduous|Evergreen|High and large",
        page=15,
    )
    q(
        k,
        "III.2",
        "How would you like your campus to be planted",
        "E",
        "choice",
        "Single large tree planting|Planted in the form of a plant community|Planting trees in rows",
        page=15,
    )
    study(
        k,
        "Guangzhou",
        "China",
        ["Primary-school campus, monitoring points P1 and P2"],
        2,
        "11 and 17 April; 18 and 30 May; 2, 5 and 12 June 2023",
        "09:00–16:50",
        [2, 5, 15],
        season="April–June",
        count_unit="monitoring points within one 2.6-ha school",
    )
    k = p("V5E54HRQ")
    header(k, "location|time|date|gender|age|height|weight|hometown|residence")
    q(
        k,
        "I.1",
        "Please tick the clothing combination your child are wearing at this moment",
        "B",
        "multi",
        "Sleeveless vest|Short-sleeved T-shirt|Long-sleeved T-shirt|Jacket/Coat|Shorts|Straight trousers (Thin)|Straight trousers (Thick)|Short skirts|Long skirts|Short-sleeved dress|Long-sleeved dress|Socks|Shoes|Boots|Hat",
    )
    q(k, "I.1.other", "If this subject wear other clothes, please specify", "B", "text")
    q(
        k,
        "I.2",
        "Your child’s major activities in the past 20 min",
        "B",
        "single",
        "Playing chase, trampolines, ball sports, etc.|Skateboarding, roller-skating, cycling, etc.|Wandering, singing, playing hide-and-seek, etc.|Standing|Seated|Reclining",
        [1, 2, 3, 4, 5, 6],
    )
    for sub, opts in [
        (
            "Hot",
            "Face turning red|Sweating|Crying and/or shouting|Restless|Temper without reason|Sweaty palms",
        ),
        (
            "Cold",
            "Feeling sudden tiredness|Slow responses|Runny nose|Chill|Cold skin|Inattention|Unwilling to participate in activities|Sneezing",
        ),
    ]:
        q(
            k,
            "II." + sub,
            "Which of the following physical signs do your child have?",
            "H",
            "multi",
            opts,
            sub=sub,
            group="II",
        )
    q(
        k,
        "III.1",
        "Please describe your current thermal sensation",
        "T",
        "ord",
        "Very cold|Cold|Cool|Neutral|Warm|Hot|Very hot",
    )
    q(
        k,
        "III.2",
        "Please describe your thermal comfort level",
        "T",
        "ord",
        "Uncomfortable|Just so so|Comfortable",
    )
    q(
        k,
        "III.3",
        "Please describe your acceptable level for current thermal environment",
        "T",
        "bin",
        "Unacceptable|Acceptable",
    )
    for sub, opts in [
        ("Temperature", "Warmer|No change|Cooler"),
        ("Wind speed", "Higher|No change|Lower"),
        ("Solar radiation", "Stronger|No change|Weaker"),
    ]:
        q(
            k,
            "III.4." + sub,
            "How would you prefer the following meteorological parameters to be?",
            "T" if sub == "Temperature" else "E",
            "ord",
            opts,
            sub=sub,
            group="III.4",
        )
    q(
        k,
        "III.5",
        "In winter, when you feel cold outdoor, without returning indoors, you will:",
        "B",
        "multi",
        "Moving to sunshine|Adding clothes|Exercising|Drinking hot water",
    )
    q(
        k,
        "III.6",
        "In summer, when you feel hot outdoor, without returning indoors, you will:",
        "B",
        "multi",
        "Moving to tree shade|Using umbrella|Putting hat on|Removing clothes|Drinking water",
    )
    study(
        k,
        "Xi’an",
        "China",
        ["Children’s outdoor play spaces in an urban park"],
        None,
        "11–13 January 2020; 7–9 July 2020",
        "Winter 09:00–17:00; summer 09:30–17:30",
        [2, 3, 4],
        season="winter and summer",
        notes="Site names and count require separate study-area table extraction.",
    )
    k = p("CQI7SZB4")
    for label, text, realm, kind, opts in [
        (
            "1",
            "How often do you visit this place?",
            "B",
            "single",
            "Daily|Once every 2–3 days|Once per week|Rarely",
        ),
        (
            "2",
            "Where do you live currently?",
            "P",
            "single",
            "Lower Ngau Tau Kok Estate|Upper Ngau Tau Kok Estate|Others (please specify)",
        ),
        (
            "3",
            "What physical features in this place do you consider attractive?",
            "E",
            "multi",
            "Greenery|Seating|Shading|Temperature|Ventilation|Rain Shelter|Others (please specify)",
        ),
        (
            "4",
            "When do you usually use this place?",
            "B",
            "choice",
            "05:00–08:00|08:00–11:00|11:00–14:00|14:00–18:00|After 18:00",
        ),
        (
            "5",
            "How long do you usually stay at this place?",
            "B",
            "ord",
            ">2 hours|1–2 hours|0.5–1 hour|<30 mins",
        ),
        (
            "6",
            "What do you think of the current thermal environment?",
            "T",
            "ord",
            "Cold|Cool|Just right|Warm|Hot",
        ),
    ]:
        q(k, label, text, realm, kind, opts)
    q(k, "2.other", "Others (please specify)", "P", "text", condition="Other residence")
    q(
        k,
        "3.other",
        "Others (please specify)",
        "E",
        "text",
        condition="Other attractive feature",
    )
    q(
        k,
        "7",
        "Are there other reasons why you choose to use this place? (please write down answers below)",
        "B",
        "text",
    )
    study(
        k,
        "Hong Kong",
        "China",
        [
            "Central Plaza",
            "Entrance Plaza",
            "Bird Watch Terrace, Ngau Tau Kok Housing Estates",
        ],
        3,
        None,
        "08:00–20:00; 13:00–15:00 lunch break excluded",
        [2, 3, 4, 5],
        season="hot weather",
        notes="Two study days reported; exact calendar dates need extraction from the paper figures/methods.",
    )
    k = p("NFQMQDD9")
    header(k, "date|time")
    q(k, "name", "Name", "P", "text")
    q(
        k,
        "sensation",
        "Please describe your current thermal sensation",
        "T",
        "ord",
        "Cold|Cool|Slightly cool|Neutral|Slightly warm|Warm|Hot",
        [-3, -2, -1, 0, 1, 2, 3],
    )
    q(
        k,
        "comfort",
        "Please describe your current thermal comfort",
        "T",
        "ord",
        "Very discomfort|Discomfort|Slightly discomfort|Neutral|Slightly comfort|Comfort|Very comfort",
        [-3, -2, -1, 0, 1, 2, 3],
    )
    q(
        k,
        "location",
        "Please describe your current research location",
        "A",
        "single",
        "Place 1|Place 2|Place 3|Place 4",
        [1, 2, 3, 4],
    )
    q(
        k,
        "activity",
        "Your major activities in past 15 min",
        "B",
        "choice",
        "Seating|Standing|Walking|Jogging|Babysitting|Other",
    )
    q(
        k,
        "clothing",
        "What are you wearing right now? (If there is no corresponding clothing, please note.)",
        "B",
        "multi",
        "Vest|T-shirt (short sleeves)|T-shirt (long sleeves)|T-shirt (sleeveless)|Sweater (short sleeves)|Sweater (long sleeves)|One-piece dress (thin)|One-piece dress (thick)|Jacket or blazer (thin)|Jacket or blazer (thick)|Dress|Sweatpants|Jeans|Informal pants|Knee socks|Stockings|Ankle-length socks|Sandals or flip flops|Boots|Shoes",
    )
    q(
        k,
        "trousers.length",
        "Trousers: Length",
        "B",
        "single",
        "Ankle-length|Knee-length|shorts",
    )
    q(k, "colour", "Overall color", "B", "bin", "Dark|Light")
    q(
        k,
        "clothing.other",
        "If there is no corresponding clothing, please note.",
        "B",
        "text",
        condition="Unlisted clothing",
    )
    study(
        k,
        "Xi’an",
        "China",
        [
            "University campus lakeside area (Location 1)",
            "Shaded path (Location 2)",
            "Sports field (Location 3)",
            "Plaza (Location 4)",
        ],
        4,
        "May–July 2022",
        "09:00–17:00",
        [1, 2, 4],
        season="summer",
    )
