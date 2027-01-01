"""Validate the synthetic Bangladesh consumer-survey dataset."""
from pathlib import Path
import pandas as pd

SYNTHETIC_DATA = True
EXPECTED_RESPONSES = 150
DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "consumer_survey_synthetic.csv"

REQUIRED_COLUMNS = {
    "respondent_id", "age_group", "monthly_household_income_bdt",
    "primary_shopping_channel", "category", "brand_considered_first",
    "purchase_frequency_monthly", "top_purchase_driver",
    "price_sensitivity_1_5", "brand_loyalty_1_5",
    "switch_likelihood_1_5", "main_switch_reason",
}
RATING_COLUMNS = [
    "price_sensitivity_1_5",
    "brand_loyalty_1_5",
    "switch_likelihood_1_5",
]


def main() -> None:
    if not SYNTHETIC_DATA:
        raise ValueError("This portfolio dataset must retain SYNTHETIC_DATA = True.")
    df = pd.read_csv(DATA_PATH)
    missing_columns = REQUIRED_COLUMNS - set(df.columns)
    assert not missing_columns, f"Missing columns: {sorted(missing_columns)}"

    missing_counts = df[list(REQUIRED_COLUMNS)].isna().sum()
    assert missing_counts.sum() == 0, f"Missing values found: {missing_counts[missing_counts > 0].to_dict()}"
    assert df["respondent_id"].is_unique, "Duplicate respondent_id values found."
    assert df["respondent_id"].astype(str).str.strip().ne("").all(), "Blank respondent_id found."

    df["purchase_frequency_monthly"] = pd.to_numeric(
        df["purchase_frequency_monthly"], errors="raise"
    )
    assert df["purchase_frequency_monthly"].ge(0).all(), "Negative purchase frequency found."

    for column in RATING_COLUMNS:
        df[column] = pd.to_numeric(df[column], errors="raise")
        assert df[column].between(1, 5).all(), f"{column} must contain values from 1 to 5."

    assert len(df) == EXPECTED_RESPONSES, (
        f"Expected {EXPECTED_RESPONSES} simulated responses, found {len(df)}."
    )

    print(f"PASS: {len(df)} synthetic survey records; respondent IDs are unique.")
    print(f"SYNTHETIC_DATA={SYNTHETIC_DATA}; no real respondents are represented.")


if __name__ == "__main__":
    main()
