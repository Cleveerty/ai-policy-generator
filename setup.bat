@echo off
REM AI Policy Generator - Setup Script for Windows

echo.
echo ========================================
echo AI Policy Generator - Setup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

echo [1/4] Creating virtual environment...
cd backend
python -m venv venv

echo [2/4] Activating virtual environment...
call venv\Scripts\activate.bat

echo [3/4] Installing dependencies...
pip install -r requirements.txt

echo [4/4] Creating .env file...
if not exist ".env" (
    copy .env.example .env
    echo Created .env file. Please edit it and add your OpenAI API key.
) else (
    echo .env file already exists.
)

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Edit backend\.env and add your OpenAI API key
echo 2. Run: cd backend && venv\Scripts\activate && python main.py
echo 3. Open browser: http://localhost:8000
echo.
pause
