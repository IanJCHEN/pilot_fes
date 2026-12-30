# Database structure and field dictionary

Schema version 2.0.0. The root unit is one Zotero paper key. Paper records link to instruments and atomic response fields. Each field links to ordered alternatives and source evidence. Study context, sites, campaigns, time schedules and field-level provenance are linked children.

## Interpretation

- `text_transcribed` and `label_transcribed` contain recovered or normalized wording. Consult the adjacent provenance and review fields.
- `scale_points` applies to discrete ordinal/Likert scales with recovered positions. Graphic scales retain anchors and separate scale min/max/resolution fields when available.
- `source_code` is text and permits duplicate codes. Option identity uses `option_id` and order.
- `site_count` requires `site_count_unit`. A site description can summarize several places or points.
- `calendar_start` and `calendar_end` preserve `calendar_precision` as day, month or year. Bounds span reported sampling, including intervening unobserved days.
- `fieldwork_dates_as_reported` and `daily_time_windows_as_reported` retain source-summary precision and conditional schedules.
- `study_field_provenance.status` identifies unresolved values and populated values awaiting independent verification.
- `options_status` values identify open fields, assistant-transcribed options, unresolved alternatives and partial displays.
- `label_origin` distinguishes source transcription, native text, visual descriptions and unlabelled numeric positions.
- `evidence_scope` identifies explicit-page references, appendix pages, instrument sources or candidate instrument pages. Candidate references require checking the full form.
- SQL null means missing or unresolved. JSON null preserves this value. CSV empty cells collapse null and empty string, so use SQLite/JSON when the distinction matters.

## Categories

- `thermal` — Thermal sensation, comfort, acceptability and temperature preferences or evaluations.
- `environmental` — Perception, preference, evaluation or observation of environmental attributes other than air temperature or overall thermal state, including wind, humidity, solar radiation, aesthetics, acoustics, facilities and landscape.
- `personal` — Respondent demographics, anthropometry, residence history, hometown and health characteristics.
- `behavioural` — Clothing, activities, travel, prior exposures and intended adaptive actions.
- `health` — Illness or medical-condition checklist, used as a secondary category alongside personal.
- `administrative` — Survey date/time/location, interviewer identity, identifiers, eligibility and survey control.
- `psychological` — Mood, emotion, restoration, cognitive state and affect.
- `social` — Companionship and interpersonal context.

Overall thermal state, temperature sensation, acceptability and comfort are thermal. Perception and preference for wind, humidity, sunlight and other environmental components are environmental. Clothing, transport, activities and adaptive actions are behavioural. Health, psychological, social and administrative fields have separate categories. Mixed questions use the primary classification plus secondary links where transcribed.

## Tables and columns

### `categories`

| Column | SQLite type | Required | Primary-key position |
| --- | --- | --- | --- |
| `category_id` | TEXT | False | 1 |
| `definition` | TEXT | True |  |

### `evidence`

| Column | SQLite type | Required | Primary-key position |
| --- | --- | --- | --- |
| `evidence_id` | TEXT | False | 1 |
| `paper_id` | TEXT | True |  |
| `attachment_key` | TEXT | True |  |
| `format` | TEXT | True |  |
| `pdf_page` | INTEGER | False |  |
| `image_path` | TEXT | False |  |
| `image_sha256` | TEXT | False |  |
| `native_text_path` | TEXT | False |  |
| `word_blocks_path` | TEXT | False |  |
| `ocr_psm6_path` | TEXT | False |  |
| `ocr_psm11_path` | TEXT | False |  |

### `fieldwork_campaigns`

| Column | SQLite type | Required | Primary-key position |
| --- | --- | --- | --- |
| `campaign_id` | TEXT | False | 1 |
| `paper_id` | TEXT | True |  |
| `activity` | TEXT | True |  |
| `dates_as_reported` | TEXT | False |  |
| `calendar_start` | TEXT | False |  |
| `calendar_end` | TEXT | False |  |
| `calendar_precision` | TEXT | True |  |
| `boundary_semantics` | TEXT | True |  |
| `source_attachment_key` | TEXT | False |  |
| `evidence_pages_json` | TEXT | False |  |
| `review_status` | TEXT | True |  |
| `notes` | TEXT | False |  |

### `instruments`

| Column | SQLite type | Required | Primary-key position |
| --- | --- | --- | --- |
| `instrument_id` | TEXT | False | 1 |
| `paper_id` | TEXT | True |  |
| `name` | TEXT | True |  |
| `source_locator` | TEXT | False |  |

### `metadata`

| Column | SQLite type | Required | Primary-key position |
| --- | --- | --- | --- |
| `key` | TEXT | False | 1 |
| `value` | TEXT | True |  |

### `papers`

| Column | SQLite type | Required | Primary-key position |
| --- | --- | --- | --- |
| `paper_id` | TEXT | False | 1 |
| `title` | TEXT | True |  |
| `authors` | TEXT | False |  |
| `publication_date` | TEXT | False |  |
| `doi` | TEXT | False |  |
| `journal` | TEXT | False |  |
| `questionnaire_locator` | TEXT | False |  |
| `extraction_status` | TEXT | True |  |
| `notes` | TEXT | False |  |

### `quality_issues`

| Column | SQLite type | Required | Primary-key position |
| --- | --- | --- | --- |
| `issue_id` | TEXT | False | 1 |
| `paper_id` | TEXT | True |  |
| `question_id` | TEXT | False |  |
| `issue_type` | TEXT | True |  |
| `detail` | TEXT | True |  |
| `status` | TEXT | True |  |

### `question_categories`

| Column | SQLite type | Required | Primary-key position |
| --- | --- | --- | --- |
| `question_id` | TEXT | True | 1 |
| `category_id` | TEXT | True | 2 |
| `role` | TEXT | True |  |

### `questions`

| Column | SQLite type | Required | Primary-key position |
| --- | --- | --- | --- |
| `question_id` | TEXT | False | 1 |
| `paper_id` | TEXT | True |  |
| `instrument_id` | TEXT | True |  |
| `item_order` | INTEGER | True |  |
| `source_label` | TEXT | False |  |
| `text_transcribed` | TEXT | True |  |
| `wording_status` | TEXT | True |  |
| `subitem_label` | TEXT | False |  |
| `group_label` | TEXT | False |  |
| `primary_category` | TEXT | True |  |
| `response_type` | TEXT | True |  |
| `response_cardinality` | TEXT | True |  |
| `cardinality_basis` | TEXT | False |  |
| `scale_points` | INTEGER | False |  |
| `scale_min` | REAL | False |  |
| `scale_max` | REAL | False |  |
| `scale_resolution` | REAL | False |  |
| `unit` | TEXT | False |  |
| `conditional_on` | TEXT | False |  |
| `instructions` | TEXT | False |  |
| `collection_method` | TEXT | False |  |
| `time_reference` | TEXT | False |  |
| `word_blocks_json` | TEXT | False |  |
| `source_region_json` | TEXT | False |  |
| `evidence_id` | TEXT | True |  |
| `evidence_scope` | TEXT | True |  |
| `options_status` | TEXT | True |  |
| `review_status` | TEXT | True |  |
| `notes` | TEXT | False |  |

### `response_options`

| Column | SQLite type | Required | Primary-key position |
| --- | --- | --- | --- |
| `option_id` | TEXT | False | 1 |
| `question_id` | TEXT | True |  |
| `option_order` | INTEGER | True |  |
| `label_transcribed` | TEXT | False |  |
| `source_code` | TEXT | False |  |
| `label_origin` | TEXT | True |  |
| `description` | TEXT | False |  |

### `source_documents`

| Column | SQLite type | Required | Primary-key position |
| --- | --- | --- | --- |
| `attachment_key` | TEXT | False | 1 |
| `paper_id` | TEXT | True |  |
| `title` | TEXT | False |  |
| `format` | TEXT | True |  |
| `original_path` | TEXT | True |  |
| `original_sha256` | TEXT | True |  |
| `fulltext_path` | TEXT | True |  |
| `fulltext_sha256` | TEXT | True |  |
| `page_count` | INTEGER | False |  |

### `study_context`

| Column | SQLite type | Required | Primary-key position |
| --- | --- | --- | --- |
| `paper_id` | TEXT | False | 1 |
| `cities` | TEXT | False |  |
| `countries` | TEXT | False |  |
| `site_count` | INTEGER | False |  |
| `site_count_unit` | TEXT | False |  |
| `fieldwork_dates_as_reported` | TEXT | False |  |
| `daily_time_windows_as_reported` | TEXT | False |  |
| `seasons` | TEXT | False |  |
| `study_design` | TEXT | False |  |
| `source_attachment_key` | TEXT | False |  |
| `evidence_pages_json` | TEXT | False |  |
| `review_status` | TEXT | True |  |
| `notes` | TEXT | False |  |

### `study_field_provenance`

| Column | SQLite type | Required | Primary-key position |
| --- | --- | --- | --- |
| `provenance_id` | TEXT | False | 1 |
| `paper_id` | TEXT | True |  |
| `field_name` | TEXT | True |  |
| `value_json` | TEXT | False |  |
| `status` | TEXT | True |  |
| `source_attachment_key` | TEXT | False |  |
| `evidence_pages_json` | TEXT | False |  |
| `transformation` | TEXT | False |  |

### `study_sites`

| Column | SQLite type | Required | Primary-key position |
| --- | --- | --- | --- |
| `site_record_id` | TEXT | False | 1 |
| `paper_id` | TEXT | True |  |
| `site_order` | INTEGER | True |  |
| `description` | TEXT | True |  |
| `record_granularity` | TEXT | True |  |
| `source_attachment_key` | TEXT | False |  |
| `evidence_pages_json` | TEXT | False |  |
| `review_status` | TEXT | True |  |

### `survey_time_windows`

| Column | SQLite type | Required | Primary-key position |
| --- | --- | --- | --- |
| `window_id` | TEXT | False | 1 |
| `campaign_id` | TEXT | True |  |
| `paper_id` | TEXT | True |  |
| `daily_window_as_reported` | TEXT | False |  |
| `start_local` | TEXT | False |  |
| `end_local` | TEXT | False |  |
| `schedule_status` | TEXT | True |  |
| `timezone` | TEXT | False |  |
| `notes` | TEXT | False |  |

## Convenience views

`paper_overview` joins bibliography and study context with instrument, question and unresolved-field counts. `questionnaire_items` joins fields with paper titles and instrument names.

## Example queries

```sql
SELECT paper_id, title, cities, site_count, site_count_unit,
       fieldwork_dates_as_reported, daily_time_windows_as_reported
FROM paper_overview;

SELECT q.paper_id, q.source_label, q.text_transcribed, q.response_type,
       q.scale_points, o.option_order, o.label_transcribed, o.source_code
FROM questions q LEFT JOIN response_options o USING (question_id)
WHERE q.primary_category = 'thermal'
ORDER BY q.paper_id, q.item_order, o.option_order;
```
