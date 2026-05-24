# Quick Reference Guide

## 🚀 Quick Start

### Local Development

```bash
# Setup (one time)
./setup.sh              # Linux/Mac
setup.bat              # Windows

# Or manually:
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate  # Windows
pip install -r requirements.txt

# Run FastAPI (Terminal 1)
uvicorn main:app --reload

# Run Streamlit (Terminal 2)
streamlit run frontend/app.py
```

### Docker Development

```bash
# Build and run both services
docker-compose up

# Access:
# - FastAPI: http://localhost:8000
# - Streamlit: http://localhost:8501
# - API Docs: http://localhost:8000/docs
```

## 📦 Key Commands

### Development
```bash
# Install/update dependencies
pip install -r requirements.txt

# Update requirements after adding packages
pip freeze > requirements.txt

# Run tests
pytest                          # All tests
pytest -v                      # Verbose
pytest --cov=.                # With coverage
pytest tests/test_main.py      # Specific file

# Lint code
flake8 .                       # Check
flake8 . --count --exit-zero   # Summary

# Format code (install first: pip install black)
black .
```

### Running Services
```bash
# FastAPI only
uvicorn main:app --reload --port 8000

# Streamlit only
streamlit run frontend/app.py

# Both with Docker
docker-compose up
docker-compose down

# Specific service
docker-compose up fastapi
docker-compose up streamlit
```

## 🔗 Important URLs

| Service | URL | Purpose |
|---------|-----|---------|
| Streamlit | http://localhost:8501 | ML Dashboard UI |
| FastAPI | http://localhost:8000 | Backend API |
| API Docs | http://localhost:8000/docs | Interactive API documentation |
| API ReDoc | http://localhost:8000/redoc | Alternative API documentation |

## 📂 Project Structure

```
.
├── main.py                 # FastAPI app
├── models.py              # Data models
├── db.py                  # Database config
├── requirements.txt       # Dependencies
├── routes/                # API routes
│   ├── items.py          # CRUD endpoints
│   └── predict_house.py  # ML prediction
├── frontend/              # Streamlit app
│   ├── app.py            # Main page
│   └── pages/            # Additional pages
│       ├── 1_house_price_predictor.py
│       └── 2_churn_predictor.py
├── utils/                # Models and utilities
│   ├── house_price_model.pkl
│   └── customer_churn.pkl
├── tests/                # Test files
├── .github/workflows/    # CI/CD configs
└── docker-compose.yml    # Docker services
```

## 🌐 Deployment Quick Links

- **Streamlit Cloud**: https://share.streamlit.io
- **Railway**: https://railway.app
- **Render**: https://render.com
- **Heroku**: https://heroku.com

See `DEPLOYMENT.md` for detailed instructions.

## 🧪 Testing Checklist Before Deployment

- [ ] `pytest` passes
- [ ] `flake8 .` shows no critical errors
- [ ] `.env` file configured
- [ ] All models present in `utils/`
- [ ] FastAPI runs without errors: `uvicorn main:app`
- [ ] Streamlit runs without errors: `streamlit run frontend/app.py`
- [ ] API endpoints respond: `curl http://localhost:8000/`
- [ ] Database operations work

## 📝 Git Workflow

```bash
# Create feature branch
git checkout -b feature/new-feature

# Make changes and commit
git add .
git commit -m "Add: description"

# Push to GitHub
git push origin feature/new-feature

# Create Pull Request on GitHub
```

## 🆘 Troubleshooting

| Issue | Solution |
|-------|----------|
| Module not found | Run `pip install -r requirements.txt` |
| Port already in use | `uvicorn main:app --port 8001` |
| Database locked | Delete `db.sqlite` and restart |
| Model not found | Check file exists in `utils/` |
| CORS error | Update FastAPI CORS middleware in `main.py` |

## 📚 Documentation

- Main docs: [README.md](README.md)
- Deployment: [DEPLOYMENT.md](DEPLOYMENT.md)
- Contributing: [CONTRIBUTING.md](CONTRIBUTING.md)
- FastAPI docs: https://fastapi.tiangolo.com
- Streamlit docs: https://docs.streamlit.io

---

**Need help?** Check the documentation or open an issue on GitHub.
