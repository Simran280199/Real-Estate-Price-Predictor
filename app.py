import streamlit as st
import pandas as pd
import joblib
import base64

st.title("🏠 Real Estate Price Predictor")
st.write("Enter property details from the sidebar and click Predict.")

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Smart Property Valuation", layout="wide")

# ---------------- BLUR BACKGROUND ----------------
def set_bg(image_file):
    with open(image_file, "rb") as f:
        encoded = base64.b64encode(f.read()).decode()

    st.markdown(f"""
    <style>

    .stApp {{
        background: linear-gradient(rgba(0,0,0,0.55), rgba(0,0,0,0.55)),
        url("data:image/png;base64,{encoded}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}

    /* Glass cards */
    .glass {{
        background: rgba(255,255,255,0.08);
        backdrop-filter: blur(10px);
        padding: 30px;
        border-radius: 18px;
        box-shadow: 0px 8px 25px rgba(0,0,0,0.4);
    }}

    </style>
    """, unsafe_allow_html=True)

set_bg("assets/image.png")


# ---------------- LOAD MODEL ----------------
model = joblib.load("model.pkl")
columns = joblib.load("columns.pkl")

# ---------------- HEADER ----------------
st.markdown("<h1 style='text-align:center;color:white;'>🏠 Smart Property Valuation</h1>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align:center;color:#dcdcdc;'>AI Powered Real Estate Advisor</h4>", unsafe_allow_html=True)
st.write("")

# ---------------- SIDEBAR INPUT ----------------
st.sidebar.header("Property Details")

area = st.sidebar.number_input("Area (sqft)", 300, 5000, 1200)
bedrooms = st.sidebar.slider("Bedrooms", 1, 6, 3)
bathrooms = st.sidebar.slider("Bathrooms", 1, 5, 2)
age = st.sidebar.slider("Property Age", 0, 30, 5)

metro = st.sidebar.number_input("Distance to Metro (km)", 0.1, 10.0, 1.0)
hospital = st.sidebar.number_input("Distance to Hospital (km)", 0.1, 10.0, 1.5)
mall = st.sidebar.number_input("Distance to Mall (km)", 0.1, 10.0, 2.0)

aqi = st.sidebar.slider("Pollution AQI", 40, 300, 120)
parking = st.sidebar.selectbox("Parking", [0,1])

city = st.sidebar.selectbox("City", ["Delhi","Gurgaon","Noida","Faridabad","Ghaziabad"])

listed_price = st.sidebar.number_input("Seller Asking Price ₹", 0, 50000000, 0)

# ---------------- PREPARE INPUT ----------------
input_data = {
    "area_sqft": area,
    "bedrooms": bedrooms,
    "bathrooms": bathrooms,
    "age_years": age,
    "distance_metro_km": metro,
    "distance_hospital_km": hospital,
    "distance_mall_km": mall,
    "pollution_aqi": aqi,
    "parking": parking,
}

for col in columns:
    if "city_" in col:
        input_data[col] = 1 if col == f"city_{city}" else 0

input_df = pd.DataFrame([input_data])
input_df = input_df.reindex(columns=columns, fill_value=0)

# ---------------- PREDICTION ----------------
if st.sidebar.button("Predict Price"):

    predicted_price = model.predict(input_df)[0]

    col1, col2 = st.columns(2)

    # PRICE CARD
    with col1:
        st.markdown(f"""
        <div class="glass">
        <h2 style="color:#00FFA6">Estimated Price</h2>
        <h1 style="color:white">₹ {predicted_price:,.0f}</h1>
        </div>
        """, unsafe_allow_html=True)

    # INVESTMENT INSIGHT
    with col2:
        if listed_price > 0:

            diff = listed_price - predicted_price
            percent = (diff/predicted_price)*100

            if percent > 12:
                msg = f"🔴 Overpriced by {percent:.1f}%"
                color = "#ff5a5a"
            elif percent < -12:
                msg = f"🟢 Underpriced by {abs(percent):.1f}%"
                color = "#00ff9f"
            else:
                msg = "🟡 Fair Price"
                color = "#ffd166"

            st.markdown(f"""
            <div class="glass">
            <h2 style="color:{color}">Investment Insight</h2>
            <h2 style="color:white">{msg}</h2>
            </div>
            """, unsafe_allow_html=True)

            st.write("---")
st.write("App is running...")

