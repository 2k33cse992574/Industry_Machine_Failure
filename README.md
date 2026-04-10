# Industrial Predictive Maintenance: Machine Failure Classifier

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![Industrial AI](https://img.shields.io/badge/Industry%204.0-Predictive%20Maintenance-critical?style=for-the-badge)

**Industry Machine Failure Classifier** is a specialized machine learning application aimed at reducing downtime in manufacturing environments. By analyzing sensor telemetry data (including temperature, pressure, vibration, and energy consumption), the system identifies potential machine failures before they occur and categorizes the type of fault.

## ✨ Core Features

- **Multi-Class Fault Detection:** Specifically identifies various failure modes:
  - **Electrical Fault**
  - **Pressure Drop**
  - **Overheating**
  - **Vibration Issue**
  - **Normal Operation**
- **Sensor Data Integration:** Processes 11 distinct industrial features, including predicted remaining life and anomaly flags.
- **Downtime Mitigation:** Designed to assist maintenance teams in making data-driven decisions for proactive repairs.
- **Easy-to-use Interface:** A web portal for manual telemetry input and instant failure diagnosis.

## 🛠️ Tech Stack

- **Backend:** Python, Flask.
- **Modeling:** Machine learning model (via `model.pkl`) and normalization (`scaler.pkl`).
- **Data:** NumPy, Pickle.
- **Frontend:** HTML, CSS templates for diagnostic visualization.

## 🚀 Getting Started

### Prerequisites
- Python 3.x

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/2k33cse992574/Industry_Machine_Failure.git
   cd Industry_Machine_Failure
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```
   *The diagnostics portal will be active at `http://localhost:5000`.*

## 📝 License
This project is open-source.
