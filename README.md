# Bangladesh Consumer Behaviour Research

A portfolio research project demonstrating survey design and consumer insight analysis for brand, marketing and customer strategy roles.

## Live dashboard
- Interactive dashboard source: [dashboard/index.html](dashboard/index.html)
- If GitHub Pages deployment succeeds, the public dashboard will be at: https://robiulrocky.github.io/Bangladesh-Consumer-Behaviour-Research/

## What's included
- 150 synthetic respondent-like records.
- Interactive HTML dashboard with filters for age, income band, shopping channel and first-considered brand.
- Python analysis and data validation scripts.
- Power BI Power Query source, DAX measures, theme and setup guide.
- Survey methodology, questionnaire, data dictionary and report template.
- Analysis note and exported summary CSVs.

## Run locally
```bash
python -m pip install -r requirements.txt
python src/validate_data.py
python src/analyze.py
```

## Power BI
Follow [docs/power-bi-setup.md](docs/power-bi-setup.md). Power Query source is in `powerbi/ConsumerSurvey.pq`; DAX measures are in `powerbi/Measures.dax`.

## Data integrity
**All records are synthetic.** No people were surveyed. The dataset is not representative of Bangladesh consumers and must not be used to make claims about actual brand preference, purchase behaviour or national market trends.

## Suggested business use case
A properly recruited, consent-based survey can help explore purchase drivers, shopping channels, brand consideration and switching barriers. Follow the methodology guide before collecting real responses.
