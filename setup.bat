@echo off
REM setup.bat - Project setup script for Windows

echo.
echo ========================================
echo  ML Prediction Dashboard - Setup
echo ========================================
echo.

REM Check Python version
echo Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    pause
    exit /b 1
)

REM Create virtual environment
echo.
echo Creating virtual environment...
python -m venv venv

if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)

REM Activate virtual environment
echo.
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo.
echo Upgrading pip...
python -m pip install --upgrade pip setuptools wheel

REM Install dependencies
echo.
echo Installing dependencies...
pip install -r requirements.txt

if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

REM Create .env file
if not exist .env (
    echo.
    echo Creating .env file...
    copy .env.example .env
    echo .env file created. Update it with your configuration.
) else (
    echo .env file already exists
)

echo.
echo ========================================
echo  Setup Complete!
echo ========================================
echo.
echo Next steps:
echo.
echo 1. Update .env file with your configuration
echo    (Open .env in your text editor)
echo.
echo 2. Run FastAPI server (Command Prompt 1):
echo    uvicorn main:app --reload
echo.
echo 3. Run Streamlit app (Command Prompt 2):
echo    streamlit run frontend/app.py
echo.
echo Or use Docker:
echo    docker-compose up
echo.
pause
