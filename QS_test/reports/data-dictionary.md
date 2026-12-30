# Data dictionary and coding rules

## Paper-level entry

`papers.paper_id` is the Zotero item key. Each paper appears once. `instruments` can hold multiple questionnaire versions. The five-paper JSON export uses one top-level paper object with nested instrument, question and option records.

## Question fields

| Field | Meaning |
|---|---|
| question_id | Stable paper key plus literal source label or descriptive subitem suffix |
| item_order | Display order including header fields, compound fields and matrix rows |
| text_verbatim | Printed stem, lightly normalized for Unicode/spacing |
| subitem_label | Matrix row or compound field label combined with its shared stem |
| wording_origin | verbatim, shared_stem_subitem or field_label |
| construct | Searchable interpretation of the measured attribute |
| response_type | Codebook response format |
| response_cardinality | single, multiple, unspecified or open |
| cardinality_basis | Printed instruction or stated interpretation supporting cardinality |
| scale_points | Number of discrete alternatives for an ordinal/Likert-type scale; null for unresolved graphic lines |
| scale_min / scale_max | Explicit numeric range when printed |
| scale_resolution | Notes about line ticks and unconfirmed scoring increments |
| unit | Printed unit only; null when absent |
| collection_method | Respondent, interviewer entry or interviewer observation |
| time_reference | Current, previous exposure/activity period or other printed timeframe |
| conditional_on / instructions | Branch conditions, termination rules and answer instructions |
| evidence_id | Source attachment/page or Word block evidence |
| source_region_json | Instrument-region x0, y0, x1, y1 in PDF points, top-left origin |
| word_blocks_json | One-based Word body-block identifiers for stem and options |
| review_status | source_checked_by_assistant; independent human review is pending |
| notes | Ambiguities, inferred construct and source anomalies |

## Response option fields

| Field | Meaning |
|---|---|
| option_order | Printed display order within a question; database indexing only |
| label_verbatim | Printed option text or labeled graphic-scale anchor |
| source_code | Literal printed letter or number preserved as text |
| numeric_code | Numeric parse of a printed numeric code; null for letter/unprinted codes |
| code_status | printed or not_printed |
| option_group | Printed checklist subgroup such as Upper Body or Feet |
| is_anchor | One for a label on a graphic line, zero for discrete alternatives |
| requires_text | One for an Other choice with a linked open response |

Numeric codes may be category identifiers, clothing insulation, apparent activity values or flawed source numbers. Their presence alone establishes no interval or ratio interpretation. Source letters and numbers remain distinct from option-order indexes. Graphic anchors describe available labels while a respondent may mark between anchors.

## Categories

- **thermal** Thermal sensation, comfort, acceptability and temperature preferences or evaluations.
- **environmental** Perception, preference, evaluation or observation of environmental attributes other than air temperature or overall thermal state, including wind, humidity, solar radiation, aesthetics, acoustics, facilities and landscape.
- **personal** Respondent demographics, anthropometry, residence history, hometown and health characteristics.
- **behavioural** Clothing, activities, travel, prior exposures and intended adaptive actions.
- **health** Illness or medical-condition checklist, used as a secondary category alongside personal.
- **administrative** Survey date/time/location, interviewer identity, identifiers, eligibility and survey control.

## Response types

- **binary** Two mutually exclusive response alternatives, including non-yes/no alternatives.
- **single_choice** Nominal or grouped numeric alternatives with one intended selection.
- **multiple_choice** Checklist supporting concurrent responses. Explicit instruction or semantic inference is recorded.
- **categorical_choice_unspecified** Closed alternatives whose permitted number of selections is unstated.
- **ordinal_scale** Ordered verbal categories or bins. Scale points count the discrete alternatives.
- **likert_scale** Agreement/disagreement or evaluative Likert-type categories. The construct distinguishes attitude from sensation.
- **graphic_rating_scale** Line with anchors and intermediate tick marks. Anchors are stored as options and scale_points is null when discrete scoring is unconfirmed.
- **open_text** Free text, including fill-in fields and conditional Other answers.
- **open_numeric** Unbounded numeric entry. Source units are stored only when printed.
- **date** Survey date entry with the printed format recorded.
- **time** Survey time entry with the printed format recorded.

## Typical queries

```sql
SELECT zotero_key, title, question_count, option_count FROM paper_entries;

SELECT zotero_key, source_label, text_verbatim, response_type, scale_points
FROM question_catalog WHERE primary_category = 'thermal';

SELECT q.question_id, q.text_verbatim, q.subitem_label, o.option_order,
       o.label_verbatim, o.source_code, o.numeric_code
FROM questions q JOIN response_options o USING (question_id)
WHERE q.question_id = 'WJIG5IUR-part2.sensation'
ORDER BY o.option_order;
```
