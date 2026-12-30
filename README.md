# Consumer Behaviour & Brand Growth Research — Bangladesh

A portfolio research project showing how a consumer survey can be structured, cleaned and analyzed to inform brand positioning, customer retention and marketing decisions.

## Research questions
1. Which purchase drivers are most frequently reported?
2. How do brand preference and shopping channels vary across respondent groups?
3. What is the distribution of self-reported brand loyalty and switching likelihood?
4. Which reasons are most commonly selected for switching?

## Dataset and integrity
- `data/consumer_survey_synthetic.csv`: 150 fictional respondent records.
- **This is synthetic demonstration data, not a real survey and not representative of Bangladesh consumers.** No actual people were surveyed.
- Income bands and response values are illustrative; the file contains no personally identifying information.

## Scale definitions
- Price sensitivity, brand loyalty and switching likelihood: ordinal 1–5 responses.
- Purchase frequency: illustrative number of purchases per month.
- Categorical fields are simulated and should not be interpreted as market estimates.

## Run analysis
```bash
python -m pip install -r requirements.txt
python src/analyze.py
```
Outputs are saved in `outputs/`.

## Recommended research extension
Replace synthetic data with a consent-based survey. Use a clear screening question, define one product category, avoid leading questions, pilot the form, and document recruitment method, field dates and sample limitations. Aim for a balanced sample across age and income groups, but do not claim national representativeness from convenience sampling.

## Suggested Power BI pages
- Respondent Profile
- Purchase Drivers & Channels
- Brand Preference
- Loyalty & Switching

## Responsible interpretation
A cross-sectional self-reported survey can describe stated preferences but cannot prove what caused a purchase or predict actual future behaviour. Treat 1–5 scales as ordinal; report distributions and medians, not only averages. Do not claim causation.
## View the dashboard and analysis
- [Open the HTML dashboard](dashboard/index.html)
- [Read the analysis note](reports/analysis-note.md)
- [Purchase driver summary](outputs/purchase-drivers.csv)
- [Shopping channel summary](outputs/channel-distribution.csv)

All dashboard figures and summaries are generated from synthetic demonstration records. They are not real survey findings.
