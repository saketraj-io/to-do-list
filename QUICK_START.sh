#!/bin/bash

# Quick Start Script for Task Manager on macOS/Linux

echo "============================================"
echo "  Task Manager - Full Stack Setup"
echo "============================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8+ from https://www.python.org/"
    exit 1
fi

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "ERROR: Node.js is not installed"
    echo "Please install Node.js from https://nodejs.org/"
    exit 1
fi

echo "Python version:"
python3 --version
echo ""
echo "Node.js version:"
node --version
echo ""

# Setup Backend
echo "============================================"
echo "Setting up BACKEND..."
echo "============================================"
cd todo-list-python-master

if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

echo "Activating virtual environment..."
source venv/bin/activate

echo "Installing Python dependencies..."
pip install -r requirements.txt

echo ""
echo "Backend setup complete!"
echo ""

# Setup Frontend
echo "============================================"
echo "Setting up FRONTEND..."
echo "============================================"
cd ../frontend

echo "Installing Node.js dependencies..."
npm install

echo ""
echo "Frontend setup complete!"
echo ""

echo "============================================"
echo "✓ Setup Complete!"
echo "============================================"
echo ""
echo "To start the application, open TWO terminal windows:"
echo ""
echo "Terminal 1 - Backend:"
echo "   cd todo-list-python-master"
echo "   source venv/bin/activate"
echo "   python app.py"
echo ""
echo "Terminal 2 - Frontend:"
echo "   cd frontend"
echo "   npm start"
echo ""
echo "The app will open at http://localhost:3000"
echo "API runs at http://localhost:5000"
echo ""
