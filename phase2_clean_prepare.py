import pandas as pd
import os

os.makedirs("data", exist_ok=True)

raw_df = pd.read_csv("data/keyword_metrics_raw.csv")

# convert micros → currency
raw_df["low_cpc"] = raw_df["low_cpc_micros"] / 1e6
raw_df["high_cpc"] = raw_df["high_cpc_micros"] / 1e6
raw_df["currency"] = raw_df["geo"].apply(lambda g: "INR" if g == "IN" else "USD")

# normalize competition
comp_map = {"LOW": 0, "MEDIUM": 1, "HIGH": 2}
raw_df["competition_num"] = raw_df["competition"].map(comp_map)

# melt into long format
msv_cols = [c for c in raw_df.columns if c.startswith("msv_")]
long_df = raw_df.melt(
    id_vars=["geo", "keyword", "currency", "competition", "competition_num", "low_cpc", "high_cpc"],
    value_vars=msv_cols,
    var_name="month", value_name="search_volume"
)
long_df["month"] = long_df["month"].str.replace("msv_", "")

long_df.to_csv("data/keyword_metrics_clean.csv", index=False)
print("✅ Phase 2 complete → data/keyword_metrics_clean.csv")
