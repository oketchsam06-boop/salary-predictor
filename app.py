import streamlit as st
import joblib
import numpy as np

model = joblib.load('salary_model.pkl')

st.title("Employee Salary Predictor")

experience = st.number_input("Years of Experience")

education = st.selectbox(
    "Education Level",
    ["Diploma", "Bachelor", "Master", "PhD"]
)

job_role = st.selectbox(
    "Job Role",
    ["Software Engineer", "Data Analyst", "Teacher"]
)

if st.button("Predict Salary"):
    # Use the same encoding as training
    education_num = {
        "Diploma":0,
        "Bachelor":1,
        "Master":2,
        "PhD":3
    }[education]

    job_num = {
        "Software Engineer":0,
        "Data Analyst":1,
        "Teacher":2
    }[job_role]

    prediction = model.predict(
        [[experience, education_num, job_num]]
    )

    st.success(
        f"Predicted Salary: KES {prediction[0]:,.0f}"
    )