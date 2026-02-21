```python
import streamlit as st
import pandas as pd
import joblib
import os
import base64

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Real Estate Price Predictor", page_icon="🏠", layout="centered")


# ---------------- BACKGROUND IMAGE AUTO LOAD ----------------
def set_bg():
    folder = os.path.join(os.path.dirname(__file__), "assets")

    if not os.path.exists(folder):
        return

    images = [f for f in os.listdir(folder) if f.lower().endswith(("png","jpg","jpeg"))]
    if len(images) == 0:
        return

    path = os.path.join(folder, images[0])

    with open(path, "rb") as f:
        data = base64.b64encode(f.read()).decode()

    st.markdown(f"""
    <style>
    .stApp {{
        background-image: url("data:image/png;base64,{data}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}

    .glass {{
        background: rgba(0,0,0,0.55);
        padding: 25px;
        border-radius: 18px;
        backdrop-filter: blur(8px);
    }}
    </style>
    """, unsafe_allow_html=True)

set_bg()


# ---------------- LOAD MODEL ----------------
@st.cache_resource
def load_model():
    model = joblib.load("model.pkl")
    columns = joblib.load("columns.pkl")
    return model, columns

model, columns = load_model()


# ---------------- HEADER ----------------
st.markdown("""
<div class="glass">
<h1 style="text-align:center;color:white;">🏠 Real Estate Price Predictor</h1>
<p style="text-align:center;color:#dddddd;">AI Powered Property Valuation</p>
</div>
""", unsafe_allow_html=True)

st.write("")


# ---------------- USER INPUT ----------------
area = st.number_input("Area (sqft)", 300, 10000, 1000)
bedrooms = st.selectbox("Bedrooms", [1,2,3,4,5,6])
bathrooms = st.selectbox("Bathrooms", [1,2,3,4,5])
age = st.slider("Property Age (years)", 0, 30, 5)
metro = st.slider("Distance to Metro (km)", 0.1, 20.0, 2.0)
hospital = st.slider("Distance to Hospital (km)", 0.1, 20.0, 1.5)
mall = st.slider("Distance to Mall (km)", 0.1, 20.0, 3.0)
aqi = st.slider("Pollution AQI", 10, 400, 120)
parking = st.selectbox("Parking Available", [0,1])

# auto detect cities from training columns
cities = [c.replace("city_","") for c in columns if c.startswith("city_")]
city = st.selectbox("City", sorted(cities))


# ---------------- PREPARE INPUT ----------------
def prepare_input():
    data = dict.fromkeys(columns, 0)

    data["area_sqft"] = area
    data["bedrooms"] = bedrooms
    data["bathrooms"] = bathrooms
    data["age_years"] = age
    data["distance_metro_km"] = metro
    data["distance_hospital_km"] = hospital
    data["distance_mall_km"] = mall
    data["pollution_aqi"] = aqi
    data["parking"] = parking

    city_column = f"city_{city}"
    if city_column in data:
        data[city_column] = 1

    return pd.DataFrame([data])


# ---------------- PREDICT ----------------
if st.button("Predict Price"):
    try:
        input_df = prepare_input()
        prediction = model.predict(input_df)[0]
        st.success(f"Estimated Price: ₹ {int(prediction):,}")
    except Exception as e:
        st.error("Prediction failed")
        st.exception(e)
```
