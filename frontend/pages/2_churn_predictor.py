import streamlit as st
import pandas as pd
import joblib
import os
import warnings
import pickle

warnings.filterwarnings('ignore')

# Paths
CURRENT_DIR = os.path.dirname(__file__)
MODEL_PATH = os.path.abspath(os.path.join(CURRENT_DIR, '..', '..', 'utils', 'customer_churn.pkl'))

# Load pipeline model with caching
@st.cache_resource
def load_churn_model():
    """Load the churn prediction model with error handling"""
    try:
        if not os.path.exists(MODEL_PATH):
            st.warning(f"⚠️ Model file not found at: {MODEL_PATH}")
            return None
        
        # Try loading with different methods
        try:
            model = joblib.load(MODEL_PATH)
            st.success("✅ Model loaded successfully!")
            return model
        except Exception as e:
            # Try alternative loading
            st.warning(f"⚠️ Joblib loading failed: {str(e)[:100]}")
            st.info("Attempting alternative loading method...")
            try:
                with open(MODEL_PATH, 'rb') as f:
                    model = pickle.load(f)
                st.success("✅ Model loaded with alternative method!")
                return model
            except Exception as e2:
                st.error(f"❌ Both loading methods failed")
                return None
            
    except Exception as e:
        error_msg = str(e)[:200]
        st.warning(f"⚠️ Error: {error_msg}")
        return None

model = load_churn_model()

st.title("📉 Customer Churn Prediction App")

if model is None:
    st.error("❌ Model could not be loaded.")
    st.error("""
    **Issue:** The model was trained with scikit-learn 1.6.1 but you have 1.8.0
    
    **Solutions:**
    1. **Retrain the model** with the current environment:
       ```python
       # In a Jupyter notebook or script
       from sklearn.pipeline import Pipeline
       from sklearn.preprocessing import StandardScaler
       from sklearn.linear_model import LogisticRegression
       
       # Retrain your model
       model = Pipeline([...])
       import joblib
       joblib.dump(model, 'utils/customer_churn.pkl')
       ```
    
    2. **Or downgrade scikit-learn:**
       ```bash
       pip install scikit-learn==1.6.1
       ```
    """)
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
    try:
        # Make prediction
        prediction = model.predict(input_df)[0]
        
        # Try to get probability (if model supports it)
        try:
            probability = model.predict_proba(input_df)[0][1]
            prob_display = f"{probability:.2%}"
        except AttributeError:
            probability = None
            prob_display = "N/A"
        
        # Display results
        churn_status = "🔴 Churn Risk!" if prediction == 1 else "🟢 No Churn"
        st.success("✅ Prediction Complete!")
        st.markdown(f"### Prediction: **{churn_status}**")
        st.markdown(f"### Churn Probability: **{prob_display}**")
        
        # Show input summary
        with st.expander("📋 Input Summary"):
            st.write(input_df)
            
    except ValueError as e:
        st.error(f"❌ Input Error: {str(e)}")
        st.info("The input features don't match the model's expected format.")
    except Exception as e:
        st.error(f"❌ Prediction Error: {str(e)}")
        st.info("Please check that the model is compatible with the current scikit-learn version.")
