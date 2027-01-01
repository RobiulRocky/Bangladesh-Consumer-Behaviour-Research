# Power Pivot / DAX Measure Reference — Consumer Behaviour

**Table name used below:** `ConsumerSurvey`. Change it to the exact Excel Data Model table name if different.

| Measure | Definition |
|---|---|
| Response Count | Number of simulated response records |
| Average Monthly Purchase Frequency | Mean monthly purchase-frequency value |
| Average Price Sensitivity | Mean 1–5 rating |
| Median Price Sensitivity | Median 1–5 rating |
| Average Brand Loyalty | Mean 1–5 rating |
| Average Switching Likelihood | Mean 1–5 rating |
| First-Considered Brand Share | Brand-specific response count divided by total responses |
| Shopping Channel Share | Channel-specific response count divided by total responses |

Example measures (adjust table/column names to match the workbook):

```dax
Response Count = COUNTROWS(ConsumerSurvey)

Average Monthly Purchase Frequency =
AVERAGE(ConsumerSurvey[purchase_frequency_monthly])

Average Price Sensitivity =
AVERAGE(ConsumerSurvey[price_sensitivity_1_5])

Median Price Sensitivity =
MEDIAN(ConsumerSurvey[price_sensitivity_1_5])

Average Brand Loyalty =
AVERAGE(ConsumerSurvey[brand_loyalty_1_5])

Average Switching Likelihood =
AVERAGE(ConsumerSurvey[switch_likelihood_1_5])

First-Considered Brand Share =
DIVIDE(
    COUNTROWS(ConsumerSurvey),
    CALCULATE(
        COUNTROWS(ConsumerSurvey),
        ALL(ConsumerSurvey[brand_considered_first])
    ),
    0
)
```

For the brand-share measure, place `brand_considered_first` on the PivotTable rows/axis. The current brand filter is removed in the denominator while other report filters remain.

These measures summarize generated records only; they do not estimate actual consumer behaviour in Bangladesh.
