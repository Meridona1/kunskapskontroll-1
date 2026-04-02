
import streamlit as st
import pandas as pd
import joblib

# ---- Grundinställningar ----
st.set_page_config(page_title="Bilpris", layout="centered")
st.markdown("""
    <style>
        h1 {
            color: #0d6efd !important;   /* Byt färg här */
            font-weight: 700;
            text-align: center;
        }
    </style>
""", unsafe_allow_html=True)

# ---- Blå rubrik ----
st.markdown("""
<style>
h1 {
    color: #0d6efd;   /* blå färg */
    text-align: center;
    font-weight: 600;
}
.label {
    font-weight: 500;
}
.result-box {
    background: #dbe7ff;
    padding: 15px;
    border-radius: 8px;
    margin-top: 20px;
    text-align: center;
    font-size: 20px;
    color: #0d47a1;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

# ---- Rubrik ----
st.markdown("<h1>Bilpris prediktion</h1>", unsafe_allow_html=True)

# ---- Ladda modell ----
model = joblib.load("car_price_model.joblib")

# ---- Formulär ----
st.write("Appen uppskattar bilpriset baserat på bilens specifikationer. Fyll i fälten nedan.")

col1, col2 = st.columns(2)

with col1:
    brand = st.text_input("Märke")
    model_name = st.text_input("Modell")
    year = st.number_input("Årsmodell", min_value=1980, max_value=2030, value=2020)
    engine_size = st.number_input("Motorstorlek (Liter)", min_value=0.5, max_value=10.0, value=1.6)

with col2:
    fuel_type = st.selectbox("Bränsletyp", ["Petrol", "Diesel", "Hybrid", "Electric"])
    transmission = st.selectbox("Växellåda", ["Manual", "Automatic"])
    mileage = st.number_input("Miltal", min_value=0, max_value=500000, value=100000)
    doors = st.number_input("Dörrar", min_value=2, max_value=5, value=4)
    owners = st.number_input("Tidigare ägare", min_value=1, max_value=10, value=1)

# ---- DataFrame ----
data = pd.DataFrame({
    "Brand": [brand],
    "Model": [model_name],
    "Year": [year],
    "Engine_Size": [engine_size],
    "Fuel_Type": [fuel_type],
    "Transmission": [transmission],
    "Mileage": [mileage],
    "Doors": [doors],
    "Owner_Count": [owners]
})

# ---- Prediktion ----
if st.button("Beräkna pris"):
    pred = model.predict(data)[0]
    st.markdown(f"<div class='result-box'>Uppskattat pris: {pred:,.0f} kr</div>", unsafe_allow_html=True)
