import streamlit as st
import pandas as pd
import joblib

# Load the saved ML model
model = joblib.load('placement/placement_model.pkl')

# Application title
st.title("Student Placement Predictor")

st.write("Enter the required details below to fetch the status of your placement:")

# Get inputs from the user
hours = st.slider(
    "Study Hours",
    min_value=0.0,
    max_value=18.0,
    value=7.0
)

attendance = st.slider(
    "Attendance",
    min_value=0,
    max_value=100,
    value=75
)

aptitude = st.slider(
    "Aptitude Score",
    min_value=0.0,
    max_value=100.0,
    value=65.0
)

# Prediction button
if st.button("Predict Placement"):

    input_data = pd.DataFrame({
        'Study_Hours': [hours],
        'Attendance': [attendance],
        'Aptitude_Score': [aptitude]
    })

    prediction = model.predict(input_data)[0]
    result = "Placed" if prediction == 1 else "Not Placed"
    probability = model.predict_proba(input_data)[0]

    st.success(f"The student is to be:- {result}")

    
