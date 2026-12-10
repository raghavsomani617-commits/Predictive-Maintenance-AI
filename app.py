import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Predictive Maintenance AI",
    page_icon="⚙️",
    layout="wide"
)

st.title("⚙️ Predictive Maintenance AI")
st.caption("Machine Failure Prediction and Sensor Intelligence Dashboard")

DATA_PATH = Path("data/ai4i2020.csv")
MODEL_PATH = Path("models/random_forest.joblib")

if not DATA_PATH.exists() or not MODEL_PATH.exists():
    st.error("Dataset or trained model not found. Check project files.")
    st.stop()

df = pd.read_csv(DATA_PATH)
model = joblib.load(MODEL_PATH)

features = [
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]"
]

st.sidebar.header("Machine Sensor Readings")

air = st.sidebar.slider("Air Temperature (K)", 295.0, 305.0, 300.0)
process = st.sidebar.slider("Process Temperature (K)", 305.0, 314.0, 310.0)
speed = st.sidebar.slider("Rotational Speed (rpm)", 1100, 2900, 1500)
torque = st.sidebar.slider("Torque (Nm)", 3.0, 80.0, 40.0)
wear = st.sidebar.slider("Tool Wear (min)", 0, 255, 100)

threshold = st.sidebar.slider(
    "Failure Alert Threshold",
    0.10, 0.90, 0.50, 0.05
)

input_data = pd.DataFrame([[
    air, process, speed, torque, wear
]], columns=features)

probability = model.predict_proba(input_data)[0][1]
prediction = int(probability >= threshold)

st.subheader("Machine Health Overview")

c1, c2, c3 = st.columns(3)

c1.metric("Total Machines", f"{len(df):,}")
c2.metric("Failure Rate", f"{df['Machine failure'].mean()*100:.2f}%")
c3.metric("Selected Failure Probability", f"{probability*100:.2f}%")

st.divider()

st.subheader("Live Machine Failure Prediction")

if prediction == 1:
    st.error("⚠️ FAILURE RISK DETECTED — Machine requires inspection.")
else:
    st.success("✅ NORMAL — No failure alert at the selected threshold.")

st.progress(float(probability))
st.write(f"Failure probability: **{probability*100:.2f}%**")
st.caption("This is a model prediction, not a confirmed machine failure.")

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("Failure Type Distribution")
    failure_types = ["TWF", "HDF", "PWF", "OSF", "RNF"]
    counts = df[failure_types].sum().sort_values(ascending=False)
    fig = px.bar(
        x=counts.index,
        y=counts.values,
        labels={"x": "Failure Type", "y": "Number of Cases"},
        title="Machine Failure Types"
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Normal vs Failed Machines")
    status = df["Machine failure"].value_counts().rename(
        index={0: "Normal", 1: "Failed"}
    )
    fig = px.pie(
        values=status.values,
        names=status.index,
        title="Machine Status Distribution"
    )
    st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("Sensor Feature Importance")

importance = pd.Series(
    model.feature_importances_,
    index=features
).sort_values(ascending=True)

fig = px.bar(
    x=importance.values,
    y=importance.index,
    orientation="h",
    labels={"x": "Importance", "y": "Sensor"},
    title="Random Forest Feature Importance"
)
st.plotly_chart(fig, use_container_width=True)

st.subheader("Dataset Preview")
st.dataframe(df.head(10), use_container_width=True)

st.caption("AI decision-support prototype | Verify alerts through human inspection.")
