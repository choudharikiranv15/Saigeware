
# 🧾 Saigeware – Assignment Submission

This repository contains the completed assignment tasks for **Saigeware**, demonstrating full-stack development skills, clean architecture, data analytics, anomaly detection, and professional project structuring.

The repo includes **two independent tasks**, each organized into its own module with separate documentation.

---

# 📂 Repository Structure

```
Saigeware/
│
├── Task-1-Firestore-Flask/
│   ├── config/
│   ├── models/
│   ├── routes/
│   ├── scripts/
│   ├── templates/
│   ├── app.py
│   ├── requirements.txt
│   └── README.md
│
└── Task-3-Wellness/
    ├── data/
    ├── results/
    ├── src/
    ├── requirements.txt
    └── README.md
```

Each task contains its own **documentation, setup instructions, and code**.

---

# ✅ Task 1 – Firestore + Flask CRUD Application

📁 **Folder:** `Task-1-Firestore-Flask/`  
📄 **Detailed README included inside the folder**

### **Purpose**
Build a Flask backend connected to **Google Firestore** that performs full **CRUD operations** on a sample Customer collection.

### **Key Features**
- Firestore database setup with Admin SDK  
- Customer collection with fields: `name`, `email`, `phone`  
- Routes implemented:
  - `POST` → Create customer  
  - `GET` → List or filter customers  
  - `PUT` → Update customer  
  - `DELETE` → Remove customer  
- Templates for UI testing  
- Clean folder structure (config, routes, models)

### **Tech Stack**
- Python Flask  
- Firebase Admin SDK  
- Firestore NoSQL  
- Jinja2 templates  

---

# 📊 Task 3 – Wellness Anomaly Detection Dashboard

📁 **Folder:** `Task-3-Wellness/`  
📄 **Detailed README included inside the folder**

### **Purpose**
A machine-learning powered wellness analytics dashboard that detects anomalies in:

- Heart Rate  
- Sleep Duration  
- Daily Steps  

### **Key Features**
- Synthetic dataset generator  
- 3 anomaly detection algorithms:
  - Z-Score
  - Isolation Forest (ML)
  - Rolling Window Spike Detection  
- Interactive Streamlit dashboard  
- Visualization of:
  - Trends  
  - Anomalies  
  - Combined metrics  
  - Summary cards  
  - Exportable anomaly reports  
- Clean ML pipeline with modular scripts

### **Tech Stack**
- Python  
- Streamlit  
- Pandas, NumPy  
- Scikit-Learn  
- Matplotlib  

---

# 🚀 How to Run the Projects

## ▶️ Task 1 (Firestore + Flask)

Inside:

```
Task-1-Firestore-Flask/
```

Follow the README there to:

1. Install dependencies  
2. Set Firebase credentials  
3. Run Flask app  
4. Access CRUD endpoints  

---

## ▶️ Task 3 (Wellness Dashboard)

Inside:

```
Task-3-Wellness/
```

Run:

```bash
pip install -r requirements.txt
streamlit run src/dashboard.py
```

---

# 🧑‍💻 Developer

**Kiran Choudhari**  
Full Stack Developer | Machine Learning Engineer  
🔗 LinkedIn: https://www.linkedin.com/in/kiranchoudhari-1510m/

---

# 🏁 Final Notes
- This repository showcases **clean code**, **professional commit history**, and **organized folder separation**.  
- Both tasks are fully functional, independent modules.  
- Designed with readability and evaluation in mind.
