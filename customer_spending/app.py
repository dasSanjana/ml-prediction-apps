import streamlit as st
import pandas as pd
import joblib

# Load the saved ML model
model = joblib.load('customer_spending/customer_knn_model.pkl')

# Application title
st.title("Customer Spending Category Prediction")

st.write("Enter the required details below:")

# Get inputs from the user
income = st.number_input(
    "Annual Income",
    min_value=0.0,
    max_value=100.0,
    value=20.0
)

score = st.number_input(
    "Kilometers Driven",
    min_value=0.0,
    max_value=82.0,
    value=45.0
)


# Prediction button
if st.button("Predict Customer's Spending Category"):

    input_data = pd.DataFrame({
        'Annual_Income': [income],
        'Spending_Score': [score],
    })

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0]

    st.success(f"Predicted Spending Category: {prediction}")

    st.subheader("Prediction Probabilities")

    for category, probability in zip(model.classes_, probability):
        st.write(f"{category}: {probability * 100:.2f}%")
