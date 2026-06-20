import streamlit as st
import pandas as pd
import joblib

model = joblib.load("heart_model.pkl")
scaler = joblib.load("scaler.pkl")

st.title("❤️ Heart Disease Prediction")

Age = st.slider("Age", 20, 100, 40)

sex = st.selectbox(
    "Sex",
    ["Male", "Female"]
)
RestingBP = st.slider("Resting Blood Pressure", 80, 200, 120)

Cholesterol = st.slider("Cholesterol", 100, 400, 200)

FastingBS = st.slider("Fasting Blood Sugar", 0, 1, 0)

MaxHR = st.slider("Maximum Heart Rate", 60, 220, 150)

Oldpeak = st.slider("Oldpeak", 0.0, 6.0, 1.0)

cp = st.selectbox(
    "Chest Pain Type",
    ["ASY", "ATA", "NAP", "TA"]
)

ecg = st.selectbox(
    "Resting ECG",
    ["LVH", "Normal", "ST"]
)

slope = st.selectbox(
    "ST Slope",
    ["Down", "Flat", "Up"]
)

angina = st.selectbox(
    "Exercise Induced Angina",
    ["N", "Y"]
)


if st.button("Predict"):

    input_data = {
        "Age": Age,
        "is_male": 1 if sex == "Male" else 0,
        "RestingBP": RestingBP,
        "Cholesterol": Cholesterol,
        "FastingBS": FastingBS,
        "MaxHR": MaxHR,
        "Oldpeak": Oldpeak,

        "ChestPainType_ATA": 1 if cp == "ATA" else 0,
        "ChestPainType_NAP": 1 if cp == "NAP" else 0,
        "ChestPainType_TA": 1 if cp == "TA" else 0,

        "RestingECG_Normal": 1 if ecg == "Normal" else 0,
        "RestingECG_ST": 1 if ecg == "ST" else 0,

        "ST_Slope_Flat": 1 if slope == "Flat" else 0,
        "ST_Slope_Up": 1 if slope == "Up" else 0,

        "ExerciseAngina_Y": 1 if angina == "Y" else 0
    }

    input_df = pd.DataFrame([input_data])

    scaled_input = scaler.transform(input_df)

    prediction = model.predict(scaled_input)[0]

    if prediction == 1:
        st.error("⚠️ Heart Disease Detected")
    else:
        st.success("✅ No Heart Disease")