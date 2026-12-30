# Full-set questionnaire database

All 66 papers in Zotero collection `7_1_1_QS_ai` have an extracted entry with study context. The current assistant draft contains 1,458 atomic fields and 5,398 options across 71 instrument records.

- Open [the Excel workbook](exports/questionnaires.xlsx) for the paper overview and linked tables.
- Query [the SQLite database](database/questionnaires.sqlite) or read [nested paper JSON](exports/questionnaires.json).
- Read [the workflow report and diagnosis](reports/workflow-report.md), [data dictionary](reports/data-dictionary.md) and [complete questionnaire catalogue](reports/questionnaire-catalogue.md).
- Check [incomplete response items](exports/response_review_queue.csv), [study-context gaps](exports/study_context_review_queue.csv) and [validation results](logs/build-validation.json).
- Follow [the script index](scripts/script-index.md) to rerun the process. Source images, OCR and logs are included.

The extraction uses OCR/XML-assisted source-specific assistant transcription. Wording and study metadata await independent verification. 13 response fields have incomplete alternatives or unresolved formats. Absolute calendar bounds are available for 59/66 papers, site counts for 63/66, and clock-time or relative schedule descriptions for 54/66.
