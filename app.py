import streamlit as st
import pandas as pd
import joblib

# Load model and columns
model = joblib.load("salary_model.pkl")
model_columns = joblib.load("model_columns.pkl")

st.title("Salary Prediction System")

st.write("Enter employee details to predict salary")

# Input fields
education = st.selectbox(
    "Education Level",
    ["High School", "Bachelor", "Master", "PhD"]
)

location = st.selectbox(
    "Location",
    ["Urban", "Suburban", "Rural"]
)

job_title = st.selectbox(
    "Job Title",
    ["Manager", "Director", "Analyst"]
)

gender = st.selectbox(
    "Gender",
    ["Male", "Female"]
)

age = st.number_input("Age", min_value=18, max_value=70, value=25)
experience = st.number_input("Years of Experience", min_value=0, max_value=40, value=1)

# Predict button
if st.button("Predict Salary"):

    # Create dataframe with all columns
    data = pd.DataFrame(columns=model_columns)
    data.loc[0] = 0

    # Fill numerical values
    if "Age" in data.columns:
        data["Age"] = age

    if "Experience" in data.columns:
        data["Experience"] = experience

    # Fill categorical encoded values
    edu_col = f"Education_{education}"
    loc_col = f"Location_{location}"
    job_col = f"Job_Title_{job_title}"
    gender_col = f"Gender_{gender}"

    if edu_col in data.columns:
        data[edu_col] = 1

    if loc_col in data.columns:
        data[loc_col] = 1

    if job_col in data.columns:
        data[job_col] = 1

    if gender_col in data.columns:
        data[gender_col] = 1

    # Predict
    prediction = model.predict(data)

    st.success(f"Predicted Salary: ${prediction[0]:,.2f}")