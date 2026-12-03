import streamlit as st
import pandas as pd
import joblib

# Load the saved ML model
model = joblib.load('student_shortlist/student_shortlist_model.pkl')

# Application title
st.title("Student Shortlist Prediction")

st.write("Enter student details below:")

# Get inputs from the user
aptitude = st.number_input(
    "Aptitude Score",
    min_value=0.0,
    max_value=100.0,
    value=55.0
)

communication = st.number_input(
    "Communication Score",
    min_value=0.0,
    max_value=100.0,
    value=75.0
)

# Prediction button
if st.button("Predict Result"):

    input_data = pd.DataFrame({
        'Aptitude_Score': [aptitude],
        'Communication_Score': [communication]
    })

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0]

    if prediction == 1:
        st.success("Prediction: SHORTLISTED")
    else:
        st.error("Prediction: NOT SHORTLISTED")

    st.write(
        "Estimated probability of passing:",
        f"{probability[1] * 100:.2f}%"
    )
