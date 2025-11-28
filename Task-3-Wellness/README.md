
# 🧠 Wellness Anomaly Detection Dashboard
### _Interactive Health Analytics • Real-Time Anomaly Detection • ML-Powered Insights_

---

## 🚀 Overview

The **Wellness Anomaly Detection Dashboard** is an interactive data visualization platform designed to analyze wellness metrics such as:

- **Heart Rate**
- **Sleep Duration**
- **Daily Steps**

It applies **statistical** and **machine learning–based anomaly detection** techniques to identify unusual patterns or outliers in user health logs.  
This is ideal for:

- Wellness & fitness applications  
- Wearable device analytics  
- Health monitoring dashboards  
- Early anomaly detection & alerts  

Built using **Python, Streamlit, Pandas, NumPy, and Scikit-learn**, this tool offers an intuitive and professional UI suitable for both technical and non-technical users.

---

## 🖥️ High-Level UI Overview

The dashboard provides a modern, structured, and interactive interface:

### 🎛️ Sidebar Controls
- Select Anomaly Detection Method:
  - **Z-Score**
  - **Isolation Forest**
  - **Rolling Window**
- Choose metric to analyze:
  - Heart Rate
  - Sleep Hours
  - Steps
- Generate fresh synthetic wellness data
- Automatically recompute all anomaly outputs

---

## 📊 Dashboard Layout

### **1. Summary Statistic Cards**
Quick insights for the selected metric:
- Mean  
- Maximum  
- Minimum  
- Total anomaly count  

### **2. Trend Chart with Anomalies**
A time-series visualization showing:
- Normal values (line graph)
- Anomaly points (highlighted in red)

### **3. Combined Metrics Overview**
Multiple-metric comparison chart for observing correlation:
- Heart Rate  
- Sleep Hours  
- Steps  

### **4. Anomaly Distribution**
A bar chart showing anomaly frequency across all metrics.

### **5. Anomaly Table + CSV Export**
A detailed table with:
- Date  
- Metric value  
- Anomaly flag  

Export anomalies with one click.

---

## 🛠️ Technology Stack

| Component | Technology |
|----------|------------|
| Dashboard UI | Streamlit |
| Data Processing | Pandas, NumPy |
| Anomaly Detection | Isolation Forest (ML), Z-score, Rolling Window |
| Visualization | Matplotlib |
| Data Storage | CSV files |
| Environment | Python 3.8+ |

---

## 📁 Project Structure

```
Wellness Anomaly Detection/
│
├── data/
│   └── wellness_data.csv
│
├── results/
│   ├── zscore_results.csv
│   ├── isolation_forest_results.csv
│   ├── rolling_results.csv
│   └── plots/
│
├── src/
│   ├── generate_data.py
│   ├── anomaly_zscore.py
│   ├── anomaly_isolation_forest.py
│   ├── anomaly_rolling.py
│   └── dashboard.py
│
├── README.md
└── requirements.txt
```

---

## ⚙️ Installation & Setup Guide

### **1️⃣ Create & Activate Virtual Environment (Optional)**

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### **2️⃣ Install Dependencies**

```bash
pip install -r requirements.txt
```

### **3️⃣ Generate Initial Dataset**

```bash
python src/generate_data.py
```

### **4️⃣ Run Anomaly Detection Scripts**

```bash
python src/anomaly_zscore.py
python src/anomaly_isolation_forest.py
python src/anomaly_rolling.py
```

### **5️⃣ Launch Dashboard**

```bash
streamlit run src/dashboard.py
```

Dashboard opens at:  
➡️ http://localhost:8501

---

## 🧮 Anomaly Detection Techniques

### **1. Z-Score Method**
- Statistical  
- Flags values > ±3 standard deviations  
- Best for normal distributions  

### **2. Isolation Forest (Machine Learning)**
- Unsupervised ML  
- Separates anomalies using isolation  
- Works well with noisy or skewed data  

### **3. Rolling Window Deviation**
- Time-series focused  
- Detects sudden spikes or drops  
- Uses moving mean & standard deviation  

---

---

## 📌 Key Features Summary

- ✔ Multiple anomaly detection methods  
- ✔ Generate new dataset instantly  
- ✔ Auto-recompute anomaly results  
- ✔ Interactive visualizations  
- ✔ Downloadable anomaly reports  
- ✔ Summary cards and combined charts  
- ✔ Clean and modern UI  

---

## 🚧 Future Enhancements

- Database integration  
- Real-time streaming API  
- Wearable device integration  
- Notification system for severe anomalies  
- Deployment on Streamlit Cloud  

---

## 👨‍💻 Author  
**Kiran Choudhari**  
Full Stack Developer & ML Engineer  
GitHub: https://github.com/choudharikiranv15  

---

