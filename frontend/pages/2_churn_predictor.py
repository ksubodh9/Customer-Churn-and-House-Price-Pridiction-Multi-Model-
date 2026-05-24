import streamlit as st
import pandas as pd
import joblib
import os
import warnings

warnings.filterwarnings('ignore')

# Paths
CURRENT_DIR = os.path.dirname(__file__)
MODEL_PATH = os.path.abspath(os.path.join(CURRENT_DIR, '..', '..', 'utils', 'customer_churn.pkl'))

# Load pipeline model with caching
@st.cache_resource
def load_churn_model():
    """Load the churn prediction model with error handling"""
    try:
        model = joblib.load(MODEL_PATH)
        return model
    except Exception as e:
        st.error(f"⚠️ Error loading model: {str(e)[:100]}")
        st.info("The model file may be incompatible with the current environment. Please retrain the model.")
        return None

model = load_churn_model()

st.title("📉 Customer Churn Prediction App")

if model is None:
    st.error("❌ Model could not be loaded. Predictions unavailable.")
    st.stop()

# Required features only
user_contract = st.selectbox("Contract Type", ["Month-to-month", "One year", "Two year"])
user_tenure = st.number_input("Tenure (months)", min_value=0, max_value=100, value=10)
user_monthly_charges = st.number_input("Monthly Charges", min_value=0.0, value=50.0)
user_internet_service = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
user_payment_method = st.selectbox("Payment Method", [
    "Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"
])
user_online_security = st.selectbox("Online Security", ["Yes", "No", "No internet service"])
user_tech_support = st.selectbox("Tech Support", ["Yes", "No", "No internet service"])

# Prepare input for model
input_dict = {
    'Contract': [user_contract],
    'tenure': [user_tenure],
    'MonthlyCharges': [user_monthly_charges],
    'InternetService': [user_internet_service],
    'PaymentMethod': [user_payment_method],
    'OnlineSecurity': [user_online_security],
    'TechSupport': [user_tech_support]
}

input_df = pd.DataFrame(input_dict)

# Predict
if st.button("Predict Churn"):
    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0][1]

    st.markdown(f"### 🔍 Prediction: **{'Churn' if prediction == 1 else 'No Churn'}**")
    st.markdown(f"### 📊 Probability: `{probability:.2f}`")
