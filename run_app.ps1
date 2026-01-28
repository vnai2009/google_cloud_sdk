# Smart Commute Advisor - Startup Script for Windows PowerShell

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   Smart Commute Advisor - Web App" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
try {
    $pythonVersion = python --version 2>&1
    Write-Host "[1/3] Python Installation Found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "[ERROR] Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python 3.9+ from https://python.org" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""
Write-Host "[2/3] Installing required packages..." -ForegroundColor Yellow
Write-Host "Please wait, this may take a minute on first run..." -ForegroundColor Gray

# Install requirements
pip install -q -r requirements.txt

if ($LASTEXITCODE -ne 0) {
    Write-Host "[ERROR] Failed to install packages" -ForegroundColor Red
    Write-Host "Try running: pip install -r requirements.txt" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "Installation Complete!" -ForegroundColor Green
Write-Host ""
Write-Host "[3/3] Starting Smart Commute Advisor Web App..." -ForegroundColor Yellow
Write-Host ""
Write-Host "Your app will open in a browser at: http://localhost:8501" -ForegroundColor Cyan
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Gray
Write-Host ""

# Run the app
streamlit run commute_advisor_app.py
