#!/bin/bash

# Smart Portfolio Selector - Quick Start Script for macOS/Linux
# This script automates the setup process

echo ""
echo "============================================================"
echo "Smart Portfolio Selector - One-Click Setup"
echo "============================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    echo "Please install Python 3.8+ from https://www.python.org/"
    echo ""
    echo "macOS (using Homebrew):"
    echo "  brew install python@3.9"
    echo ""
    echo "Linux (Ubuntu/Debian):"
    echo "  sudo apt update"
    echo "  sudo apt install python3.9 python3-pip python3-venv"
    exit 1
fi

echo "[1/5] Python found: Checking version..."
python3 --version

echo ""
echo "[2/5] Creating virtual environment..."
# Delete existing venv if it exists
if [ -d "venv" ]; then
    echo "Removing old virtual environment..."
    rm -rf venv
fi

python3 -m venv venv
if [ $? -ne 0 ]; then
    echo "Error: Failed to create virtual environment"
    exit 1
fi

echo ""
echo "[3/5] Activating virtual environment..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "Error: Failed to activate virtual environment"
    exit 1
fi

echo ""
echo "[4/5] Installing dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "Error: Failed to install dependencies"
    exit 1
fi

echo ""
echo "[5/5] Creating .env file for local testing..."
cat > .env << EOF
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=dev-secret-key-change-in-production
USE_LOCAL_RESUMES=True
PORT=5000
HOST=0.0.0.0
EOF

echo ""
echo "============================================================"
echo "Setup Complete!"
echo "============================================================"
echo ""
echo "Next steps:"
echo "1. Activate virtual environment:"
echo "   source venv/bin/activate"
echo ""
echo "2. Run the application:"
echo "   python app.py"
echo ""
echo "3. Open your browser:"
echo "   http://localhost:5000"
echo ""
echo "4. Test with sample job descriptions"
echo ""
echo "To deactivate virtual environment later, type: deactivate"
echo ""
