import streamlit as st
import pandas as pd
import joblib

# Load the saved ML model
model = joblib.load('icecream_sales/icecream_sales_model.pkl')

# Application title
st.title("Icecream Sales Prediction")

st.write("Enter the required details below:")

# Get inputs from the user
temp = st.number_input(
    "Temperature",
    min_value=0.0,
    max_value=50.0,
    value=20.0
)

ad = st.number_input(
    "Advertisements",
    min_value=0.0,
    max_value=10.0,
    value=6.0
)


# Prediction button
if st.button("Predict Result"):

    input_data = pd.DataFrame({
        'Temperature': [temp],
        'Advertisements': [ad]
    })

    prediction = model.predict(input_data)[0]
    

    st.success(f"Estimated Sales Value: ₹{prediction:,.2f}")

   
