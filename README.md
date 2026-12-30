# Bangladesh Consumer Behaviour Research

A portfolio research project demonstrating survey design and consumer insight analysis for brand, marketing and customer strategy roles.

## Dashboard
The interactive dashboard is included at [dashboard/index.html](dashboard/index.html). Download the file and open it in a modern browser, or run `python -m http.server 8000 --directory dashboard` and open `http://localhost:8000`. It includes filters for age, income band, shopping channel and first-considered brand.

## What's included
- 150 synthetic respondent-like records.
- Interactive HTML dashboard with filterable KPI cards, charts and records.
- Python analysis and data validation scripts.
- Power BI Power Query source, DAX measures, theme and setup guide.
- Survey methodology, data dictionary and report template.
- Analysis note and exported summary CSVs.

## Run the analysis
```bash
python -m pip install -r requirements.txt
python src/validate_data.py
python src/analyze.py
```

## Power BI
Follow [docs/power-bi-setup.md](docs/power-bi-setup.md). Power Query source is in `powerbi/ConsumerSurvey.pq`; DAX measures are in `powerbi/Measures.dax`.

## Automated checks
GitHub Actions validates the dataset and runs the analysis on pushes and pull requests. Generated output files are attached to successful workflow runs.

## Data integrity
**All records are synthetic.** No people were surveyed. The dataset is not representative of Bangladesh consumers and must not be used to make claims about actual brand preference, purchase behaviour or national market trends.

## CV and interview preparation
See [docs/cv-and-interview-notes.md](docs/cv-and-interview-notes.md) for accurate portfolio wording and interview explanations.
