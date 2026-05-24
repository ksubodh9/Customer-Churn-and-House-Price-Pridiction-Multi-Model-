# ML Prediction Dashboard - Deployment Guide

## Quick Deployment Checklist

### Before Pushing to GitHub

- [ ] `.env` file is listed in `.gitignore` (sensitive data)
- [ ] Database file (`db.sqlite`) is listed in `.gitignore`
- [ ] Virtual environment (`venv/`) is listed in `.gitignore`
- [ ] `requirements.txt` is up-to-date: `pip freeze > requirements.txt`
- [ ] All model files are in `utils/` folder
- [ ] Code has no hardcoded API keys or credentials
- [ ] README.md has complete documentation
- [ ] Created `.env.example` for reference

### Push to GitHub

```bash
# Initialize git (if not done)
git init

# Add all files
git add .

# Commit changes
git commit -m "Initial commit: ML Prediction Dashboard"

# Add remote (replace with your repository)
git remote add origin https://github.com/yourusername/fastapi-ml-dashboard.git

# Push to main branch
git branch -M main
git push -u origin main
```

## Deployment Options

### Option 1: Streamlit Cloud (Recommended for Streamlit Frontend)

**Easiest deployment for Streamlit apps - Free tier available!**

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with GitHub
3. Click "New app"
4. Select:
   - Repository: `yourusername/fastapi-ml-dashboard`
   - Branch: `main`
   - Main file path: `frontend/app.py`
5. Click "Deploy"

**Connecting to Backend API:**
- For local backend: Use `http://localhost:8000` during development
- For deployed backend: Add the backend URL to Streamlit Cloud secrets
  - Settings → Secrets → Add API_BASE_URL

### Option 2: Deploy FastAPI Backend (For Production API)

#### Railway.app (Recommended - Simple & Free)
1. Push code to GitHub
2. Go to [railway.app](https://railway.app)
3. Click "New Project" → "Deploy from GitHub"
4. Select your repository
5. Add environment variables in Railway console
6. Get your deployed URL

#### Render.com
1. Go to [render.com](https://render.com)
2. Create new "Web Service"
3. Connect GitHub repository
4. Select `main.py`
5. Add build command: `pip install -r requirements.txt`
6. Add start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`

#### Heroku (Legacy - May require paid account)
```bash
# Install Heroku CLI
# Create Procfile with: web: uvicorn main:app --host 0.0.0.0 --port $PORT

heroku login
heroku create your-app-name
git push heroku main
```

### Option 3: Docker Deployment

Create `Dockerfile`:
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build and run:
```bash
docker build -t fastapi-ml-app .
docker run -p 8000:8000 fastapi-ml-app
```

## Environment Setup for Cloud

### Streamlit Cloud Secrets
In your Streamlit Cloud app settings, add:
```toml
API_BASE_URL = "https://your-fastapi-backend.app"
DATABASE_URL = "your-database-url"
```

### Access Secrets in Code
```python
import streamlit as st
api_url = st.secrets["API_BASE_URL"]
```

## Monitoring & Maintenance

1. **Monitor API health**: Set up health checks
2. **Database backups**: Schedule regular SQLite backups
3. **Error logging**: Use logging module or external service
4. **Performance monitoring**: Check Streamlit Cloud logs
5. **Keep dependencies updated**: Regularly run `pip list --outdated`

## Common Issues & Fixes

### Issue: Import errors on deployment
**Solution:** Ensure `requirements.txt` has all dependencies

### Issue: Models not found
**Solution:** Check that model files are committed to Git and paths are relative

### Issue: Database connection errors
**Solution:** Verify DATABASE_URL in environment variables

### Issue: Slow predictions
**Solution:** Consider using FastAPI endpoints instead of loading models directly

## Post-Deployment

After deployment, test:
- [ ] Streamlit app loads
- [ ] All pages render correctly
- [ ] Predictions work
- [ ] No error messages in logs
- [ ] API endpoints respond correctly
- [ ] Database operations work

---

**Need Help?**
- Streamlit Docs: https://docs.streamlit.io
- FastAPI Docs: https://fastapi.tiangolo.com
- Railway Docs: https://docs.railway.app
- Render Docs: https://render.com/docs
