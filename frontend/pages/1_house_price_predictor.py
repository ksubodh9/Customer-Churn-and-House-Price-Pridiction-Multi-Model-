import streamlit as st
import os
import joblib
import warnings
import pickle

warnings.filterwarnings('ignore')

# Get the absolute path of the current file
CURRENT_DIR = os.path.dirname(__file__)
MODEL_PATH = os.path.abspath(os.path.join(CURRENT_DIR, '..', '..', 'utils', 'house_price_model.pkl'))

# Load model with caching and error handling
@st.cache_resource
def load_house_model():
    """Load the house price prediction model with error handling"""
    try:
        if not os.path.exists(MODEL_PATH):
            st.warning(f"Model file not found at: {MODEL_PATH}")
            return None
            
        try:
            model = joblib.load(MODEL_PATH)
            st.success("Model loaded successfully!")
            return model
        except Exception as e:
            st.warning(f"Joblib loading failed: {str(e)[:100]}")
            st.info("Attempting alternative loading method...")
            try:
                with open(MODEL_PATH, 'rb') as f:
                    model = pickle.load(f)
                st.success("Model loaded with alternative method!")
                return model
            except:
                return None
    except Exception as e:
        st.warning(f"Error: {str(e)[:200]}")
        return None

model = load_house_model()

st.title("🏠 House Price Prediction App")

if model is None:
    st.error("Model could not be loaded.")
    st.info("""
    **Issue:** Model file missing or incompatible
    
    **Solutions:**
    1. Ensure model exists at: utils/house_price_model.pkl
    2. Retrain with current environment
    """)
    st.stop()

def predict(data):
    return model.predict([data])[0]

# Collect input from user
bedrooms = st.number_input("Bedrooms", 1, 10, 3)
bathrooms = st.number_input("Bathrooms", 1.0, 10.0, 2.5)
sqft_living = st.number_input("Sqft Living", 300, 10000, 2400)
floors = st.number_input("Floors", 1.0, 3.5, 2.0)
waterfront = st.selectbox("Waterfront View", [0, 1])
view = st.slider("View Rating", 0, 4, 2)
condition = st.slider("Condition", 1, 5, 3)
grade = st.slider("Grade", 1, 13, 7)
sqft_above = st.number_input("Sqft Above", 200, 10000, 2000)
sqft_basement = st.number_input("Sqft Basement", 0, 3000, 400)
yr_built = st.number_input("Year Built", 1900, 2023, 1995)
yr_renovated = st.number_input("Year Renovated", 0, 2023, 0)
lat = st.number_input("Latitude", 47.0, 49.0, 47.6062)
sqft_living15 = st.number_input("Sqft Living15", 300, 10000, 2500)

if st.button("Predict Price"):
    data = [
        bedrooms, bathrooms, sqft_living, floors, waterfront,
        view, condition, grade, sqft_above, sqft_basement,
        yr_built, yr_renovated, lat, sqft_living15
    ]

    try:
        predicted_price = predict(data)
        st.success(f"Predicted House Price: ${predicted_price:,.2f}")
        
        with st.expander("Details"):
            st.write(f"Bedrooms: {bedrooms}")
            st.write(f"Bathrooms: {bathrooms}")
            st.write(f"Living Area (sqft): {sqft_living}")
            st.write(f"Grade: {grade}")
    except Exception as e:
        st.error(f"Prediction failed: {str(e)}")
        st.info("Check that all inputs are valid.")
