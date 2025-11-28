import pandas as pd
import os

input_path = os.path.join(os.path.dirname(__file__), "..", "data", "wellness_data.csv")
output_path = os.path.join(os.path.dirname(__file__), "..", "results", "rolling_results.csv")

df = pd.read_csv(input_path)

def rolling_anomaly(column, window=5, threshold=2):
    df[f"{column}_roll_mean"] = df[column].rolling(window).mean()
    df[f"{column}_roll_std"] = df[column].rolling(window).std()

    df[f"{column}_anomaly_rolling"] = (
        (df[column] - df[f"{column}_roll_mean"]).abs() >
        threshold * df[f"{column}_roll_std"]
    )

rolling_anomaly("heart_rate")
rolling_anomaly("sleep_hours")
rolling_anomaly("steps")

df.to_csv(output_path, index=False)
print("✅ Rolling window anomaly detection done!")
print(f"📁 Results saved at: {output_path}")
