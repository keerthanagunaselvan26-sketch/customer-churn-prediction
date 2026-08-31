import streamlit as st
import pandas as pd
import joblib
import os

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)

# -----------------------------
# Load Model and Feature Columns
# -----------------------------
MODEL_PATH = "notebooks/tuned_random_forest_model.pkl"
FEATURE_PATH = "notebooks/feature_columns.pkl"

model = joblib.load(MODEL_PATH)
feature_columns = joblib.load(FEATURE_PATH)

# -----------------------------
# Title
# -----------------------------
st.title("📊 Customer Churn Prediction")
st.write("Predict whether a customer is likely to churn using Machine Learning.")

st.divider()

# -----------------------------
# Customer Information
# -----------------------------
st.subheader("Enter Customer Details")

col1, col2 = st.columns(2)

with col1:
    senior_citizen = st.selectbox(
        "Senior Citizen",
        [0, 1]
    )

    tenure = st.number_input(
        "Tenure (months)",
        min_value=0,
        max_value=100,
        value=12
    )

    monthly_charges = st.number_input(
        "Monthly Charges",
        min_value=0.0,
        value=70.0
    )

    total_charges = st.number_input(
        "Total Charges",
        min_value=0.0,
        value=800.0
    )

    num_admin_tickets = st.number_input(
        "Number of Admin Tickets",
        min_value=0,
        value=0
    )

    num_tech_tickets = st.number_input(
        "Number of Tech Tickets",
        min_value=0,
        value=0
    )

with col2:
    gender = st.selectbox(
        "Gender",
        ["Male", "Female"]
    )

    partner = st.selectbox(
        "Partner",
        ["Yes", "No"]
    )

    dependents = st.selectbox(
        "Dependents",
        ["Yes", "No"]
    )

    phone_service = st.selectbox(
        "Phone Service",
        ["Yes", "No"]
    )

    internet_service = st.selectbox(
        "Internet Service",
        ["Fiber optic", "DSL", "No"]
    )

    contract = st.selectbox(
        "Contract",
        ["Month-to-month", "One year", "Two year"]
    )

    payment_method = st.selectbox(
        "Payment Method",
        [
            "Electronic check",
            "Mailed check",
            "Credit card (automatic)",
            "Bank transfer (automatic)"
        ]
    )

    online_security = st.selectbox(
        "Online Security",
        ["Yes", "No", "No internet service"]
    )

# -----------------------------
# Prediction
# -----------------------------
if st.button("🔮 Predict Churn", type="primary"):

    # Create empty dataframe with all expected features
    input_data = pd.DataFrame(
        0,
        index=[0],
        columns=feature_columns
    )

    # Numerical features
    input_data["SeniorCitizen"] = senior_citizen
    input_data["tenure"] = tenure
    input_data["MonthlyCharges"] = monthly_charges
    input_data["TotalCharges"] = total_charges
    input_data["numAdminTickets"] = num_admin_tickets
    input_data["numTechTickets"] = num_tech_tickets

    # Categorical features
    if gender == "Male":
        input_data["gender_Male"] = 1

    if partner == "Yes":
        input_data["Partner_Yes"] = 1

    if dependents == "Yes":
        input_data["Dependents_Yes"] = 1

    if phone_service == "Yes":
        input_data["PhoneService_Yes"] = 1

    # Internet Service
    if internet_service == "Fiber optic":
        input_data["InternetService_Fiber optic"] = 1
    elif internet_service == "No":
        input_data["InternetService_No"] = 1

    # Contract
    if contract == "One year":
        input_data["Contract_One year"] = 1
    elif contract == "Two year":
        input_data["Contract_Two year"] = 1

    # Payment Method
    if payment_method == "Credit card (automatic)":
        input_data["PaymentMethod_Credit card (automatic)"] = 1
    elif payment_method == "Electronic check":
        input_data["PaymentMethod_Electronic check"] = 1
    elif payment_method == "Mailed check":
        input_data["PaymentMethod_Mailed check"] = 1

    # Online Security
    if online_security == "Yes":
        input_data["OnlineSecurity_Yes"] = 1
    elif online_security == "No internet service":
        input_data["OnlineSecurity_No internet service"] = 1

    # Prediction
    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    # -----------------------------
    # Display Results
    # -----------------------------
    st.divider()
    st.subheader("Prediction Result")

    probability_percent = probability * 100

    if prediction == 1:
        st.error("⚠️ Prediction: CHURN")
    else:
        st.success("✅ Prediction: NO CHURN")

    st.metric(
        "Churn Probability",
        f"{probability_percent:.2f}%"
    )

    # Risk Level
    if probability_percent >= 70:
        risk = "HIGH"
        st.error(f"Risk Level: {risk}")
    elif probability_percent >= 40:
        risk = "MEDIUM"
        st.warning(f"Risk Level: {risk}")
    else:
        risk = "LOW"
        st.success(f"Risk Level: {risk}")

    st.progress(float(probability))
