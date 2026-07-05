#!/bin/bash

# AI Policy Generator - Setup Script for Linux/Mac

echo ""
echo "========================================"
echo "AI Policy Generator - Setup"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python3 is not installed."
    echo "Please install Python 3.8+ first."
    exit 1
fi

echo "[1/4] Creating virtual environment..."
cd backend
python3 -m venv venv

echo "[2/4] Activating virtual environment..."
source venv/bin/activate

echo "[3/4] Installing dependencies..."
pip install -r requirements.txt

echo "[4/4] Creating .env file..."
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "Created .env file. Please edit it and add your OpenAI API key."
else
    echo ".env file already exists."
fi

echo ""
echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo "Next steps:"
echo "1. Edit backend/.env and add your OpenAI API key"
echo "2. Run: cd backend && source venv/bin/activate && python main.py"
echo "3. Open browser: http://localhost:8000"
echo ""
