import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
import base64

# --- PAGE CONFIG ---
st.set_page_config(page_title="Real Estate Predictor", layout="centered")

# --- BACKGROUND HELPER ---
def set_bg():
    # Looks for 'background.png' inside the 'assets' folder
    bg_path = os.path.join("assets", "background.png")
    if os.path.exists(bg_path):
        with open(bg_path, "rb") as f:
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

# --- LOAD ASSETS ---
try:
    model = joblib.load("model.pkl")
    columns = joblib.load("columns.pkl")
except Exception as e:
    st.error("Model files not found. Please run train.py first!")
    st.stop()

# --- UI ---
st.title("🏠 Property Price Predictor")
st.markdown("Enter details below to get an AI-estimated valuation.")

# Input fields
col1, col2 = st.columns(2)
with col1:
    area = st.number_input("Area (sqft)", min_value=300, max_value=10000, value=1200)
    bedrooms = st.selectbox("Bedrooms", [1, 2, 3, 4, 5, 6])

with col2:
    # Extract city list from the saved columns
    cities = [c.replace("city_", "") for c in columns if "city_" in c]
    location = st.selectbox("Location", sorted(cities))
    bathrooms = st.selectbox("Bathrooms", [1, 2, 3, 4, 5])

# --- PREDICTION LOGIC ---
if st.button("Predict Price"):
    # 1. Create a DataFrame with all columns set to 0
    input_df = pd.DataFrame(0, index=[0], columns=columns)
    
    # 2. Assign input values
    input_df['area_sqft'] = area
    input_df['bedrooms'] = bedrooms
    input_df['bathrooms'] = bathrooms
    
    # 3. Handle One-Hot Encoding for city
    city_col = f"city_{location}"
    if city_col in columns:
        input_df[city_col] = 1
    
    # 4. Predict
    prediction = model.predict(input_df)[0]
    
    # 5. Display
    st.success(f"### Estimated Price: ₹ {int(prediction):,}")