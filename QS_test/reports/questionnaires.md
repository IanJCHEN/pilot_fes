# Pilot questionnaire catalogue

This catalogue renders the curated data. Question numbering, options, printed codes and uncertainty are retained. Header fields and matrix subitems have stable database IDs. Full details are available in the SQLite database and Excel workbook.

## Lau, Kevin Ka-Lun; Choi, Chun Yin (12/2021)

The influence of perceived aesthetic and acoustic quality on outdoor thermal comfort in urban environment

Zotero `DLMGBCJP`. Appendix 1. DOI `10.1016/j.buildenv.2021.108333`.

### header.survey_no

Survey No.

Category `administrative`. Construct `survey_no`. Format `open_text`. Selection `open`.

### header.interviewer

Name of Interviewer

Category `administrative`. Construct `interviewer`. Format `open_text`. Selection `open`.

### header.location

Location

Category `administrative`. Construct `location`. Format `open_text`. Selection `open`.

### header.date

Date

Category `administrative`. Construct `date`. Format `date`. Selection `open`.

### header.time

Start Time

Category `administrative`. Construct `time`. Format `time`. Selection `open`.

### A

Is the interviewee under direct sunlight?

Category `environmental`. Construct `direct_sun_exposure`. Format `binary`. Selection `single`.

- Yes [printed code 1]
- No [printed code 2]

### B

What was the interviewee doing just before the interview?

Category `behavioural`. Construct `prior_activity`. Format `single_choice`. Selection `single`.

- Sitting [printed code 1]
- Standing [printed code 2]
- Walking [printed code 3]
- Exercise [printed code 4]

### 1

Have you done this questionnaire before?

Category `administrative`. Construct `prior_survey_participation`. Format `binary`. Selection `single`.

- Yes [printed code 1]
- No [printed code 2]

### 2

Have you been staying in Hong Kong in the past 6 months?

Category `personal`. Construct `residence_history`. Format `binary`. Selection `single`.

- Yes [printed code 1]
- No [printed code 2]

### 3

In the past 15 minutes, have you been to (or stayed in) indoor spaces with air-conditioning or heating system (including bus, taxi, minibus, etc)?

Category `behavioural`. Construct `recent_conditioned_space_exposure`. Format `binary`. Selection `single`.

- Yes [printed code 1]
- No [printed code 2]

### 4

What were you doing in the past 15 minutes?

Category `behavioural`. Construct `recent_activity`. Format `categorical_choice_unspecified`. Selection `unspecified`.

- Waiting for people or cars [printed code 1]
- Resting [printed code 2]
- Standing [printed code 3]
- Sitting [printed code 4]
- Working [printed code 5]
- Grocery shopping [printed code 6]
- Passing by [printed code 7]
- Doing exercises [printed code 8]
- Others [printed code 9]

### 4.other

Others

Category `behavioural`. Construct `recent_activity_other`. Format `open_text`. Selection `open`.

Applies when Question 4, Others selected.

### 5

How are you feeling now in terms of thermal perception? (Thermal Sensation Vote)

Category `thermal`. Construct `thermal_sensation`. Format `ordinal_scale`. Selection `single`.

- Cold [printed code -3]
- Cool [printed code -2]
- Slightly Cool [printed code -1]
- Neither Cold nor Hot [printed code 0]
- Slightly Warm [printed code +1]
- Warm [printed code +2]
- Hot [printed code +3]

### 6

Do you find this environment...

Category `thermal`. Construct `thermal_comfort`. Format `ordinal_scale`. Selection `single`.

- Comfortable [printed code 0]
- Slight uncomfortable [printed code -1]
- Uncomfortable [printed code -2]
- Very uncomfortable [printed code -3]

Construct is interpreted from the questionnaire's thermal sequence; stem says environment.

### 7

Please state how you would prefer it to be now.

Category `thermal`. Construct `temperature_preference`. Format `ordinal_scale`. Selection `single`.

- Much Cooler [printed code -3]
- Cooler [printed code -2]
- Slightly Cooler [printed code -1]
- Neither Cooler nor Warmer [printed code 0]
- Slightly Warner [printed code +1]
- Warmer [printed code +2]
- Much Warmer [printed code +3]

Positive-one label appears as Slightly Warner in the printed form; preserved without correction.

### 8

On a personal level, this environment is for me...

Category `thermal`. Construct `thermal_acceptability`. Format `binary`. Selection `single`.

- Acceptable rather than unacceptable [printed code 0]
- Unacceptable rather than acceptable [printed code 1]

Thermal construct interpreted from adjacent thermal questions; no numeric harmonization.

### 9

Do you agree that it is aesthetically pleasing (or beautiful) here?

Category `environmental`. Construct `aesthetic_evaluation`. Format `likert_scale`. Selection `single`.

- Strongly Disagree [printed code -2]
- Disagree [printed code -1]
- Neutral [printed code 0]
- Agree [printed code +1]
- Strongly Agree [printed code +2]

### 10

Do you agree that it is quiet/calm here?

Category `environmental`. Construct `acoustic_evaluation`. Format `likert_scale`. Selection `single`.

- Strongly Disagree [printed code -2]
- Disagree [printed code -1]
- Neutral [printed code 0]
- Agree [printed code +1]
- Strongly Agree [printed code +2]

### 11

Age of the interviewee

Category `personal`. Construct `age`. Format `open_numeric`. Selection `open`.

### 12

Sex of the interviewee

Category `personal`. Construct `sex`. Format `single_choice`. Selection `single`.

- Male [printed code 1]
- Female [printed code 2]
- Preferred not to be revealed [printed code 3]

### 13_14.height

Height and weight of the interviewee — Height (printed blank 19)

Category `personal`. Construct `height`. Format `open_numeric`. Selection `open`.

### 13_14.weight

Height and weight of the interviewee — Weight (printed blank 20)

Category `personal`. Construct `weight`. Format `open_numeric`. Selection `open`.

## Ma, Xiaoyan; Tian, Yu; Du, Meng; Hong, Bo; Lin, Borong (05/2021)

How to design comfortable open spaces for the elderly? Implications of their thermal perceptions in an urban park

Zotero `XD6VK9K3`. Figure 4. DOI `10.1016/j.scitotenv.2021.144985`.

### header.location

Location

Category `administrative`. Construct `survey_location`. Format `open_text`. Selection `open`.

### header.time

Time

Category `administrative`. Construct `survey_time`. Format `time`. Selection `open`.

### header.residence

Length of time living locally

Category `personal`. Construct `residence_duration`. Format `open_text`. Selection `open`.

### header.hometown

Hometown

Category `personal`. Construct `hometown`. Format `open_text`. Selection `open`.

### header.sex

Biological sex

Category `personal`. Construct `sex`. Format `binary`. Selection `single`.

- Male
- Female

### header.age

Age

Category `personal`. Construct `age`. Format `open_numeric`. Selection `open`.

### header.height

Height

Category `personal`. Construct `height`. Format `open_numeric`. Selection `open`.

### header.weight

Weight

Category `personal`. Construct `weight`. Format `open_numeric`. Selection `open`.

### 1

Please tick the clothing combination you are wearing at this moment:

Category `behavioural`. Construct `clothing`. Format `multiple_choice`. Selection `multiple`.

- Sleeveless Vest (Upper Body)
- Short-sleeve T-shirt (Upper Body)
- Long-sleeve T-shirt (Upper Body)
- Jacket/Coat (Upper Body)
- Shorts (Lower Body)
- Straight trousers(thin) (Lower Body)
- Short skirts (Lower Body)
- Long skirts (Lower Body)
- Short-sleeve dress (Dress)
- Long-sleeve dress (Dress)
- Socks (Feet)
- Shoes (Feet)
- Boots (Feet)
- Hat (Others)

### 1.other

If you wear other clothes, please specify:

Category `behavioural`. Construct `clothing_other`. Format `open_text`. Selection `open`.

Applies when Other clothing present.

### 2

Your major activities in the past 20 min:

Category `behavioural`. Construct `recent_activity`. Format `categorical_choice_unspecified`. Selection `unspecified`.

- Jogging, fast running, ball sports, etc. [printed code 1]
- Square dancing, brisk walking, using fitness equipment, cycling, etc. [printed code 2]
- Walking, tai chi, dancing, fishing, singing, etc. [printed code 3]
- Standing [printed code 4]
- Siting [printed code 5]

### 3

Please describe your current thermal sensation:

Category `thermal`. Construct `thermal_sensation`. Format `graphic_rating_scale`. Selection `single`.

- Cold [printed code -3]
- Cool [printed code -2]
- Slightly cool [printed code -1]
- Neutral [printed code 0]
- Slightly warm [printed code 1]
- Warm [printed code 2]
- Hot [printed code 3]

Line with minor ticks and a marked example; permitted score increment unstated.

### 4

Please describe your thermal comfort level:

Category `thermal`. Construct `thermal_comfort`. Format `graphic_rating_scale`. Selection `single`.

- Discomfort [printed code -1]
- Neutral [printed code 0]
- Comfort [printed code 1]

Line with intermediate ticks and a marked example; discrete three-point scoring unconfirmed.

### 5.temperature_preference

How would you prefer the following meteorological parameters to be? — Air Temperature

Category `thermal`. Construct `temperature_preference`. Format `ordinal_scale`. Selection `single`.

- Warmer
- No change
- Cooler

### 5.humidity_preference

How would you prefer the following meteorological parameters to be? — Relative Humidity

Category `environmental`. Construct `humidity_preference`. Format `ordinal_scale`. Selection `single`.

- More humid
- No change
- Less humid

### 5.wind_preference

How would you prefer the following meteorological parameters to be? — Wind Speed

Category `environmental`. Construct `wind_preference`. Format `ordinal_scale`. Selection `single`.

- More air movement
- No change
- Less air movement

### 5.solar_preference

How would you prefer the following meteorological parameters to be? — Solar Radiation

Category `environmental`. Construct `solar_preference`. Format `ordinal_scale`. Selection `single`.

- More sun
- No change
- More shade

### 6

Please describe your acceptable level for current thermal environment:

Category `thermal`. Construct `thermal_acceptability`. Format `binary`. Selection `single`.

- Unacceptable
- Acceptable

### 7

How do you feel satisfied with the current space?

Category `environmental`. Construct `space_satisfaction`. Format `graphic_rating_scale`. Selection `single`.

- Dissatisfied [printed code -1]
- Moderate [printed code 0]
- Satisfied [printed code 1]

Line with intermediate ticks and a marked example; discrete three-point scoring unconfirmed.

### 8.cold

In the current season, when you feel cold/hot outdoors, without returning indoors, you will: — Cold

Category `behavioural`. Construct `thermal_adaptive_actions`. Format `multiple_choice`. Selection `multiple`.

- Moving to sunshine
- Adding clothing
- Taking exercise
- Drinking hot water

Applies when When feeling cold outdoors in current season.

### 8.hot

In the current season, when you feel cold/hot outdoors, without returning indoors, you will: — Hot

Category `behavioural`. Construct `thermal_adaptive_actions`. Format `multiple_choice`. Selection `multiple`.

- Moving to tree shade
- Moving to building shade
- Removing clothing
- Opening an umbrella
- Wearing hat
- Drinking water

Applies when When feeling hot outdoors in current season.

### 9

Do you suffering from one or more of the following diseases:

Category `personal`. Construct `health_conditions`. Format `multiple_choice`. Selection `multiple`.

- Diabetes [printed code 1]
- Cardiovascular diseases (hypertension, hyperlipidemia, coronary heart disease, heart disease, etc.) [printed code 2]
- Respiratory diseases (asthma, cough, bronchitis, breathing difficulties, etc.) [printed code 3]

No None option is printed; no additional response alternative introduced.

## Xue, Jiao; Hu, Xiao; Sani, Shu Nuke; Wu, Yuanyuan; Li, Xinyu; Chai, Liang; Lai, Dayi (2020-11-09)

Outdoor Thermal Comfort at a University Campus: Studies from Personal and Long-Term Thermal History Perspectives

Zotero `NTXF2JYZ`. Figure 2. DOI `10.3390/su12219284`.

### header.date

Date

Category `administrative`. Construct `survey_date`. Format `date`. Selection `open`.

### header.time

Time

Category `administrative`. Construct `survey_time`. Format `time`. Selection `open`.

### header.location

Location

Category `administrative`. Construct `survey_location`. Format `open_text`. Selection `open`.

### header.gender

Gender

Category `personal`. Construct `gender`. Format `binary`. Selection `single`.

- Male
- Female

### header.age

Age

Category `personal`. Construct `age`. Format `open_numeric`. Selection `open`.

### hometown

Your hometown (City, Country):

Category `personal`. Construct `hometown`. Format `open_text`. Selection `open`.

### residence

How long have you lived in Shanghai?

Category `personal`. Construct `residence_duration`. Format `ordinal_scale`. Selection `single`.

- Less than 1 year [printed code A]
- 1-3 years [printed code B]
- 3-7 years [printed code C]
- More than 7 years [printed code D]

Printed bins share the boundary value 3; preserve bin text.

### activity

Your current activity:

Category `behavioural`. Construct `current_activity`. Format `categorical_choice_unspecified`. Selection `unspecified`.

- Exercising (Light) [printed code A]
- Exercising (Medium) [printed code B]
- Exercising (Heavy) [printed code C]
- Chatting (Standing) [printed code D]
- Chatting (Seated) [printed code E]
- Strolling [printed code F]
- Resting [printed code G]
- Attending Children [printed code H]

### clothing

What are you wearing right now?

Category `behavioural`. Construct `clothing`. Format `multiple_choice`. Selection `multiple`.

- T-Shirt (Short sleeves) [printed code A]
- T-Shirt (Long sleeves) [printed code B]
- Shorts OR short skirt [printed code C]
- Long Pants OR long skirt [printed code D]
- Vest [printed code E]
- Sport Skirt [printed code F]
- Jacket [printed code G]

### clothing.other

If you are wearing other clothing, please indicate:

Category `behavioural`. Construct `clothing_other`. Format `open_text`. Selection `open`.

Applies when Other clothing worn.

### thermal_sensation

Please describe your current thermal sensation:

Category `thermal`. Construct `thermal_sensation`. Format `ordinal_scale`. Selection `single`.

- Cold
- Cool
- Slightly Cool
- Neutral
- Slightly Warm
- Warm
- Hot

Seven verbal cells; numeric codes are absent in the displayed form.

### perception.wind_sensation

How do you perceive the following meteorological parameters at this moment? — Wind Speed

Category `environmental`. Construct `wind_sensation`. Format `ordinal_scale`. Selection `single`.

- Very weak
- Weak
- Slightly weak
- Neutral
- Slightly strong
- Strong
- Very strong

### perception.humidity_sensation

How do you perceive the following meteorological parameters at this moment? — Humidity

Category `environmental`. Construct `humidity_sensation`. Format `ordinal_scale`. Selection `single`.

- Very dry
- Weak
- Slightly dry
- Neutral
- Slightly damp
- Damp
- Very damp

Humidity second cell prints Weak; retained as a source anomaly.

### perception.solar_sensation

How do you perceive the following meteorological parameters at this moment? — Solar Radiation

Category `environmental`. Construct `solar_sensation`. Format `ordinal_scale`. Selection `single`.

- Very weak
- Weak
- Slightly weak
- Neutral
- Slightly strong
- Strong
- Very strong

### preferences.temperature_preference

What are your preferences in regard to the following meteorological parameters: — Temperature

Category `thermal`. Construct `temperature_preference`. Format `ordinal_scale`. Selection `single`.

- Higher
- Unchanged
- Lower

### preferences.wind_preference

What are your preferences in regard to the following meteorological parameters: — Wind Speed

Category `environmental`. Construct `wind_preference`. Format `ordinal_scale`. Selection `single`.

- Stronger
- Unchanged
- Weaker

### preferences.humidity_preference

What are your preferences in regard to the following meteorological parameters: — Humidity

Category `environmental`. Construct `humidity_preference`. Format `ordinal_scale`. Selection `single`.

- Damper
- Unchanged
- Drier

### preferences.solar_preference

What are your preferences in regard to the following meteorological parameters: — Solar Radiation

Category `environmental`. Construct `solar_preference`. Format `ordinal_scale`. Selection `single`.

- Stronger
- Unchanged
- Weaker

### comfort

Please describe your overall comfort level:

Category `thermal`. Construct `thermal_comfort`. Format `ordinal_scale`. Selection `single`.

- Intolerable
- Very uncomfortable
- Uncomfortable
- Slightly uncomfortable
- Comfortable

Thermal domain inferred from instrument context; source says overall comfort.

## Xiong, Jie; Cheng, Bin; Zhang, Jian; Liu, Yisha; Tan, Xinyu; Shi, Manjiang; He, Xumei; Guo, Jierui (10/2023)

A study of waterside microenvironmental factors and their effects on summer outdoor thermal comfort in a Cfa-climate campus

Zotero `BFVKR4WF`. Table 3. DOI `10.1016/j.jtherbio.2023.103700`.

### unnumbered.sensation

How do you currently feel thermally?

Category `thermal`. Construct `thermal_sensation`. Format `graphic_rating_scale`. Selection `single`.

- Cold [printed code -3]
- Cool [printed code -2]
- Slightly cool [printed code -1]
- Neutral [printed code 0]
- Slightly warm [printed code 1]
- Warm [printed code 2]
- Hot [printed code 3]

Continuous-looking line with intermediate ticks; permitted scoring increment unstated.

### 1

What is your current thermal feeling?

Category `thermal`. Construct `thermal_comfort`. Format `graphic_rating_scale`. Selection `single`.

- Comfortable [printed code 0]
- Just acceptable [printed code 1]
- Slightly uncomfortable [printed code 2]
- Uncomfortable [printed code 3]

Line with minor ticks between four labeled anchors; discrete scoring unconfirmed.

### 2

What are you wearing currently?

Category `behavioural`. Construct `clothing_ensemble`. Format `single_choice`. Selection `single`.

- Short trousers and short (T-)shirt/skirt [printed code 0.3]
- Long trousers and short (T-)shirt [printed code 0.5]
- Long trousers and thin coat [printed code 0.8]
- Long trousers and thick coat [printed code 1.0]

Option numbers are printed clothing-insulation values in clo, not category ranks.

### 3

Please tell your gender.

Category `personal`. Construct `gender`. Format `binary`. Selection `single`.

- M
- F

### 4.weight

Please tell your body conditions and age — Weight

Category `personal`. Construct `weight`. Format `open_numeric`. Selection `open`.

No measurement unit printed in Table 3.

### 4.height

Please tell your body conditions and age — Height

Category `personal`. Construct `height`. Format `open_numeric`. Selection `open`.

No measurement unit printed in Table 3.

### 4.age

Please tell your body conditions and age — age

Category `personal`. Construct `age`. Format `open_numeric`. Selection `open`.

No measurement unit printed in Table 3.

### 5

What was your activity condition 10 m ago?

Category `behavioural`. Construct `prior_activity`. Format `single_choice`. Selection `single`.

- Steady sitting [printed code 1.0]
- Steady standing [printed code 1.4]
- Slightly walking [printed code 2.2]
- Fast walking [printed code 3.0]
- Running / Strong sports [printed code 8.0]

Numeric activity values printed without a unit; source m is retained instead of expanding it.

### 6

What change would you like to have in the campus to improve your thermal feeling?

Category `environmental`. Construct `landscape_modification_preference`. Format `categorical_choice_unspecified`. Selection `unspecified`.

- More tree canopies
- More artificial canopies
- More non-canopying plants
- More water surfaces

### 7

What is your current location?

Category `administrative`. Construct `survey_location`. Format `single_choice`. Selection `single`.

- A1
- B1
- C1
- A2
- B2
- C2
- A3
- B3
- C3
- A4
- B4
- C4
- A5
- B5
- C5
- A6
- B6
- C6

Six printed triplets expanded into 18 site identifiers, preserving within-triplet order.

### 8.time

What is current time? — time blanks

Category `administrative`. Construct `survey_time`. Format `time`. Selection `open`.

### 8.date

What is current time? — dd mm yyyy

Category `administrative`. Construct `survey_date`. Format `date`. Selection `open`.

## Wang, Wenqing; Li, Yanhan; Li, Liang; Wang, Ruosang; Wang, Yiqi (12/2023)

Study on thermal comfort of elderly in community parks: An exploration from the perspectives of different activities and ages

Zotero `WJIG5IUR`. Supplement Appendix I, parts 1–3. DOI `10.1016/j.buildenv.2023.111001`.

### part1.date

Date:

Category `administrative`. Construct `survey_date`. Format `date`. Selection `open`.

### part1.time

Time:

Category `administrative`. Construct `survey_time`. Format `time`. Selection `open`.

### part1.height

Height(cm):

Category `personal`. Construct `height`. Format `open_numeric`. Selection `open`.

### part1.weight

Weight(kg):

Category `personal`. Construct `weight`. Format `open_numeric`. Selection `open`.

### part1.gender

Gender:

Category `personal`. Construct `gender`. Format `binary`. Selection `single`.

- Male
- Female

### part1.age

Age:

Category `personal`. Construct `age`. Format `ordinal_scale`. Selection `single`.

- 60-69
- 70-79
- ≥80

### part1.location

The current point you are in:

Category `administrative`. Construct `survey_location`. Format `single_choice`. Selection `single`.

- S1
- S2
- L3
- L4
- M5
- I6

### part1.clothing

The clothing you are wearing at this moment:

Category `behavioural`. Construct `clothing_adequacy`. Format `ordinal_scale`. Selection `single`.

- Appropriate attire
- slightly thicker clothing
- slightly thinner clothing

Three ordered adequacy categories; printed order preserved with midpoint first.

### part1.activity

What is your activity for the past 15 minutes?

Category `behavioural`. Construct `prior_activity`. Format `single_choice`. Selection `single`.

- Static activity
- Low intensity activity
- Moderate intensity activity
- Intense activity

### part2.sensation

What is your current thermal sensation?

Category `thermal`. Construct `thermal_sensation`. Format `ordinal_scale`. Selection `single`.

- Very hot [printed code 4]
- Hot [printed code 3]
- Warm [printed code 2]
- Slightly warm [printed code 1]
- Neutral [printed code 0]
- Slightly cool [printed code -1]
- Cool [printed code -2]
- Cold [printed code 3]
- Very cold [printed code -4]

Cold is printed (3), duplicating Hot(3). Source code is preserved and explicitly flagged.

### part2.comfort

What is your current thermal comfort?

Category `thermal`. Construct `thermal_comfort`. Format `ordinal_scale`. Selection `single`.

- Comfortable [printed code 0]
- Slightly comfortable [printed code 1]
- Slightly uncomfortable [printed code 2]
- Uncomfortable [printed code 3]

### part2.acceptability

What is your acceptable level for the current thermal environment?

Category `thermal`. Construct `thermal_acceptability`. Format `ordinal_scale`. Selection `single`.

- Absolutely acceptable [printed code 1]
- Acceptable [printed code 0.01]
- Unacceptable [printed code -0.01]
- Absolutely unacceptable [printed code -1]

### part2.wind_acceptability

How would you rate the various aspects of the thermal environment you are in at this time? — Wind speed

Category `environmental`. Construct `wind_acceptability`. Format `ordinal_scale`. Selection `single`.

- Absolutely acceptable [printed code 1]
- Acceptable [printed code 0.01]
- Unacceptable [printed code -0.01]
- Absolutely unacceptable [printed code -1]

### part2.solar_acceptability

How would you rate the various aspects of the thermal environment you are in at this time? — Solar radiation

Category `environmental`. Construct `solar_acceptability`. Format `ordinal_scale`. Selection `single`.

- Absolutely acceptable [printed code 1]
- Acceptable [printed code 0.01]
- Unacceptable [printed code -0.01]
- Absolutely unacceptable [printed code -1]

### part2.temperature_acceptability

How would you rate the various aspects of the thermal environment you are in at this time? — Air temperature

Category `thermal`. Construct `temperature_acceptability`. Format `ordinal_scale`. Selection `single`.

- Absolutely acceptable [printed code 1]
- Acceptable [printed code 0.01]
- Unacceptable [printed code -0.01]
- Absolutely unacceptable [printed code -1]

### part2.humidity_acceptability

How would you rate the various aspects of the thermal environment you are in at this time? — Humidity

Category `environmental`. Construct `humidity_acceptability`. Format `ordinal_scale`. Selection `single`.

- Absolutely acceptable [printed code 1]
- Acceptable [printed code 0.01]
- Unacceptable [printed code -0.01]
- Absolutely unacceptable [printed code -1]

### part2.temperature_preference

What is your preference for current meteorological parameters? — Air temperature

Category `thermal`. Construct `temperature_preference`. Format `ordinal_scale`. Selection `single`.

- Warmer [printed code 1]
- No change [printed code 0]
- Cooler [printed code -1]

### part2.humidity_preference

What is your preference for current meteorological parameters? — Relative humidity

Category `environmental`. Construct `humidity_preference`. Format `ordinal_scale`. Selection `single`.

- Wetter [printed code 1]
- No change [printed code 0]
- Drier [printed code -1]

### part2.wind_preference

What is your preference for current meteorological parameters? — Wind speed

Category `environmental`. Construct `wind_preference`. Format `ordinal_scale`. Selection `single`.

- Higher [printed code 1]
- No change [printed code 0]
- Lower [printed code -1]

### part2.solar_preference

What is your preference for current meteorological parameters? — Solar radiation

Category `environmental`. Construct `solar_preference`. Format `ordinal_scale`. Selection `single`.

- Stronger [printed code 1]
- No change [printed code 0]
- Weaker [printed code -1]

### part3.facilities

What is your evaluation of the facilities in the current environment?

Category `environmental`. Construct `facilities_evaluation`. Format `likert_scale`. Selection `single`.

- Excellent
- Good
- Average
- Poor

### part3.landscape

What is your evaluation of the landscape in the current environment?

Category `environmental`. Construct `landscape_evaluation`. Format `likert_scale`. Selection `single`.

- Excellent
- Good
- Average
- Poor
