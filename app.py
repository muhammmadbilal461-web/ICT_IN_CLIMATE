import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page Configuration
st.set_page_config(
    page_title="Carbon Footprint Calculator",
    page_icon="🌍",
    layout="centered"
)

# Title
st.title("🌍 Carbon Footprint Calculator")
st.write("Calculate your carbon emissions from electricity, petrol, and travel.")

# User Inputs
st.header("Enter Your Data")

electricity = st.number_input(
    "Electricity Usage (kWh)",
    min_value=0.0,
    value=0.0,
    step=1.0
)

petrol = st.number_input(
    "Petrol Usage (Liters)",
    min_value=0.0,
    value=0.0,
    step=1.0
)

travel = st.number_input(
    "Travel Distance (km)",
    min_value=0.0,
    value=0.0,
    step=1.0
)

# Button
if st.button("Calculate Emissions"):

    # Calculations
    electricity_co2 = electricity * 0.92
    petrol_co2 = petrol * 2.31
    travel_co2 = travel * 0.12

    total_co2 = electricity_co2 + petrol_co2 + travel_co2

    # Result
    st.success(f"Total Carbon Emission: {total_co2:.2f} kg CO₂")

    # Data Table
    data = {
        "Source": ["Electricity", "Petrol", "Travel"],
        "CO2 Emission (kg)": [
            electricity_co2,
            petrol_co2,
            travel_co2
        ]
    }

    df = pd.DataFrame(data)

    st.subheader("Emission Breakdown")
    st.dataframe(df)

    # Pie Chart
    fig, ax = plt.subplots()

    ax.pie(
        df["CO2 Emission (kg)"],
        labels=df["Source"],
        autopct="%1.1f%%"
    )

    ax.set_title("Carbon Emission Sources")

    st.pyplot(fig)

    # Suggestions
    st.subheader("🌱 Suggestions")

    if total_co2 < 50:
        st.info("Great! Your carbon footprint is low.")
    elif total_co2 < 150:
        st.warning("Try reducing electricity and fuel usage.")
    else:
        st.error("High carbon emission detected. Consider eco-friendly alternatives.")
