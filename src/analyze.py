"""Analyze the synthetic consumer survey and export descriptive summaries/charts."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "consumer_survey_synthetic.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
for col in ["price_sensitivity_1_5", "brand_loyalty_1_5", "switch_likelihood_1_5", "purchase_frequency_monthly"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

def frequency_table(column):
    result = df[column].value_counts(dropna=False).rename_axis(column).reset_index(name="respondents")
    result["share_pct"] = 100 * result["respondents"] / len(df)
    return result

for col in ["age_group", "monthly_household_income_bdt", "primary_shopping_channel",
            "brand_considered_first", "top_purchase_driver", "main_switch_reason"]:
    frequency_table(col).to_csv(OUT / f"{col}_distribution.csv", index=False)

scale_summary = df[["price_sensitivity_1_5", "brand_loyalty_1_5", "switch_likelihood_1_5"]].agg(
    ["count", "median", "mean"]
).T.reset_index(names="measure")
scale_summary.to_csv(OUT / "ordinal_scale_summary.csv", index=False)

driver = frequency_table("top_purchase_driver")
plt.figure(figsize=(9, 5))
plt.bar(driver["top_purchase_driver"].astype(str), driver["share_pct"])
plt.ylabel("Share of synthetic respondents (%)")
plt.title("Illustrative top purchase drivers")
plt.xticks(rotation=20, ha="right")
plt.tight_layout()
plt.savefig(OUT / "purchase_drivers.png", dpi=160)
plt.close()

channel = frequency_table("primary_shopping_channel")
plt.figure(figsize=(8, 5))
plt.bar(channel["primary_shopping_channel"].astype(str), channel["share_pct"])
plt.ylabel("Share of synthetic respondents (%)")
plt.title("Illustrative primary shopping channels")
plt.xticks(rotation=20, ha="right")
plt.tight_layout()
plt.savefig(OUT / "shopping_channels.png", dpi=160)
plt.close()

print("Analysis complete. Outputs are descriptive summaries of synthetic data only.")
