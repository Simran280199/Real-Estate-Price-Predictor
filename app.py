import streamlit as st
import pandas as pd
import joblib
import base64
import os

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Real Estate Price Predictor",
    page_icon="🏠",
    layout="centered"
)


# ---------------- BACKGROUND FUNCTION ----------------
def set_bg():
    import base64
    import os

    # get current file folder (very important for streamlit cloud)
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    img_path = os.path.join(BASE_DIR, "assets", "image.png")

    if not os.path.exists(img_path):
        st.warning("Background image not found → " + img_path)
        return

    with open(img_path, "rb") as f:
        encoded = base64.b64encode(f.read()).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/png;base64,{encoded}");
            background-size: cover;
            background-attachment: fixed;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )


# APPLY BACKGROUND
# ---------------- AUTO BACKGROUND DETECTION ----------------
def auto_background():
    folder = "assets"
    if not os.path.exists(folder):
        return None

    for file in os.listdir(folder):
        if file.lower().endswith((".png", ".jpg", ".jpeg")):
            return os.path.join(folder, file)

    return None

bg = auto_background()

if bg:
    set_bg(bg)
else:
    st.warning("No background image found in assets folder")



# ---------------- LOAD MODEL ----------------
@st.cache_resource
def load_model():
    try:
        model = joblib.load("model.pkl")
        columns = joblib.load("columns.pkl")
        return model, columns
    except Exception as e:
        st.error("Model files missing or corrupted.")
        st.stop()

model, columns = load_model()


# ---------------- HEADER ----------------
st.markdown("""
<div class="glass">
<h1 style='text-align:center;color:white;'>🏠 Real Estate Price Predictor</h1>
<p style='text-align:center;color:#dddddd;'>AI Powered Property Valuation</p>
</div>
""", unsafe_allow_html=True)

st.write("")


# ---------------- INPUT FORM ----------------
with st.container():

    st.markdown('<div class="glass">', unsafe_allow_html=True)

    area = st.number_input("Area (sqft)", 200, 10000, 1000)

    bhk = st.selectbox("BHK", [1,2,3,4,5])

    bath = st.selectbox("Bathrooms", [1,2,3,4,5])

    location = st.selectbox("Location", columns)

    predict = st.button("Predict Price")

    st.markdown('</div>', unsafe_allow_html=True)


# ---------------- PREDICTION ----------------
if predict:
    try:
        input_data = pd.DataFrame([[area, bhk, bath, location]],
                                  columns=["total_sqft", "bhk", "bath", "location"])

        price = model.predict(input_data)[0]

        st.markdown(f"""
        <div class="glass">
        <h2 style='text-align:center;color:#00ffae;'>Estimated Price</h2>
        <h1 style='text-align:center;color:white;'>₹ {price:,.2f} Lakhs</h1>
        </div>
        """, unsafe_allow_html=True)

    except Exception as e:
        st.error("Prediction failed. Check model input format.")
