@echo off
REM Smart Commute Advisor - Startup Script for Windows

echo ========================================
echo   Smart Commute Advisor - Web App
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.9+ from python.org
    pause
    exit /b 1
)

echo [1/3] Checking Python installation...
python --version
echo.

REM Install requirements
echo [2/3] Installing required packages...
echo Please wait, this may take a minute on first run...
pip install -q -r requirements.txt

if %errorlevel% neq 0 (
    echo Error: Failed to install packages
    echo Please try: pip install -r requirements.txt
    pause
    exit /b 1
)

echo Done!
echo.

REM Run the app
echo [3/3] Starting Smart Commute Advisor Web App...
echo.
echo Your app will open in a browser at: http://localhost:8501
echo Press Ctrl+C to stop the server
echo.
pause

python -m streamlit run commute_advisor_app.py
