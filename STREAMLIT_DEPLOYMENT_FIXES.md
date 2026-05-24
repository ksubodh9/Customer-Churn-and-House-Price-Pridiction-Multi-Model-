# Streamlit Deployment Troubleshooting

## Issue: AttributeError when loading pickled models

**Symptoms:**
- `AttributeError` in `joblib.load()`
- `find_class` error in unpickler
- Works locally but fails on Streamlit Cloud

**Causes:**
1. Model trained with different package versions
2. Environment mismatch (Python version, scikit-learn version, etc.)
3. Missing system dependencies

## Solution Applied ✅

### 1. **packages.txt** - System Dependencies
Added system libraries required for scikit-learn on Linux:
```
build-essential
gcc
gfortran
libopenblas-dev
liblapack-dev
libatlas-base-dev
```

### 2. **requirements.txt** - Flexible Versioning
Changed from strict versions to compatible ranges:
```
scikit-learn>=1.3.0  # Instead of scikit-learn==1.3.2
numpy>=1.24.0
pandas>=2.0.0
```

### 3. **Error Handling & Caching**
Updated model loading with:
- `@st.cache_resource` - Prevents repeated loading
- Try/except blocks - Graceful error handling
- User-friendly error messages

### 4. **protobuf** - Compatibility Fix
Added `protobuf>=3.20.0` to prevent dependency conflicts

## Testing Deployment

### Step 1: Test Locally
```bash
# Clean install in venv
pip install --upgrade pip
pip install --no-cache-dir -r requirements.txt
streamlit run frontend/app.py
```

### Step 2: Commit and Push Changes
```bash
git add requirements.txt packages.txt frontend/pages/*.py
git commit -m "Fix: Model loading compatibility on Streamlit Cloud"
git push origin main
```

### Step 3: Redeploy on Streamlit Cloud
1. Go to your app settings
2. Click **"Reboot app"**
3. Check logs: **"Manage app"** → **"View logs"**

## If Issue Persists

### Option A: Retrain Models with Current Environment
```bash
# Ensure using current versions
pip list | grep scikit-learn
pip list | grep pandas
pip list | grep numpy

# Retrain your models and save with current versions
# Then commit updated .pkl files to repository
```

### Option B: Use ONNX Format (Recommended for Production)
Replace pickle with ONNX for better compatibility:
```python
import skl2onnx
from skl2onnx.common.data_types import FloatTensorType

# Convert model to ONNX
initial_type = [('float_input', FloatTensorType([None, 14]))]
onnx_model = skl2onnx.convert_sklearn(model, initial_types=initial_type)

# Save
with open("model.onnx", "wb") as f:
    f.write(onnx_model.SerializeToString())
```

### Option C: Use DuckDB for Model Storage
Store models in a cloud database instead of Git:
```python
import duckdb

conn = duckdb.connect('md:cached_models')
model_bytes = conn.execute("SELECT model FROM models WHERE id=1").fetchall()
model = pickle.loads(model_bytes[0][0])
```

## Common Streamlit Cloud Issues

| Issue | Solution |
|-------|----------|
| Module not found | Add to `requirements.txt` |
| System library missing | Add to `packages.txt` |
| Model loading fails | Use `@st.cache_resource` with error handling |
| Slow startup | Move heavy operations to `@st.cache_resource` |
| Memory errors | Use smaller models or split into services |
| CORS errors | Use FastAPI backend separate from Streamlit |

## Key Files for Deployment

- **requirements.txt** - Python packages
- **packages.txt** - System dependencies  
- **.streamlit/config.toml** - Streamlit settings
- **frontend/app.py** - Main entry point (required)
- **frontend/pages/*.py** - Multi-page apps

## Verification Checklist

Before pushing to Streamlit Cloud:
- [ ] `pip install -r requirements.txt` works
- [ ] `streamlit run frontend/app.py` starts without errors
- [ ] All pages load
- [ ] Predictions work or show helpful error messages
- [ ] No hardcoded paths or local file references

## Debugging on Streamlit Cloud

### View Live Logs
In app settings: **"Manage app"** → **"View logs"** (bottom right)

### Access Error Details
```python
import streamlit as st
import traceback

try:
    # Your code
    pass
except Exception as e:
    st.error(f"Error: {str(e)}")
    st.write(traceback.format_exc())  # Shows full traceback
```

## Prevention Tips

1. **Test on Linux locally** - Use Docker to match Streamlit Cloud environment
2. **Pin compatible versions** - After successful deployment
3. **Use `@st.cache_resource`** - For expensive operations
4. **Monitor logs regularly** - Catch issues early
5. **Version models separately** - Consider DVC (Data Version Control)

---

**Last Updated**: May 24, 2026  
**Related Files**: `requirements.txt`, `packages.txt`, `frontend/pages/*.py`
