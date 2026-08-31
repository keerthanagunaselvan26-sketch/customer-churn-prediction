# 📊 Customer Churn Prediction System

A Machine Learning based Customer Churn Prediction System that predicts whether a telecommunications customer is likely to churn.

The project uses a **Tuned Random Forest Classifier** and an interactive **Streamlit web application** to provide churn prediction, churn probability, risk level, and recommended actions.

---

## 🎯 Project Objective

The objective of this project is to predict customer churn using customer demographics, service information, contract details, billing information, payment methods, and customer support activity.

The system can help businesses identify customers who are at risk of leaving and take proactive retention actions.

---

## 🗂️ Dataset

**Dataset:** Telco Customer Churn – IBM Dataset

**File format:** Excel (`.xlsx`)

The dataset contains information about telecommunications customers, including:

- Customer demographics
- Tenure
- Monthly charges
- Total charges
- Internet services
- Phone services
- Online security
- Online backup
- Device protection
- Technical support
- Streaming services
- Contract information
- Payment method
- Customer churn

### Target Variable

`Churn`

- `Yes` → Customer churned
- `No` → Customer did not churn

### Dataset Availability

The original dataset is **not included in this GitHub repository**.

Users should obtain the Telco Customer Churn – IBM dataset from an authorized source and place the downloaded file in:

```text
data/Customer_Churn_Dataset.xlsx

## 🛠️ Technologies Used

- **Python**
- **Pandas**
- **NumPy**
- **Scikit-learn**
- **Joblib**
- **Streamlit**
- **Jupyter Notebook**
- **Git & GitHub**

---

## 🔄 Machine Learning Workflow

The project follows a complete Machine Learning workflow:

```text
Dataset
   ↓
Data Understanding
   ↓
Data Cleaning
   ↓
Exploratory Data Analysis
   ↓
Data Preprocessing
   ↓
Feature Encoding
   ↓
Train-Test Split
   ↓
Model Training
   ↓
Model Comparison
   ↓
Hyperparameter Tuning
   ↓
Feature Importance Analysis
   ↓
Final Model
   ↓
Prediction Pipeline
   ↓
Streamlit Application

## 📸 Application Screenshots

### 🟢 Low Risk — No Churn

![Low Risk Prediction](screenshots/low_risk.png)

### 🟡 Medium Risk — Churn

![Medium Risk Prediction](screenshots/medium_risk.png)

### 🔴 High Risk — Churn

![High Risk Prediction](screenshots/high_risk.png)