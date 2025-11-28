import pandas as pd
import matplotlib.pyplot as plt
import os

# Load the anomaly results (choose Isolation Forest as final results)
input_path = os.path.join(os.path.dirname(__file__), "..", "results", "isolation_forest_results.csv")
output_dir = os.path.join(os.path.dirname(__file__), "..", "results", "plots")

os.makedirs(output_dir, exist_ok=True)

df = pd.read_csv(input_path)
df["date"] = pd.to_datetime(df["date"])

def plot_with_anomalies(column, output_name):
    plt.figure(figsize=(12, 5))
    
    # Normal points
    normal = df[df["anomaly_iforest"] == False]
    anomaly = df[df["anomaly_iforest"] == True]

    plt.plot(df["date"], df[column], label="Normal", linewidth=1)
    plt.scatter(anomaly["date"], anomaly[column], s=60, label="Anomaly", marker="o")
    
    plt.title(f"{column.replace('_', ' ').title()} - Anomaly Detection")
    plt.xlabel("Date")
    plt.ylabel(column.replace("_", " ").title())
    plt.legend()
    plt.grid(True)
    
    save_path = os.path.join(output_dir, output_name)
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()
    
    print(f"📊 Saved plot: {save_path}")

# Generate plots for each metric
plot_with_anomalies("heart_rate", "heart_rate_anomalies.png")
plot_with_anomalies("sleep_hours", "sleep_hours_anomalies.png")
plot_with_anomalies("steps", "steps_anomalies.png")

print("✅ All anomaly plots generated!")
