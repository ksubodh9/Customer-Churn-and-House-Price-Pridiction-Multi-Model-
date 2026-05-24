#!/bin/bash
# setup.sh - Project setup script for development

echo "🚀 Setting up ML Prediction Dashboard..."

# Check Python version
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Python version: $python_version"

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "✓ Virtual environment created"
echo "🔌 Activating virtual environment..."

if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    source venv/Scripts/activate
else
    source venv/bin/activate
fi

# Upgrade pip
echo "🔄 Upgrading pip..."
pip install --upgrade pip setuptools wheel

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Create .env file
if [ ! -f .env ]; then
    echo "📝 Creating .env file..."
    cp .env.example .env
    echo "✓ .env file created. Update it with your configuration."
else
    echo "✓ .env file already exists"
fi

echo ""
echo "✅ Setup complete!"
echo ""
echo "📖 Next steps:"
echo ""
echo "1. Update .env file with your configuration:"
echo "   nano .env"
echo ""
echo "2. Run FastAPI server (Terminal 1):"
echo "   uvicorn main:app --reload"
echo ""
echo "3. Run Streamlit app (Terminal 2):"
echo "   streamlit run frontend/app.py"
echo ""
echo "Or use Docker:"
echo "   docker-compose up"
echo ""
