@echo off
echo.
echo 🏥 FemPharma AI - Drug Risk Prediction System
echo ============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.7+ and try again
    echo.
    pause
    exit /b 1
)

echo 📦 Installing/updating requirements...
pip install -r requirements.txt --quiet

if errorlevel 1 (
    echo ⚠️ Some packages may have failed to install, but continuing...
)

echo.
echo 🚀 Starting website...
echo.

REM Run the startup script
python run_website.py

pause
