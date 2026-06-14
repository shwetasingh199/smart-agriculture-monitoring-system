# 🌾 Smart Agriculture Monitoring System

<p align="center">
  <b>An Industry-Level Smart Farming Monitoring Platform built using Python, Streamlit, Data Analytics, and IoT Sensor Simulation.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10-blue">
  <img src="https://img.shields.io/badge/Streamlit-Dashboard-red">
  <img src="https://img.shields.io/badge/IoT-Simulation-green">
  <img src="https://img.shields.io/badge/Data%20Analytics-Enabled-orange">
  <img src="https://img.shields.io/badge/License-MIT-yellow">
</p>

---

# 📌 Project Overview

Agriculture is one of the most important sectors globally, yet farmers often face challenges such as:

* Over-irrigation and water wastage
* Poor soil moisture management
* Lack of real-time monitoring
* Delayed response to environmental changes
* Inefficient resource utilization

The **Smart Agriculture Monitoring System** is a digital farming platform that continuously monitors environmental conditions using simulated IoT sensor data and provides intelligent irrigation decisions, real-time alerts, analytics, and visual insights.

This project demonstrates how modern IoT-based smart farming systems help improve crop productivity while conserving resources.

---

# 🎯 Objectives

* Monitor soil moisture levels
* Monitor temperature and humidity
* Monitor water tank levels
* Automate irrigation decisions
* Generate alerts for abnormal conditions
* Provide real-time dashboard monitoring
* Visualize historical agricultural trends
* Simulate an industry-grade IoT farming ecosystem

---

# 🚀 Key Features

### 🌱 Soil Moisture Monitoring

Tracks soil moisture continuously and determines irrigation requirements.

### 🌡 Temperature Monitoring

Monitors environmental temperature conditions.

### 💧 Humidity Monitoring

Tracks humidity levels for crop health management.

### 🚰 Water Level Monitoring

Monitors available irrigation water.

### 🤖 Intelligent Irrigation Logic

Automatically recommends irrigation based on crop-specific thresholds.

### 🚨 Alert Management System

Generates alerts for:

* Low soil moisture
* High temperature
* Low water level
* Critical farm health conditions

### 📊 Advanced Analytics

Provides:

* Historical trends
* Sensor correlations
* Average environmental statistics
* Farm health score

### 📥 Data Export

Download complete sensor datasets as CSV files.

### 🌐 Real-Time Simulation

Continuously generates sensor readings to simulate a live IoT farm environment.

---

# 🏗 System Architecture

```text
Virtual Sensors
      │
      ▼
Data Generator Engine
      │
      ▼
CSV Data Storage
      │
      ▼
Data Service Layer
      │
      ▼
Analytics Engine
      │
      ▼
Streamlit Dashboard
      │
      ├── Live Monitoring
      ├── Alerts
      ├── Trends
      ├── Analytics
      └── Irrigation Decisions
```

---

# 🛠 Technology Stack

| Component            | Technology     |
| -------------------- | -------------- |
| Programming Language | Python         |
| Dashboard Framework  | Streamlit      |
| Data Processing      | Pandas         |
| Visualization        | Plotly         |
| Simulation Engine    | Python         |
| Data Storage         | CSV            |
| Analytics            | NumPy / Pandas |
| Version Control      | Git & GitHub   |

---

# 📂 Project Structure

```text
Smart-Agriculture-Monitoring-System/
│
├── app/
│   ├── analytics.py
│   ├── data_service.py
│   ├── live_simulator.py
│   ├── scenario_engine.py
│   └── report_generator.py
│
├── dashboard/
│   └── dashboard.py
│
├── data/
│   ├── sensor_data.csv
│   └── farm_profile.csv
│
├── outputs/
│   ├── reports/
│   └── screenshots/
│
├── images/
│   ├── dashboard.png
│   ├── alerts.png
│   ├── analytics.png
│   ├── farm_profile.png
│   └── trends.png
│
├── requirements.txt
├── README.md
├── .gitignore
└── main.py
```

---

# 📸 Project Screenshots

## Dashboard Overview

<img width="1822" height="863" alt="P1 O s1" src="https://github.com/user-attachments/assets/9b680eef-9188-4a11-b034-0f2614389439" />

Displays:

* Live sensor readings
* Farm health score
* Irrigation status
* Alerts

---

## Farm Profile

<img width="1862" height="716" alt="P1 O s2" src="https://github.com/user-attachments/assets/33b929ab-13f8-4631-8398-b8bd7cab4512" />

Allows users to configure:

* Farm Name
* Location
* Crop Type
* Farm Area

---

## Farm Overview

<img width="1883" height="765" alt="P1 O s3" src="https://github.com/user-attachments/assets/953164b6-590f-4adf-8f62-a50ac712974f" />

---

## 🌱 Soil Moisture Trend

<img width="1527" height="857" alt="P1 O s4" src="https://github.com/user-attachments/assets/3be713c8-889c-4569-b64e-ecb8e9714993" />

---

## 🌡 Temperature Trend

<img width="1482" height="776" alt="P1 O s5" src="https://github.com/user-attachments/assets/34e4e9bd-18ff-43b7-90b4-65fbce7e08e4" />

---

## Humidity Trend

<img width="1532" height="753" alt="P1 O s6" src="https://github.com/user-attachments/assets/2ae29f41-fe70-4c50-ad04-e7b5b779b74d" />

---

## 🚰 Water Level Trend

<img width="1492" height="722" alt="P1 O s7" src="https://github.com/user-attachments/assets/e0cda253-debf-40d0-b01a-8391148c17c9" />

---

## Pump Activity

<img width="1522" height="812" alt="P1 O s8" src="https://github.com/user-attachments/assets/add32dbd-d32c-4241-920f-52926a6d4f86" />

---

## Sensor Trends

<img width="1875" height="732" alt="P1 O s9" src="https://github.com/user-attachments/assets/51a95663-da07-4369-bce1-0078fcd473b2" />

---

## Download File

<img width="1882" height="778" alt="P1 O s10" src="https://github.com/user-attachments/assets/1832627d-db66-4b8f-88ca-97dfe9837a1f" />

---

# ⚙ Installation

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/smart-agriculture-monitoring-system.git
cd smart-agriculture-monitoring-system
```

## Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶ Running the Project

## Start Simulator

```bash
python -m app.live_simulator
```

This generates real-time sensor readings.

---

## Launch Dashboard

```bash
streamlit run dashboard/dashboard.py
```

Open:

```text
http://localhost:8501
```

---

# 📈 Sample Sensor Data

| Timestamp           | Soil Moisture | Temperature | Humidity | Water Level | Pump |
| ------------------- | ------------- | ----------- | -------- | ----------- | ---- |
| 2026-06-01 10:00:00 | 45            | 29          | 60       | 80          | OFF  |
| 2026-06-01 10:00:05 | 32            | 33          | 58       | 78          | ON   |
| 2026-06-01 10:00:10 | 28            | 36          | 55       | 75          | ON   |

---

# 🧠 Business Value

This system can help:

### Farmers

* Monitor crops remotely
* Reduce water wastage
* Improve crop productivity

### Greenhouse Operators

* Maintain optimal environmental conditions

### Agritech Startups

* Build smart farming products

### Agriculture Companies

* Implement precision agriculture solutions

---

# 📚 Learning Outcomes

Through this project, I learned:

* IoT System Design
* Smart Farming Concepts
* Real-Time Data Monitoring
* Dashboard Development
* Data Analytics
* Alert Management Systems
* Python Application Development
* Git & GitHub Workflow
* Industry-Level Project Structuring

---

# 🔮 Future Enhancements

* MQTT Integration
* Multi-Farm Monitoring
* AI-Based Crop Recommendation
* Weather API Integration
* Predictive Irrigation
* Database Integration (PostgreSQL)
* Mobile Application
* Cloud Deployment
* AWS IoT Core Integration
* Azure FarmBeats Integration

---

# 👩‍💻 Author

**Shweta Singh**

Electronics and Computer Science Student | IoT Enthusiast | Python Developer | Data Analytics Learner

---

# ⭐ If you found this project useful

Please consider giving the repository a **Star ⭐** and sharing your feedback.
