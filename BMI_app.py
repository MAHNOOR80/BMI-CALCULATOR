import streamlit as st

# MUST be FIRST Streamlit command
st.set_page_config(page_title="BMI Calculator", page_icon="⚖️")

# ---------------------- CUSTOM LUXURY UI CSS ----------------------
custom_css = """
<style>

@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600;700&family=Poppins:wght@300;400;500;600&display=swap');

body, .main {
    background: #000000 !important;
    font-family: 'Poppins', sans-serif;
}

/* Title */
h1 {
    color: #f5d376 !important;
    font-family: 'Orbitron', sans-serif;
    text-shadow: 0px 0px 8px rgba(255, 215, 100, 0.6);
}

/* Gold subtle accents */
.stSelectbox, .stNumberInput, .stButton button {
    border-radius: 18px;
}

/* Input fields — glassmorphism */
div[data-baseweb="select"],
.stNumberInput input {
    background: rgba(255, 255, 255, 0.06) !important;
    backdrop-filter: blur(15px) !important;
    border: 1px solid rgba(255, 215, 100, 0.15) !important;
    color: #e8e8e8 !important;
}

.stNumberInput label, .stSelectbox label {
    color: #e0e0e0 !important;
}

/* Button – cyan glow */
.stButton button {
    background: linear-gradient(135deg, #0affff33, #00e1ff11) !important;
    border: 1px solid #00f3ff55 !important;
    color: #00eaff !important;
    font-weight: 600;
    transition: 0.3s ease-in-out;
    box-shadow: 0px 0px 12px #00eaff55;
}

.stButton button:hover {
    box-shadow: 0px 0px 22px #00eaffaa;
    transform: scale(1.04);
}

/* BMI results card glow */
.stAlert {
    background: rgba(255, 255, 255, 0.08) !important;
    border-left: 4px solid #f5d376 !important;
    color: #e8e8e8 !important;
    backdrop-filter: blur(20px);
}

/* Table */
table {
    color: #f5d376 !important;
    font-size: 16px;
}

thead {
    color: #00f3ff !important;
}

/* Smooth micro-animations */
* {
    transition: 0.25s ease;
}
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)
# -------------------------------------------------------------------

st.title(" 💪 BMI CALCULATOR")
st.write("Calculate your **Body Mass Index (BMI)** and understand your health category.")

# Select weight and height units
weight_unit = st.selectbox("Select your weight unit", ["Kilogram (kg)", "Pounds (lbs)"])
height_unit = st.selectbox("Select Your height unit", ["Meters (m)", "Centimeters (cm)"])

# Input weight
if weight_unit == "Kilogram (kg)":
    weight = st.number_input("Enter Your Weight (kg)", min_value=1.0, format="%.2f")
else:
    weight = st.number_input("Enter Your Weight (lbs)", min_value=1.0, format="%.2f")
    weight = weight * 0.453592  # Convert lbs to kg  

# Input height
if height_unit == "Meters (m)":
    height = st.number_input("Enter Your Height (m)", min_value=0.1, format="%.2f")
else:
    height = st.number_input("Enter Your Height (cm)", min_value=10.0, format="%.2f")  # Minimum 10 cm to avoid errors
    height = height / 100  # Convert cm to meters

# Calculate BMI
if st.button("Calculate BMI"):
    if height > 0 and weight > 0:
        bmi = weight / (height ** 2)
        st.success(f" 📊 Your BMI is : {bmi:.2f}")

        # Correct BMI classification
        if bmi < 18.5:
            st.warning(" ⚠️ You are **Underweight**.")
        elif 18.5 <= bmi < 24.9:
            st.success("✅ You have a **Normal weight**. Keep it up!")
        elif 25 <= bmi < 29.9:
            st.warning("⚠️ You are **Overweight**. Consider a healthier lifestyle.")
        else:
            st.error("🚨 You are **Obese**. It's important to take action for your health.")
    else:
        st.error("❌ Please enter valid values for weight and height.")

# BMI Category Table
st.subheader("📌 BMI Categories:")
st.markdown("""
| BMI Range       | Category         |
|----------------|----------------|
| **Below 18.5** | Underweight     |
| **18.5 - 24.9** | Normal weight  |
| **25 - 29.9** | Overweight      |
| **30 and above** | Obese         |
""")
