import pandas as pd
import numpy as np
import os

# Load data
input_path = os.path.join(os.path.dirname(__file__), "..", "data", "wellness_data.csv")
output_path = os.path.join(os.path.dirname(__file__), "..", "results", "zscore_results.csv")

df = pd.read_csv(input_path)

def detect_zscore(column):
    mean = df[column].mean()
    std = df[column].std()
    
    df[f"{column}_zscore"] = (df[column] - mean) / std
    df[f"{column}_anomaly_zscore"] = df[f"{column}_zscore"].abs() > 3

# Run for each metric
detect_zscore("heart_rate")
detect_zscore("sleep_hours")
detect_zscore("steps")

# Save results
df.to_csv(output_path, index=False)
print(f"✅ Z-score anomaly detection done!")
print(f"📁 Results saved at: {output_path}")
