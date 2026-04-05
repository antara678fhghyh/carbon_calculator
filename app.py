import streamlit as st
import pandas as pd

# Page config
st.set_page_config(page_title="Carbon Calculator", page_icon="🌍", layout="wide")

# Custom CSS (THIS makes it look premium)
st.markdown("""
<style>
body {
    background-color: #0e1117;
}
.main {
    background-color: #0e1117;
}
h1, h2, h3 {
    color: #00ffcc;
}
.stButton>button {
    background-color: #00ffcc;
    color: black;
    border-radius: 10px;
    padding: 10px;
    font-weight: bold;
}
.stMetric {
    background-color: #1c1f26;
    padding: 10px;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# Title
st.title("🌍 Carbon Footprint Calculator")
st.markdown("### 🌱 Track. Reduce. Sustain.")

st.divider()

# Layout
col1, col2 = st.columns(2)

with col1:
    st.subheader("⚡ Energy & Lifestyle")
    electricity = st.slider("Electricity (kWh/month)", 0, 500, 100)
    diet = st.radio("Diet Type", ["Vegetarian", "Non-Vegetarian"])

with col2:
    st.subheader("🚗 Transport & Waste")
    petrol = st.slider("Petrol (liters/month)", 0, 100, 20)
    waste = st.slider("Waste (kg/week)", 0, 20, 5)

st.divider()

# Button
if st.button("🚀 Calculate Carbon Footprint"):

    # Calculations
    electricity_co2 = electricity * 0.82
    petrol_co2 = petrol * 2.3
    food_co2 = 50 if diet == "Vegetarian" else 100
    waste_co2 = waste * 1.5

    total = electricity_co2 + petrol_co2 + food_co2 + waste_co2

    st.subheader("📊 Your Carbon Summary")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("⚡ Electricity", f"{electricity_co2:.1f} kg")
    c2.metric("🚗 Transport", f"{petrol_co2:.1f} kg")
    c3.metric("🍽 Food", f"{food_co2:.1f} kg")
    c4.metric("🗑 Waste", f"{waste_co2:.1f} kg")

    st.metric("🌍 Total CO₂", f"{total:.1f} kg")

    # Chart
    data = pd.DataFrame({
        "Category": ["Electricity", "Transport", "Food", "Waste"],
        "CO2": [electricity_co2, petrol_co2, food_co2, waste_co2]
    })

    st.subheader("📈 Emission Breakdown")
    st.bar_chart(data.set_index("Category"))

    # Suggestions
    st.subheader("💡 Smart Recommendations")

    if electricity > 200:
        st.warning("⚡ Reduce electricity usage (LEDs, unplug devices)")

    if petrol > 30:
        st.warning("🚗 Use public transport or carpool")

    if diet == "Non-Vegetarian":
        st.warning("🥩 Reduce meat consumption")

    if waste > 8:
        st.warning("🗑️ Reduce waste and recycle")

    # Final Status
    st.subheader("🌟 Your Status")

    if total < 100:
        st.success("🌿 Excellent! Low carbon footprint")
    elif total < 300:
        st.info("⚖️ Moderate footprint. Improve gradually")
    else:
        st.error("🔥 High footprint! Take action immediately")