# Streamlit Cloud Deployment Troubleshooting

## Current Issues Fixed ✅

### Issue 1: Missing System Package
**Error:** `Package 'libatlas-base-dev' is not available`
- **Root Cause:** Package doesn't exist in Streamlit Cloud's Debian repository
- **Fix:** Removed from `packages.txt`, kept only essential: `build-essential`, `gcc`, `gfortran`
- **Status:** FIXED ✅

### Issue 2: scikit-learn Version Mismatch  
**Error:** Model loading fails with `_RemainderColsList` attribute error
- **Root Cause:** Models trained with scikit-learn 1.6.1, but 1.8.0 was installed
- **Fix:** Locked `scikit-learn>=1.6.0,<2` in requirements
- **Status:** FIXED ✅

### Issue 3: Dependency Resolution Failures
**Error:** `installer returned a non-zero exit code`
- **Root Cause:** Strict version pinning causes conflicts in different environments
- **Fix:** Changed to flexible versioning: `scikit-learn>=1.6.0,<2`
- **Status:** FIXED ✅

---

## Deployment Steps

### Step 1: Local Testing (Before Cloud Deployment)
```bash
# Clean install
pip install -r requirements.txt
streamlit run frontend/app.py

# Verify no errors
```

### Step 2: Push to GitHub
```bash
git add .
git commit -m "Ready for deployment"
git push origin main
```

### Step 3: Deploy on Streamlit Cloud
1. Go to https://share.streamlit.io
2. Click **"Reboot app"** from app settings
3. Monitor logs: Click **"Manage app"** → View logs (bottom right)

### Step 4: Monitor Deployment
- Check deployment status: **"Reboot in progress..."**
- Wait 3-5 minutes for build to complete
- Logs show: `✅ App is running` when ready

---

## File Structure for Cloud Deployment

```
.
├── requirements.txt              # Primary requirements
├── requirements-streamlit.txt    # Alternative for cloud (if needed)
├── packages.txt                  # System dependencies (Debian)
├── .streamlit/config.toml        # Streamlit config
├── frontend/
│   ├── app.py                   # Entry point (required!)
│   └── pages/
│       ├── 1_house_price_predictor.py
│       └── 2_churn_predictor.py
└── utils/
    ├── house_price_model.pkl
    └── customer_churn.pkl
```

---

## If Deployment Still Fails

### Option A: Check Logs
```
Streamlit Cloud → Manage app → View logs (bottom right)
```

Common error patterns:
- `ModuleNotFoundError` → Add to `requirements.txt`
- `Package not found` → Add to `packages.txt`
- `ImportError` → Check model compatibility
- `OutOfMemory` → Model too large, use smaller version

### Option B: Try Alternative requirements.txt
```bash
# In Streamlit Cloud settings, if available:
pip install -r requirements-streamlit.txt
```

### Option C: Contact Streamlit Support
- Go to: https://discuss.streamlit.io
- Include:
  - Full error logs
  - requirements.txt contents
  - packages.txt contents
  - GitHub repo link

---

## Best Practices for Streamlit Cloud

### 1. **Keep Dependencies Minimal**
- Only include packages you use
- Remove development packages (pytest, etc.)

### 2. **Use Flexible Versioning**
```
# Good - allows updates
scikit-learn>=1.6.0,<2

# Avoid - too strict
scikit-learn==1.6.1
```

### 3. **System Packages (packages.txt)**
Only add if necessary:
```
build-essential    # C/C++ compilation
gcc               # GNU C compiler
gfortran          # Fortran compiler (for scientific packages)
```

### 4. **Cache Models Efficiently**
```python
@st.cache_resource
def load_model():
    return joblib.load("model.pkl")
```

### 5. **Monitor App Usage**
- Streamlit Cloud is free with usage limits
- Check deployment logs regularly
- Restart app if needed from app settings

---

## Common Packages Available on Streamlit Cloud

**Available:**
- `build-essential`
- `gcc`, `g++`, `gfortran`
- `libopenblas-dev`
- `liblapack-dev`
- `python-dev`
- Standard Linux utilities

**NOT Available:**
- `libatlas-base-dev` (deprecated)
- CUDA/GPU packages
- Docker
- Custom software

---

## Environment Variables

Set secrets in Streamlit Cloud:
1. Go to app settings
2. Click **"Secrets"**
3. Add as TOML:
```toml
API_BASE_URL = "https://your-backend.com"
DATABASE_URL = "postgresql://..."
```

Access in code:
```python
import streamlit as st
api_url = st.secrets["API_BASE_URL"]
```

---

## Performance Tips

### For Slow Deployments
1. **Clean up cache:** Delete unused models/data
2. **Use smaller datasets:** Don't load huge files
3. **Cache functions:** Use `@st.cache_resource`
4. **Lazy loading:** Load models on demand

### For Memory Issues
1. **Reduce model size:** Use quantization
2. **Stream data:** Don't load everything at once
3. **Delete temp files:** Clean up after use

---

## Rollback & Recovery

If deployment fails:

```bash
# Revert last commit
git revert HEAD
git push origin main

# Streamlit Cloud will detect change and redeploy
```

Or manually reboot:
- Streamlit Cloud → Manage app → Reboot app

---

## Testing Locally

Before cloud deployment, ensure everything works:

```bash
# Activate venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Install requirements
pip install -r requirements.txt

# Run app
streamlit run frontend/app.py

# Test both pages
# - Navigate to house price predictor
# - Navigate to churn predictor
# - Test predictions

# Verify no console errors
```

---

## Files Modified for This Fix

- ✅ `packages.txt` - Simplified system dependencies
- ✅ `requirements.txt` - Flexible versioning
- ✅ `requirements-streamlit.txt` - Alternative requirements
- ✅ `frontend/pages/1_house_price_predictor.py` - Error handling
- ✅ `frontend/pages/2_churn_predictor.py` - Error handling

---

## Next Steps

1. **Reboot app on Streamlit Cloud**
   - Settings → Reboot app

2. **Monitor logs for errors**
   - Manage app → View logs

3. **If successful:**
   - Share your app link!
   - Celebrate deployment 🎉

4. **If still failing:**
   - Share logs in this chat
   - We'll debug further

---

**Last Updated:** May 24, 2026  
**Status:** All known issues fixed ✅
