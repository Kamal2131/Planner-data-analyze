import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

df = pd.read_csv("data/keyword_metrics_clean.csv")
df["log_volume"] = np.log1p(df["search_volume"])

X = df[["log_volume", "competition", "geo"]]
y = df["high_cpc"]

categorical = ["competition", "geo"]
preprocessor = ColumnTransformer(
    transformers=[("cat", OneHotEncoder(drop="first"), categorical)],
    remainder="passthrough"
)

model = Pipeline([
    ("preprocessor", preprocessor),
    ("reg", LinearRegression())
])
model.fit(X, y)

# save results
import os
os.makedirs("data", exist_ok=True)

feature_names = model.named_steps["preprocessor"].get_feature_names_out().tolist() + ["log_volume"]
coefs = pd.DataFrame({
    "feature": feature_names,
    "coefficient": np.append(model.named_steps["reg"].coef_, model.named_steps["reg"].intercept_)
})
coefs.to_csv("data/regression_coefficients.csv", index=False)

pd.DataFrame({"r2": [model.score(X, y)]}).to_csv("data/regression_r2.csv", index=False)

print("✅ Phase 4 complete → regression results saved")
