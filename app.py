import streamlit as st
import pandas as pd
import joblib

# ============================================================
# PAGE CONFIGURATION
# ============================================================
st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)

# ============================================================
# LOAD MODEL AND FEATURE COLUMNS
# ============================================================
MODEL_PATH = "notebooks/tuned_random_forest_model.pkl"
FEATURE_PATH = "notebooks/feature_columns.pkl"

model = joblib.load(MODEL_PATH)
feature_columns = joblib.load(FEATURE_PATH)

# ============================================================
# HEADER
# ============================================================
st.title("📊 Customer Churn Prediction System")
st.write(
    "A Machine Learning application that predicts customer churn "
    "probability and identifies customer risk level."
)

st.divider()

# ============================================================
# CUSTOMER INFORMATION
# ============================================================
st.header("👤 Customer Information")

col1, col2, col3 = st.columns(3)

with col1:
    senior_citizen = st.selectbox(
        "Senior Citizen",
        [0, 1],
        format_func=lambda x: "Yes" if x == 1 else "No"
    )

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

with col2:
    tenure = st.number_input(
        "Tenure (months)",
        min_value=0,
        max_value=100,
        value=12
    )

    monthly_charges = st.number_input(
        "Monthly Charges",
        min_value=0.0,
        value=70.0,
        step=1.0
    )

    total_charges = st.number_input(
        "Total Charges",
        min_value=0.0,
        value=800.0,
        step=10.0
    )

with col3:
    num_admin_tickets = st.number_input(
        "Number of Admin Tickets",
        min_value=0,
        value=0,
        step=1
    )

    num_tech_tickets = st.number_input(
        "Number of Tech Tickets",
        min_value=0,
        value=0,
        step=1
    )

    phone_service = st.selectbox(
        "Phone Service",
        ["Yes", "No"]
    )

# ============================================================
# INTERNET AND SERVICES
# ============================================================
st.header("🌐 Internet & Services")

col1, col2, col3 = st.columns(3)

with col1:
    multiple_lines = st.selectbox(
        "Multiple Lines",
        ["No", "Yes", "No phone service"]
    )

    internet_service = st.selectbox(
        "Internet Service",
        ["DSL", "Fiber optic", "No"]
    )

    online_security = st.selectbox(
        "Online Security",
        ["No", "Yes", "No internet service"]
    )

with col2:
    online_backup = st.selectbox(
        "Online Backup",
        ["No", "Yes", "No internet service"]
    )

    device_protection = st.selectbox(
        "Device Protection",
        ["No", "Yes", "No internet service"]
    )

    tech_support = st.selectbox(
        "Tech Support",
        ["No", "Yes", "No internet service"]
    )

with col3:
    streaming_tv = st.selectbox(
        "Streaming TV",
        ["No", "Yes", "No internet service"]
    )

    streaming_movies = st.selectbox(
        "Streaming Movies",
        ["No", "Yes", "No internet service"]
    )

    paperless_billing = st.selectbox(
        "Paperless Billing",
        ["Yes", "No"]
    )

# ============================================================
# CONTRACT AND PAYMENT
# ============================================================
st.header("💳 Contract & Payment")

col1, col2 = st.columns(2)

with col1:
    contract = st.selectbox(
        "Contract",
        ["Month-to-month", "One year", "Two year"]
    )

with col2:
    payment_method = st.selectbox(
        "Payment Method",
        [
            "Electronic check",
            "Mailed check",
            "Credit card (automatic)",
            "Bank transfer (automatic)"
        ]
    )

st.divider()

# ============================================================
# PREDICTION BUTTON
# ============================================================
predict_button = st.button(
    "🔮 Predict Customer Churn",
    type="primary",
    use_container_width=True
)

# ============================================================
# PREDICTION
# ============================================================
if predict_button:

    # Create dataframe with exactly the feature columns
    input_data = pd.DataFrame(
        0,
        index=[0],
        columns=feature_columns
    )

    # --------------------------------------------------------
    # Numerical Features
    # --------------------------------------------------------
    input_data["SeniorCitizen"] = senior_citizen
    input_data["tenure"] = tenure
    input_data["MonthlyCharges"] = monthly_charges
    input_data["TotalCharges"] = total_charges
    input_data["numAdminTickets"] = num_admin_tickets
    input_data["numTechTickets"] = num_tech_tickets

    # --------------------------------------------------------
    # Gender
    # --------------------------------------------------------
    if gender == "Male":
        input_data["gender_Male"] = 1

    # --------------------------------------------------------
    # Partner
    # --------------------------------------------------------
    if partner == "Yes":
        input_data["Partner_Yes"] = 1

    # --------------------------------------------------------
    # Dependents
    # --------------------------------------------------------
    if dependents == "Yes":
        input_data["Dependents_Yes"] = 1

    # --------------------------------------------------------
    # Phone Service
    # --------------------------------------------------------
    if phone_service == "Yes":
        input_data["PhoneService_Yes"] = 1

    # --------------------------------------------------------
    # Multiple Lines
    # --------------------------------------------------------
    if multiple_lines == "Yes":
        input_data["MultipleLines_Yes"] = 1
    elif multiple_lines == "No phone service":
        input_data["MultipleLines_No phone service"] = 1

    # --------------------------------------------------------
    # Internet Service
    # --------------------------------------------------------
    if internet_service == "Fiber optic":
        input_data["InternetService_Fiber optic"] = 1
    elif internet_service == "No":
        input_data["InternetService_No"] = 1

    # --------------------------------------------------------
    # Online Security
    # --------------------------------------------------------
    if online_security == "Yes":
        input_data["OnlineSecurity_Yes"] = 1
    elif online_security == "No internet service":
        input_data["OnlineSecurity_No internet service"] = 1

    # --------------------------------------------------------
    # Online Backup
    # --------------------------------------------------------
    if online_backup == "Yes":
        input_data["OnlineBackup_Yes"] = 1
    elif online_backup == "No internet service":
        input_data["OnlineBackup_No internet service"] = 1

    # --------------------------------------------------------
    # Device Protection
    # --------------------------------------------------------
    if device_protection == "Yes":
        input_data["DeviceProtection_Yes"] = 1
    elif device_protection == "No internet service":
        input_data["DeviceProtection_No internet service"] = 1

    # --------------------------------------------------------
    # Tech Support
    # --------------------------------------------------------
    if tech_support == "Yes":
        input_data["TechSupport_Yes"] = 1
    elif tech_support == "No internet service":
        input_data["TechSupport_No internet service"] = 1

    # --------------------------------------------------------
    # Streaming TV
    # --------------------------------------------------------
    if streaming_tv == "Yes":
        input_data["StreamingTV_Yes"] = 1
    elif streaming_tv == "No internet service":
        input_data["StreamingTV_No internet service"] = 1

    # --------------------------------------------------------
    # Streaming Movies
    # --------------------------------------------------------
    if streaming_movies == "Yes":
        input_data["StreamingMovies_Yes"] = 1
    elif streaming_movies == "No internet service":
        input_data["StreamingMovies_No internet service"] = 1

    # --------------------------------------------------------
    # Contract
    # --------------------------------------------------------
    if contract == "One year":
        input_data["Contract_One year"] = 1
    elif contract == "Two year":
        input_data["Contract_Two year"] = 1

    # --------------------------------------------------------
    # Paperless Billing
    # --------------------------------------------------------
    if paperless_billing == "Yes":
        input_data["PaperlessBilling_Yes"] = 1

    # --------------------------------------------------------
    # Payment Method
    # --------------------------------------------------------
    if payment_method == "Credit card (automatic)":
        input_data["PaymentMethod_Credit card (automatic)"] = 1
    elif payment_method == "Electronic check":
        input_data["PaymentMethod_Electronic check"] = 1
    elif payment_method == "Mailed check":
        input_data["PaymentMethod_Mailed check"] = 1

    # ========================================================
    # MODEL PREDICTION
    # ========================================================
    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    probability_percent = probability * 100

    # ========================================================
    # RESULT
    # ========================================================
    st.divider()
    st.header("🎯 Prediction Result")

    result_col1, result_col2, result_col3 = st.columns(3)

    # --------------------------------------------------------
    # Prediction
    # --------------------------------------------------------
    with result_col1:
        if prediction == 1:
            st.error("⚠️ CHURN")
        else:
            st.success("✅ NO CHURN")

    # --------------------------------------------------------
    # Probability
    # --------------------------------------------------------
    with result_col2:
        st.metric(
            "Churn Probability",
            f"{probability_percent:.2f}%"
        )

    # --------------------------------------------------------
    # Risk Level
    # --------------------------------------------------------
    with result_col3:

        if probability_percent >= 70:
            risk = "HIGH"
            st.error(f"🔴 {risk}")
        elif probability_percent >= 40:
            risk = "MEDIUM"
            st.warning(f"🟡 {risk}")
        else:
            risk = "LOW"
            st.success(f"🟢 {risk}")

    # Probability bar
    st.write("### Churn Probability")
    st.progress(float(probability))

    # ========================================================
    # RECOMMENDATIONS
    # ========================================================
    st.subheader("💡 Recommended Action")

    if probability_percent >= 70:

        st.warning(
            "This customer has a high predicted risk of churn. "
            "Consider proactive retention measures."
        )

        st.write(
            "• Contact the customer proactively\n\n"
            "• Consider offering a personalized retention incentive\n\n"
            "• Review technical support issues\n\n"
            "• Consider offering a suitable long-term contract"
        )

    elif probability_percent >= 40:

        st.info(
            "This customer has a moderate predicted risk of churn. "
            "Regular engagement may help improve retention."
        )

        st.write(
            "• Monitor customer satisfaction\n\n"
            "• Offer relevant service upgrades\n\n"
            "• Review billing and service experience"
        )

    else:

        st.success(
            "This customer has a low predicted risk of churn. "
            "Continue providing good service and engagement."
        )

        st.write(
            "• Maintain service quality\n\n"
            "• Continue customer engagement\n\n"
            "• Monitor future changes in customer behavior"
        )

# ============================================================
# MODEL INFORMATION
# ============================================================
st.divider()

st.header("📈 Model Performance")

metric1, metric2, metric3, metric4, metric5 = st.columns(5)

metric1.metric("Accuracy", "84.95%")
metric2.metric("Precision", "67.23%")
metric3.metric("Recall", "84.49%")
metric4.metric("F1 Score", "74.88%")
metric5.metric("ROC-AUC", "0.9237")

st.caption(
    "Model: Tuned Random Forest Classifier | "
    "Dataset: Telco Customer Churn (IBM)"
)

# ============================================================
# ABOUT PROJECT
# ============================================================
with st.expander("ℹ️ About this project"):

    st.write(
        """
        **Customer Churn Prediction System**

        This project uses Machine Learning to predict whether a
        telecommunications customer is likely to churn.

        The system analyzes customer demographics, tenure, billing,
        contract information, services, support tickets and payment
        information.

        The final prediction model is a tuned Random Forest classifier.
        """
    )