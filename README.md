# Bangladesh Consumer Behaviour Research

**Portfolio project | 2026–2027**  
A simulated consumer-survey analytics project demonstrating questionnaire planning, data validation, segmentation and Excel dashboard design.

## Project overview

This project contains **150 simulated survey responses** about everyday consumer-goods purchasing. It explores age group, household-income band, shopping channel, first-considered brand, purchase frequency, purchase drivers, price sensitivity, brand loyalty and switching likelihood.

The intended interactive dashboard is built in **Microsoft Excel** using **Power Query, Power Pivot/DAX, PivotTables, PivotCharts and slicers**. Python scripts support reproducible validation and descriptive analysis.

> **Important — synthetic data only:** No real respondents were recruited or surveyed. The 150 rows are simulated records created for portfolio demonstration. They are not a representative sample of Bangladesh consumers and cannot support claims about national preferences, market shares, actual purchasing behaviour or causal relationships. Any apparent patterns are properties of the simulated dataset, not evidence about real people or the Bangladesh market.

## Dashboard preview

<!-- Replace these placeholders with committed screenshots before sharing the repository with recruiters. -->
![Excel dashboard overview](images/excel-dashboard-overview.png)
*Placeholder: add a screenshot of the Excel dashboard overview.*

![Excel dashboard segmentation](images/excel-dashboard-segmentation.png)
*Placeholder: add a screenshot showing segment analysis and slicers.*

**Workbook:** [Excel consumer behaviour dashboard](excel/Consumer_Behaviour_Dashboard.xlsx)  
If the workbook link is not yet available, the final `.xlsx` file has not been committed to this repository. Add the reviewed workbook at the path above before describing the Excel dashboard as downloadable.

## Dataset and survey methodology

| Item | Description |
|---|---|
| Records | 150 simulated responses |
| Unit of analysis | One simulated respondent record |
| Product scope | Everyday consumer goods |
| Variables | Demographic bands, channel, brand consideration, purchase frequency and attitudinal ratings |
| Rating scales | 1–5 for price sensitivity, brand loyalty and switching likelihood |
| Data status | Fully synthetic; no field survey conducted |

The accompanying [survey methodology](docs/survey-methodology.md) describes a proposed questionnaire and a recommended real-world collection protocol. It is a methodology plan, not proof that fieldwork took place.

### Sample limitations

- **n = 150 simulated responses**; this is not a sample of 150 actual consumers.
- No recruitment frame, field dates, response rate or respondent consent records exist for these generated rows.
- Demographic and shopping-channel distributions are not population-weighted.
- Cross-tabulations may be useful for demonstrating Excel functionality, but they cannot be generalized to Bangladesh.
- Associations in the generated data do not demonstrate causation.

## Suggested analysis and KPI definitions

| Measure | Definition |
|---|---|
| Response count | Count of respondent records in the current filter context |
| Average purchase frequency | Average reported monthly purchase frequency field |
| First-considered brand share | Responses for a brand ÷ all responses |
| Shopping-channel share | Responses for a channel ÷ all responses |
| Average price sensitivity | Mean of the 1–5 price-sensitivity rating |
| Average brand loyalty | Mean of the 1–5 brand-loyalty rating |
| Average switching likelihood | Mean of the 1–5 switching-likelihood rating |

For ordinal 1–5 ratings, also show the distribution or median where useful; an average alone can hide response patterns.

## Excel data model and dashboard

- **Power Query:** Import `data/consumer_survey_synthetic.csv`; promote headers; set data types; trim text; validate respondent IDs and missing values; load the cleaned table to the Data Model.
- **Power Pivot:** Use the respondent table as the central table. The current data is a single flat table; do not claim a multi-table star schema unless separate dimensions are actually created.
- **DAX:** Create measures for response count, average monthly purchase frequency, brand share, channel share and average/median 1–5 ratings.
- **PivotTables/PivotCharts:** Explore purchase drivers, first-considered brands, shopping channels and rating distributions.
- **Slicers:** Use age group, income band, shopping channel and first-considered brand. Connect slicers to relevant PivotTables through Report Connections.

See:
- [Power Query steps](docs/power-query-guide.md)
- [Power Pivot/DAX measures](docs/dax-measures.md)
- [PivotTable, PivotChart and slicer setup](docs/excel-dashboard-guide.md)

## Explore the Excel dashboard

1. Open the workbook in desktop Microsoft Excel.
2. If prompted, inspect the workbook and query sources before refreshing; do not enable untrusted macros.
3. Check **Data → Queries & Connections** and confirm the CSV source path points to the repository's `data/consumer_survey_synthetic.csv` file.
4. If the source path is absolute and refers to another computer, edit the Power Query Source step to the local file path.
5. Select **Refresh All** and verify that the Data Model contains 150 records.
6. Use the slicers to filter age group, income band, shopping channel and first-considered brand.
7. Check that connected PivotTables and charts respond to the selected filters.

## Python validation and analysis

Requirements: Python 3.10+ and packages in `requirements.txt`.

```bash
python -m pip install -r requirements.txt
python src/validate_data.py
python src/analyze.py
```

The validator checks schema, missing values, duplicate respondent IDs, expected record count and valid 1–5 rating ranges. The scripts validate structure and summarize the simulated data; they do not validate real-world representativeness.

## Repository contents

- `data/` — synthetic survey CSV.
- `src/` — Python validation and analysis scripts.
- `docs/` — survey methodology, data dictionary, Excel documentation and interview notes.
- `powerbi/` — reusable Power Query M, DAX and theme reference files.
- `outputs/` — generated summary tables.
- `dashboard/` — legacy browser-based demonstration; it is not the Excel workbook.

## Limitations and responsible interpretation

This is a portfolio demonstration of survey analytics workflow, not a completed empirical consumer study. Do not report the generated distributions as findings about Bangladesh or use them to make business decisions.

## License

No license has been specified. Unless a license is added, reuse is not automatically granted.
