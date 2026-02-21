import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
import base64

st.set_page_config(page_title="Real Estate Price Predictor", page_icon="🏠")

# ---------------- BACKGROUND ----------------
def set_bg():
    folder = os.path.join(os.path.dirname(__file__), "assets")
    if not os.path.exists(folder):
        return

    images = [f for f in os.listdir(folder) if f.endswith(("png","jpg","jpeg"))]
    if not images:
        return

    path = os.path.join(folder, images[0])
    with open(path, "rb") as f:
        data = base64.b64encode(f.read()).decode()

    st.markdown(f"""
    <style>
    .stApp {{
        background-image: url("data:image/png;base64,{data}");
        background-size: cover;
    }}
    </style>
    """, unsafe_allow_html=True)

set_bg()

# ---------------- LOAD MODEL ----------------
model = joblib.load("model.pkl")
columns = joblib.load("columns.pkl")

st.title("🏠 Real Estate Price Predictor")
st.write("AI Powered Property Valuation")

# ---------------- INPUT ----------------
area = st.number_input("Area (sqft)", 300, 10000, 1000)
bedrooms = st.selectbox("Bedrooms", [1,2,3,4,5])
bathrooms = st.selectbox("Bathrooms", [1,2,3,4,5])

# only real city names from model
locations = [col.replace("city_","") for col in columns if col.startswith("city_")]
location = st.selectbox("Location", locations)

# ---------------- PREDICTION FUNCTION ----------------
def predict_price(area, bedrooms, bathrooms, location):

    x = np.zeros(len(columns))

    # numeric
    x[columns.get_loc("area_sqft")] = area
    x[columns.get_loc("bedrooms")] = bedrooms
    x[columns.get_loc("bathrooms")] = bathrooms

    # city one-hot
    city_col = "city_" + location
    if city_col in columns:
        x[columns.get_loc(city_col)] = 1

    return model.predict([x])[0]

# ---------------- BUTTON ----------------
if st.button("Predict Price"):
    try:
        price = predict_price(area, bedrooms, bathrooms, location)
        st.success(f"Estimated Price: ₹ {int(price):,}")
    except Exception as e:
        st.error("Prediction failed")
        st.exception(e)