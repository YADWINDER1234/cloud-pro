@echo off
REM Smart Portfolio Selector - Quick Start Script for Windows
REM This script automates the setup process

echo.
echo ============================================================
echo Smart Portfolio Selector - One-Click Setup
echo ============================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo [1/5] Python found: Checking version...
python --version

echo.
echo [2/5] Creating virtual environment...
REM Delete existing venv if it exists
if exist venv (
    echo Removing old virtual environment...
    rmdir /s /q venv
)

python -m venv venv
if errorlevel 1 (
    echo Error: Failed to create virtual environment
    pause
    exit /b 1
)

echo.
echo [3/5] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo Error: Failed to activate virtual environment
    pause
    exit /b 1
)

echo.
echo [4/5] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo [5/5] Creating .env file for local testing...
(
    echo FLASK_ENV=development
    echo FLASK_DEBUG=True
    echo SECRET_KEY=dev-secret-key-change-in-production
    echo USE_LOCAL_RESUMES=True
    echo PORT=5000
    echo HOST=0.0.0.0
) > .env

echo.
echo ============================================================
echo Setup Complete!
echo ============================================================
echo.
echo Next steps:
echo 1. Run the application: python app.py
echo 2. Open your browser: http://localhost:5000
echo 3. Test with sample job descriptions
echo.
echo To deactivate virtual environment later, type: deactivate
echo.
pause
