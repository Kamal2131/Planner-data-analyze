import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

df = pd.read_csv("data/keyword_metrics_clean.csv")
os.makedirs("data/plots", exist_ok=True)

# stats
df.describe()[["search_volume", "low_cpc", "high_cpc"]].to_csv("data/eda_descriptive_stats.csv")
df[["search_volume", "low_cpc", "high_cpc", "competition_num"]].corr().to_csv("data/eda_correlations.csv")

# top keywords
df.groupby("keyword")["high_cpc"].mean().sort_values(ascending=False).head(10).to_csv("data/top10_expensive_keywords.csv")
latest = df["month"].max()
df[df["month"] == latest].groupby("keyword")["search_volume"].mean().sort_values(ascending=False).head(10).to_csv("data/top10_volume_keywords.csv")

# plots
plt.figure(figsize=(8, 5))
sns.histplot(df["high_cpc"], bins=30, kde=True)
plt.title("Histogram of CPC (high)")
plt.savefig("data/plots/cpc_histogram.png")
plt.close()

plt.figure(figsize=(8, 6))
sns.scatterplot(data=df, x="search_volume", y="high_cpc", hue="competition", alpha=0.6)
plt.title("Volume vs CPC (High)")
plt.savefig("data/plots/scatter_volume_cpc.png")
plt.close()

print("✅ Phase 3 complete → stats + plots saved in data/")
