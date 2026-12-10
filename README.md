# Predictive Maintenance AI

A machine learning project that uses machine sensor data to predict the possibility of machine failure.

The project explores sensor readings, compares classification models, and provides a Streamlit dashboard to test different operating conditions.

## Project Overview

Unexpected machine failures can lead to production delays and maintenance costs. Predictive maintenance uses machine data to identify possible failure risks before they occur.

This project uses the AI4I 2020 Predictive Maintenance Dataset to build and test a machine failure classification system.

## Dataset

- **Source:** UCI AI4I 2020 Predictive Maintenance Dataset
- **Records:** 10,000
- **Features:** 14 columns
- **Target:** Machine failure (`Machine failure`)

The dataset contains machine operating information such as:

- Air temperature
- Process temperature
- Rotational speed
- Torque
- Tool wear

The dataset is synthetic and intended for research and experimentation.

## Work Completed

- Explored the dataset and checked data quality.
- Analysed machine failure distribution and sensor readings.
- Prepared sensor features for model training.
- Trained and compared Random Forest and Logistic Regression classifiers.
- Evaluated models using accuracy, precision, recall, F1-score and confusion matrices.
- Studied feature importance.
- Tested different prediction thresholds.
- Saved trained models for reuse.
- Developed an interactive Streamlit dashboard.

## Models

Two classification algorithms were tested:

1. Random Forest Classifier
2. Logistic Regression

The models were evaluated with a focus on identifying machine failures, including the effect of class imbalance.

## Dashboard

The Streamlit dashboard allows users to:

- Enter machine sensor readings.
- Adjust the prediction threshold.
- View the estimated failure probability.
- See a machine failure risk alert.
- Explore dataset statistics and visualisations.

## Technologies Used

- Python 3.11
- Pandas and NumPy
- Scikit-learn
- Matplotlib and Seaborn
- Joblib
- Streamlit
- Plotly
- Jupyter Notebook

## Project Structure

```text
Predictive-Maintenance-AI/
│
├── data/
│   └── ai4i2020.csv
│
├── models/
│   ├── random_forest.joblib
│   └── logistic_regression.joblib
│
├── notebooks/
├── reports/
├── src/
│   ├── __init__.py
│   └── train.py
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup

Clone the repository:

```bash
git clone https://github.com/raghavsomani617-commits/Predictive-Maintenance-AI.git

cd Predictive-Maintenance-AI
```

Create and activate a virtual environment:

```bash
python3.11 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Dashboard

The dashboard expects the dataset and trained Random Forest model at these locations:

```text
data/ai4i2020.csv
models/random_forest.joblib
```

These files are kept out of the Git repository. Place the corresponding local files in these folders before running:

```bash
streamlit run app.py
```

## Limitations

- The dataset is synthetic and does not represent actual factory operating records.
- Predictions are estimates based on the available training data.
- A predicted failure risk is not confirmation that a machine will fail.
- Real-world use would require testing with actual industrial data.

## Author

**Raghav Somani**

B.Tech – Robotics and Artificial Intelligence
