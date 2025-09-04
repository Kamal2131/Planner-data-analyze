import os
import numpy as np
import pandas as pd

np.random.seed(42)
os.makedirs("data", exist_ok=True)

geos = ["IN", "US", "GB", "CA", "AU"]
keywords = ["flights", "laptop", "mutual funds", "pizza delivery", "online courses"]
months = pd.date_range("2023-01-01", "2025-08-01", freq="MS").strftime("%Y-%m").tolist()

records = []
for geo in geos:
    for kw in keywords:
        base_volume = np.random.randint(1000, 50000)
        monthly_volumes = np.maximum(
            base_volume + np.random.randint(-3000, 3000, len(months)), 0
        )
        avg_monthly_volume = int(np.mean(monthly_volumes))
        competition = np.random.choice(["LOW", "MEDIUM", "HIGH"])
        low_cpc_micros = np.random.randint(5e5, 50e5)
        high_cpc_micros = low_cpc_micros + np.random.randint(5e5, 20e5)
        record = {
            "geo": geo,
            "keyword": kw,
            "avg_monthly_volume": avg_monthly_volume,
            "competition": competition,
            "low_cpc_micros": low_cpc_micros,
            "high_cpc_micros": high_cpc_micros,
        }
        for m, v in zip(months, monthly_volumes):
            record[f"msv_{m}"] = v
        records.append(record)

raw_df = pd.DataFrame(records)
raw_df.to_csv("data/keyword_metrics_raw.csv", index=False)
print("Phase 1 complete → data/keyword_metrics_raw.csv")
