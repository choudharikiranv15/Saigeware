import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np
import subprocess
from sklearn.ensemble import IsolationForest

# ------------------------------------------------
# ABSOLUTE PATHS (THIS FIXES THE OLD BEHAVIOR)
# ------------------------------------------------
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_DIR = os.path.join(BASE_DIR, "data")
RESULTS_DIR = os.path.join(BASE_DIR, "results")

data_path = os.path.join(DATA_DIR, "wellness_data.csv")
zscore_path = os.path.join(RESULTS_DIR, "zscore_results.csv")
iforest_path = os.path.join(RESULTS_DIR, "isolation_forest_results.csv")
rolling_path = os.path.join(RESULTS_DIR, "rolling_results.csv")

# ------------------------------------------------
# HELPER FUNCTIONS
# ------------------------------------------------
def load_csv(path):
    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"])
    return df

def generate_new_data(n_days=60):
    """Generate fresh synthetic data and overwrite CSV."""
    dates = pd.date_range(end=pd.Timestamp.today(), periods=n_days)

    df = pd.DataFrame({
        "date": dates,
        "heart_rate": np.random.normal(75, 6, n_days),
        "sleep_hours": np.random.normal(7, 1, n_days),
        "steps": np.random.normal(6000, 900, n_days)
    })

    # Inject anomalies
    anomaly_idx = np.random.choice(n_days, 5, replace=False)
    df.loc[anomaly_idx, "heart_rate"] *= np.random.uniform(1.8, 2.5)
    df.loc[anomaly_idx, "sleep_hours"] *= np.random.uniform(0.2, 0.5)
    df.loc[anomaly_idx, "steps"] *= np.random.uniform(0.1, 0.4)

    df.to_csv(data_path, index=False)


def run_anomaly_scripts():
    """Run all anomaly scripts with correct absolute paths."""
    scripts = [
        "anomaly_zscore.py",
        "anomaly_isolation_forest.py",
        "anomaly_rolling.py"
    ]

    for script in scripts:
        script_path = os.path.join(BASE_DIR, "src", script)
        subprocess.run(["python", script_path], check=True)


# ------------------------------------------------
# UI CONFIG
# ------------------------------------------------
st.set_page_config(page_title="Wellness Analytics Dashboard", layout="wide")

st.title("🏥 Wellness Anomaly Detection Dashboard")
st.write("Visualize wellness data, detect anomalies, and regenerate new datasets instantly.")

# ------------------------------------------------
# SIDEBAR CONTROLS
# ------------------------------------------------
st.sidebar.header("⚙️ Controls")

method = st.sidebar.selectbox("Select Detection Method", ["Z-Score", "Isolation Forest", "Rolling Window"])
metric = st.sidebar.selectbox("Select Metric", ["heart_rate", "sleep_hours", "steps"])

if st.sidebar.button("🔄 Generate New Data"):
    # STEP 1 — Generate new CSV
    generate_new_data()

    # STEP 2 — Recalculate all anomaly outputs
    run_anomaly_scripts()

    st.success("✅ New data generated and anomalies recalculated!")
    st.rerun()

# ------------------------------------------------
# LOAD ALL DATASETS
# ------------------------------------------------
df_data = load_csv(data_path)
df_z = load_csv(zscore_path)
df_if = load_csv(iforest_path)
df_roll = load_csv(rolling_path)

# Select method
if method == "Z-Score":
    df = df_z
    anomaly_col = f"{metric}_anomaly_zscore"
elif method == "Isolation Forest":
    df = df_if
    anomaly_col = "anomaly_iforest"
else:
    df = df_roll
    anomaly_col = f"{metric}_anomaly_rolling"

# ------------------------------------------------
# SUMMARY CARDS
# ------------------------------------------------
st.subheader("📊 Summary Statistics")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Average " + metric.replace("_"," ").title(), round(df[metric].mean(), 2))
c2.metric("Maximum", round(df[metric].max(), 2))
c3.metric("Minimum", round(df[metric].min(), 2))
c4.metric("Total Anomalies", int(df[anomaly_col].sum()))

# ------------------------------------------------
# MAIN CHART
# ------------------------------------------------
st.subheader(f"📈 {metric.replace('_',' ').title()} Trend with Anomalies")

fig, ax = plt.subplots(figsize=(12, 5))

normal = df[df[anomaly_col] == False]
anomaly = df[df[anomaly_col] == True]

ax.plot(normal["date"], normal[metric], label="Normal", linewidth=1)
ax.scatter(anomaly["date"], anomaly[metric], color="red", s=60, label="Anomaly")
ax.grid(True)
ax.legend()

st.pyplot(fig)

# ------------------------------------------------
# DOWNLOAD & TABLE
# ------------------------------------------------
st.subheader("🔍 Detected Anomalies")
anomaly_table = df[df[anomaly_col] == True]
st.dataframe(anomaly_table)

st.download_button(
    "⬇️ Download anomaly data",
    data=anomaly_table.to_csv(index=False),
    file_name=f"{metric}_{method}_anomalies.csv"
)
