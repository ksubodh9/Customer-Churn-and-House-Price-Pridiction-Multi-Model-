FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Expose ports
EXPOSE 8000 8501

# Default command (runs FastAPI)
# For Streamlit, override with: docker run -p 8501:8501 image streamlit run frontend/app.py
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
