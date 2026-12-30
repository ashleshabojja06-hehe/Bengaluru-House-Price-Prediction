import streamlit as st
import pandas as pd
import joblib

# Load trained model and feature columns
model = joblib.load("house_price_model.pkl")
model_columns = joblib.load("model_columns.pkl")

# Page configuration
st.set_page_config(
    page_title="Bengaluru House Price Prediction",
    page_icon="🏠"
)

st.title("🏠 Bengaluru House Price Prediction")
st.write("Predict house prices in Bengaluru using Machine Learning.")

# Get available locations from training columns
locations = [
    col.replace("location_", "", 1)
    for col in model_columns
    if col.startswith("location_")
]

# User inputs
st.subheader("Enter House Details")

location = st.selectbox("Select Location", locations)

total_sqft = st.number_input(
    "Total Square Feet",
    min_value=300,
    max_value=10000,
    value=1200,
    step=1,
    format="%d"
)

bhk = st.number_input("BHK", min_value=1, max_value=20, value=2)

bath = st.number_input("Bathrooms", min_value=1, max_value=20, value=2)

balcony = st.number_input("Balconies", min_value=0, max_value=5, value=1)

# Prediction button
if st.button("Predict House Price"):

    input_data = pd.DataFrame(
        [[0] * len(model_columns)],
        columns=model_columns
    )

    input_data.loc[0, "total_sqft"] = total_sqft
    input_data.loc[0, "bhk"] = bhk
    input_data.loc[0, "bath"] = bath
    input_data.loc[0, "balcony"] = balcony

    location_column = "location_" + location

    if location_column in model_columns:
        input_data.loc[0, location_column] = 1

    prediction = model.predict(input_data)[0]

    st.success(f"Estimated House Price: ₹{prediction:.2f} Lakhs")