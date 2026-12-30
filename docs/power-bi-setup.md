# Power BI Setup — Consumer Behaviour Research

This repository includes a Power Query source, DAX measures and a theme file. It does not contain a proprietary Power BI Desktop .pbix file.

## Load the data
1. Open Power BI Desktop.
2. Select Transform data > New source > Blank query.
3. Open Advanced Editor and paste `powerbi/ConsumerSurvey.pq`.
4. Name the query `ConsumerSurvey`, then select Close & Apply.
5. Confirm the ordinal scales and purchase frequency are Whole Number fields.

## Add measures
Add the measures from `powerbi/Measures.dax` using Modeling > New measure.

## Build the report
- Page 1: Respondent profile — record count by age and income band.
- Page 2: Purchase drivers — response count and share by top driver, channel distribution.
- Page 3: Brand preference — first-considered brand by age group and channel.
- Page 4: Loyalty & switching — full response distributions for the three ordinal scales, plus median measures.

## Theme and refresh
Import `powerbi/theme.json` via View > Themes > Browse for themes. The query reads the public raw CSV on the main branch; use Refresh after data changes.

## Important limitation
All records are synthetic and no respondents were surveyed. Keep this warning on every report page. The repository contains the reproducible source/configuration, not a generated .pbix binary. Save the finished report from Power BI Desktop if a native Power BI file is later required.
