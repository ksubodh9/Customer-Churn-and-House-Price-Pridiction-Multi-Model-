# ML Prediction Dashboard

A full-stack machine learning application with a FastAPI backend and Streamlit frontend for real-time predictions. This project includes house price prediction and customer churn prediction models.

## 🏗️ Project Structure

```
.
├── main.py                          # FastAPI application entry point
├── models.py                        # SQLModel data models
├── db.py                           # Database configuration
├── requirements.txt                # Python dependencies
├── routes/                         # API route handlers
│   ├── items.py                   # CRUD endpoints for items
│   └── predict_house.py           # House price prediction endpoint
├── frontend/                       # Streamlit application
│   ├── app.py                     # Main dashboard page
│   └── pages/
│       ├── 1_house_price_predictor.py   # House price prediction UI
│       └── 2_churn_predictor.py         # Customer churn prediction UI
└── utils/                         # Utility functions and ML models
    └── house_price_model.pkl      # Pre-trained house price model
```

## 🚀 Getting Started

### Prerequisites
- Python 3.10 or higher
- pip

### Local Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/fastapi-ml-dashboard.git
   cd fastapi-ml-dashboard
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**

   **Option A: Run Streamlit Frontend Only**
   ```bash
   streamlit run frontend/app.py
   ```
   The app will be available at `http://localhost:8501`

   **Option B: Run Both FastAPI Backend and Streamlit Frontend**
   
   Terminal 1 - Start FastAPI server:
   ```bash
   uvicorn main:app --reload --port 8000
   ```
   
   Terminal 2 - Start Streamlit frontend:
   ```bash
   streamlit run frontend/app.py
   ```

## 📋 API Endpoints

### Base URL
- Local: `http://localhost:8000`

### Endpoints

#### House Price Prediction
```
POST /ml/predict

Request body:
{
  "bedrooms": 3,
  "bathrooms": 2.5,
  "sqft_living": 2400,
  "floors": 2.0,
  "waterfront": 0,
  "view": 2,
  "condition": 3,
  "grade": 7,
  "sqft_above": 2000,
  "sqft_basement": 400,
  "yr_built": 1995,
  "yr_renovated": 0,
  "lat": 47.6062,
  "sqft_living15": 2500
}

Response:
{
  "predicted_price": 450000.50
}
```

#### Items CRUD
- `GET /items/` - Get all items
- `GET /items/{item_id}` - Get specific item
- `POST /items/` - Create new item
- `PUT /items/{item_id}` - Update item
- `DELETE /items/{item_id}` - Delete item

## 🌐 Streamlit Cloud Deployment

### Option 1: Deploy via Streamlit Community Cloud

1. **Push code to GitHub**
   ```bash
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Deploy on Streamlit Cloud**
   - Visit [share.streamlit.io](https://share.streamlit.io)
   - Sign in with GitHub
   - Click "New app"
   - Select your repository, branch, and main file path (`frontend/app.py`)
   - Click "Deploy"

### Option 2: Deploy FastAPI Backend on Heroku/Railway

For the FastAPI backend, you can deploy it separately on:
- **Heroku** - Free tier available
- **Railway** - Easy deployment platform
- **PythonAnywhere** - Simple Python hosting

Update the Streamlit app to point to your deployed backend by setting the API URL in environment variables.

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the root directory:
```env
# FastAPI settings
FASTAPI_HOST=localhost
FASTAPI_PORT=8000

# Streamlit API URL (use this for cloud deployment)
API_BASE_URL=http://localhost:8000
```

### Streamlit Configuration

Streamlit settings are automatically configured in `.streamlit/config.toml`. You can customize:
- Theme (light/dark)
- Page layout
- Caching behavior

## 📦 Dependencies

- **fastapi** - Modern Python web framework
- **uvicorn** - ASGI server for FastAPI
- **sqlmodel** - SQL databases in Python with ORM
- **streamlit** - Rapid web app framework for ML
- **scikit-learn** - Machine learning library
- **pandas** - Data manipulation and analysis
- **numpy** - Numerical computing
- **pydantic** - Data validation

## 🧪 Testing

```bash
# Run with logging
uvicorn main:app --reload --log-level debug
```

## 📝 Notes

- The Streamlit frontend loads models directly from the `utils/` directory
- Database is SQLite-based (`db.sqlite`)
- Models are pre-trained and loaded at runtime
- All predictions are processed instantly

## 🤝 Contributing

1. Create a feature branch (`git checkout -b feature/amazing-feature`)
2. Commit changes (`git commit -m 'Add amazing feature'`)
3. Push to branch (`git push origin feature/amazing-feature`)
4. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

## 💡 Tips for Deployment

1. **Move secrets to environment variables** - Don't hardcode API keys or database URLs
2. **Optimize models** - Consider using ONNX or TensorFlow models for faster predictions
3. **Add monitoring** - Use services like Datadog or New Relic to monitor production
4. **Scale horizontally** - Use Docker and container orchestration for production
5. **Add authentication** - Protect API endpoints with JWT or API keys

## 📞 Support

For issues or questions, please open an issue on GitHub.

---

**Last Updated:** May 2026
