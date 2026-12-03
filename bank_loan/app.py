import streamlit as st
import pandas as pd
import joblib

# Load the saved ML model
model = joblib.load('bank_loan/bank_loan_model.pkl')

# Application title
st.title("Bank Loan Prediction")

st.write("Enter Loan Applicant details below:")

# Get inputs from the user
income = st.number_input(
    "Income",
    min_value=0.0,
    max_value=1000000.0,
    value=25000.0
)

credits = st.number_input(
    "Credit Score",
    min_value=0.0,
    max_value=1000.0,
    value=750.0
)

loan_amt = st.number_input(
    "Loan Amount",
    min_value=0.0,
    max_value=3000000.0,
    value=15000000.0
)

# Prediction button
if st.button("Predict Result"):

    input_data = pd.DataFrame({
        'Study_Hours': [income],
        'Credit_Score': [credits],
        'Loan_Amount': [loan_amt]
    })

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0]

    if prediction == 1:
        st.success("Prediction: LOAN APPROVED")
    else:
        st.error("Prediction: LOAN NOT APPROVED")

    st.write(
        "Estimated probability of passing:",
        f"{probability[1] * 100:.2f}%"
    )
