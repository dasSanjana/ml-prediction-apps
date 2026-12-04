import streamlit as st
import pandas as pd
import joblib

# Load the saved ML model
model = joblib.load('car_price/car_price_model.pkl')

# Application title
st.title("Car Price Prediction")

st.write("Enter the required details below:")

# Get inputs from the user
age = st.number_input(
    "Car Age",
    min_value=0.0,
    max_value=11.0,
    value=5.0
)

kilometers = st.number_input(
    "Kilometers Driven",
    min_value=0.0,
    max_value=110000.0,
    value=750.0
)

mileage = st.number_input(
    "Mileage",
    min_value=0.0,
    max_value=3000000.0,
    value=15000000.0
)

# Prediction button
if st.button("Predict Result"):

    input_data = pd.DataFrame({
        'Car_Age': [age],
        'Kilometers_Driven': [kilometers],
        'Mileage': [mileage]
    })

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0]

    st.success(f"Estimated Value: ₹{prediction:,.2f}")

    st.write(
        "Estimated probability of passing:",
        f"{probability[1] * 100:.2f}%"
    )
