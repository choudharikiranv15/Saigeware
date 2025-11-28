import pandas as pd
import numpy as np
import os

def generate_wellness_data(n_days=60):
    # Ensure correct output path
    output_path = os.path.join(os.path.dirname(__file__), "..", "data", "wellness_data.csv")
    output_path = os.path.abspath(output_path)

    # Date range
    dates = pd.date_range(end=pd.Timestamp.today(), periods=n_days)

    # Generate realistic synthetic data
    data = pd.DataFrame({
        "date": dates,
        "heart_rate": np.random.normal(75, 6, n_days),      # Avg = 75 bpm
        "sleep_hours": np.random.normal(7, 1, n_days),      # Avg = 7 hours
        "steps": np.random.normal(6000, 900, n_days)        # Avg = 6000 steps
    })

    # Inject anomalies randomly
    anomaly_indices = np.random.choice(n_days, 5, replace=False)

    # Extreme spikes in heart rate
    data.loc[anomaly_indices, "heart_rate"] *= np.random.uniform(1.8, 2.5)

    # Sudden drop in sleep duration
    data.loc[anomaly_indices, "sleep_hours"] *= np.random.uniform(0.2, 0.5)

    # Sudden drop in steps
    data.loc[anomaly_indices, "steps"] *= np.random.uniform(0.1, 0.4)

    # Save to CSV
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    data.to_csv(output_path, index=False)

    print(f"✅ Dataset generated successfully!")
    print(f"📁 File saved to: {output_path}")


if __name__ == "__main__":
    generate_wellness_data()
