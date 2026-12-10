# ⚙️ Predictive Maintenance AI

An end-to-end Machine Learning project that predicts potential machine failures using industrial sensor data and provides an interactive dashboard for real-time risk assessment.

![Dashboard Preview](assets/predictive_maintenance_dashboard.png)

## 🚀 Project Overview

Unexpected machine failures can cause production downtime and increased maintenance costs.

This project explores predictive maintenance using sensor readings to identify possible machine failure risks before they occur.

Built using the **UCI AI4I 2020 Predictive Maintenance Dataset**, the project includes data analysis, machine learning model development, model evaluation, and an interactive Streamlit dashboard.

## 📊 Dataset

- **Dataset:** UCI AI4I 2020 Predictive Maintenance Dataset
- **Records:** 10,000
- **Features:** 14 columns
- **Target:** Machine Failure

### Sensor Parameters
- Air Temperature
- Process Temperature
- Rotational Speed
- Torque
- Tool Wear

## 🧠 Machine Learning Models

Two classification models were developed and compared:

1. Random Forest Classifier
2. Logistic Regression

### Model Evaluation
- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix
- Feature Importance
- Prediction Threshold Analysis

Random Forest was used as the prediction model in the interactive dashboard.

## 📈 Dashboard Features

- Interactive sensor input sliders
- Adjustable failure alert threshold
- Machine failure probability prediction
- Normal / failure-risk alerts
- Dataset statistics and visualizations
- Feature importance visualization
- Failure distribution analysis

## 🛠️ Technologies Used

- Python 3.11
- Pandas & NumPy
- Scikit-learn
- Matplotlib & Seaborn
- Plotly
- Streamlit
- Joblib
- Jupyter Notebook

## 📁 Project Structure

```text
Predictive-Maintenance-AI/
│
├── assets/
│   └── predictive_maintenance_dashboard.png
├── data/
├── notebooks/
├── reports/
├── src/
│   ├── __init__.py
│   └── train.py
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

The dataset and trained model files are excluded from Git and must be placed in their respective local folders before running the dashboard.

## 💻 Installation & Setup

Clone the repository:

```bash
git clone https://github.com/raghavsomani617-commits/Predictive-Maintenance-AI.git
cd Predictive-Maintenance-AI
```

Create a virtual environment:

```bash
python3.11 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Place the dataset and trained Random Forest model in:

```text
data/ai4i2020.csv
models/random_forest.joblib
```

Run the dashboard:

```bash
streamlit run app.py
```


## 👨‍💻 Author

**Raghav Somani**

B.Tech – Robotics and Artificial Intelligence

Interested in Artificial Intelligence, Machine Learning, and Robotics.
