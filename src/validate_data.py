"""Validate core assumptions in the synthetic consumer survey CSV."""
from pathlib import Path
import pandas as pd

path = Path(__file__).resolve().parents[1] / "data" / "consumer_survey_synthetic.csv"
df = pd.read_csv(path)
required = {"respondent_id","age_group","monthly_household_income_bdt","primary_shopping_channel",
            "category","brand_considered_first","purchase_frequency_monthly","top_purchase_driver",
            "price_sensitivity_1_5","brand_loyalty_1_5","switch_likelihood_1_5","main_switch_reason"}
missing = required - set(df.columns)
assert not missing, f"Missing columns: {sorted(missing)}"
assert df["respondent_id"].notna().all(), "Missing respondent_id"
assert df["respondent_id"].is_unique, "Duplicate respondent_id"
for col in ["price_sensitivity_1_5","brand_loyalty_1_5","switch_likelihood_1_5"]:
    assert df[col].between(1,5).all(), f"{col} outside 1–5"
assert df["purchase_frequency_monthly"].ge(0).all(), "Negative purchase frequency"
print(f"PASS: {len(df)} records; all ordinal scale values within 1–5.")
print("Reminder: synthetic data only; validation checks structure, not real-world accuracy.")
