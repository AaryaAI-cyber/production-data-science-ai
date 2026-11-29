
import gradio as gr, pandas as pd, joblib
model = joblib.load("house_model.pkl")
def predict(area, beds, age, dist, loc):
    row = pd.DataFrame([{"area_sqft": area, "bedrooms": beds, "age_years": age, "dist_city_km": dist, "location": loc}])
    return f"₹{model.predict(row)[0]:.1f} lakhs"
gr.Interface(predict,
    [gr.Slider(500, 3500, value=1500, label="Area"), gr.Slider(1, 5, step=1, value=3, label="Bedrooms"),
     gr.Slider(0, 40, value=5, label="Age"), gr.Slider(1, 25, value=8, label="Distance km"),
     gr.Dropdown(["Urban", "Suburban", "Rural"], value="Urban")],
    "text", title="House Price Predictor").launch()
