import streamlit as st
import pandas as pd
import joblib

# Load the saved ML model
model = joblib.load('electricity_bill/electricity_bill_model.pkl')

# Application title
st.title("Electricity Bill Prediction")

st.write("Enter the required details below:")

# Get inputs from the user
occup = st.number_input(
    "Occupants",
    min_value=0.0,
    max_value=5.0,
    value=2.0
)

units = st.number_input(
    "Units Consumed",
    min_value=0.0,
    max_value=500.0,
    value=350.0
)

appliance = st.number_input(
    "Appliances",
    min_value=0.0,
    max_value=20.0,
    value=10.0
)

# Prediction button
if st.button("Predict Result"):

    input_data = pd.DataFrame({
        'Occupants': [occup],
        'Units_Consumed': [units],
        'Appliances': [appliance]
    })

    prediction = model.predict(input_data)[0]
    

    st.success(f"Estimated Value: ₹{prediction:,.2f}")
