import pandas as pd
from sklearn.ensemble import IsolationForest
import os

input_path = os.path.join(os.path.dirname(__file__), "..", "data", "wellness_data.csv")
output_path = os.path.join(os.path.dirname(__file__), "..", "results", "isolation_forest_results.csv")

df = pd.read_csv(input_path)

model = IsolationForest(contamination=0.05, random_state=42)

df["anomaly_iforest"] = model.fit_predict(
    df[["heart_rate", "sleep_hours", "steps"]]
)

# Convert -1 → True, 1 → False
df["anomaly_iforest"] = df["anomaly_iforest"].apply(lambda x: x == -1)

df.to_csv(output_path, index=False)

print("✅ Isolation Forest detection done!")
print(f"📁 Results saved at: {output_path}")
