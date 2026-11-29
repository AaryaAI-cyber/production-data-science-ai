
import streamlit as st, pandas as pd, joblib
st.set_page_config(page_title="House Price Predictor", page_icon="🏠")
st.title("🏠 House Price Predictor")
model = joblib.load("house_model.pkl")

area = st.slider("Area (sqft)", 500, 3500, 1500)
beds = st.number_input("Bedrooms", 1, 5, 3)
age = st.slider("Age (years)", 0, 40, 5)
dist = st.slider("Distance from city (km)", 1.0, 25.0, 8.0)
loc = st.selectbox("Location", ["Urban", "Suburban", "Rural"])

if st.button("Predict"):
    row = pd.DataFrame([{"area_sqft": area, "bedrooms": beds, "age_years": age, "dist_city_km": dist, "location": loc}])
    st.success(f"Estimated price: ₹{model.predict(row)[0]:.1f} lakhs")

st.subheader("Data explorer")
df = pd.read_csv("data/houses.csv")
st.dataframe(df.head(20)); st.bar_chart(df.groupby("location").price_lakhs.mean())
