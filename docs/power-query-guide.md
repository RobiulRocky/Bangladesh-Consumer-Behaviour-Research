# Power Query Notes — Consumer Survey

## Source
- File: `data/consumer_survey_synthetic.csv`
- Grain: one simulated respondent record
- Expected row count: 150

## Recommended query steps
1. Read the CSV from a documented project-relative path or a workbook parameter.
2. Promote headers and set explicit data types.
3. Keep `respondent_id` as Text; set `purchase_frequency_monthly` and the three 1–5 rating columns to Whole Number.
4. Trim and clean categorical text columns.
5. Check required fields for nulls and errors.
6. Check that `respondent_id` is unique.
7. Confirm each rating field contains values from 1 through 5.
8. Load the cleaned result to the Excel Data Model.

## Path portability
Avoid a personal absolute path such as `C:\Users\Name\Downloads\...`. If a relative path is not practical in the workbook, define a Power Query parameter named `pDataPath` and document how to update it.

## Reference source
The repository's `powerbi/ConsumerSurvey.pq` is a reusable M reference. Confirm its source path and query names before using it in Excel; do not assume a local path will work on another computer.
