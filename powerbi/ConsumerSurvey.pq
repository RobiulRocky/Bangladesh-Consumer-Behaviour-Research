// Power Query M — ConsumerSurvey
// In Power BI Desktop: Get Data > Blank Query > Advanced Editor.
let
    Source = Csv.Document(
        Web.Contents("https://raw.githubusercontent.com/RobiulRocky/Bangladesh-Consumer-Behaviour-Research/main/data/consumer_survey_synthetic.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers, {
        {"respondent_id", type text}, {"age_group", type text},
        {"monthly_household_income_bdt", type text}, {"primary_shopping_channel", type text},
        {"category", type text}, {"brand_considered_first", type text},
        {"purchase_frequency_monthly", Int64.Type}, {"top_purchase_driver", type text},
        {"price_sensitivity_1_5", Int64.Type}, {"brand_loyalty_1_5", Int64.Type},
        {"switch_likelihood_1_5", Int64.Type}, {"main_switch_reason", type text}
    })
in
    Types
