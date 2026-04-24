@echo off
REM Quick Start Script for Task Manager on Windows

echo ============================================
echo  Task Manager - Full Stack Setup
echo ============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Node.js is not installed or not in PATH
    echo Please install Node.js from https://nodejs.org/
    pause
    exit /b 1
)

echo Python version:
python --version
echo.
echo Node.js version:
node --version
echo.

REM Setup Backend
echo ============================================
echo Setting up BACKEND...
echo ============================================
cd todo-list-python-master

if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Installing Python dependencies...
pip install -r requirements.txt

echo.
echo Backend setup complete!
echo.

REM Setup Frontend
echo ============================================
echo Setting up FRONTEND...
echo ============================================
cd ..\frontend

echo Installing Node.js dependencies...
call npm install

echo.
echo Frontend setup complete!
echo.

echo ============================================
echo ✓ Setup Complete!
echo ============================================
echo.
echo To start the application, open TWO terminal windows:
echo.
echo Terminal 1 - Backend:
echo   cd todo-list-python-master
echo   venv\Scripts\activate
echo   python app.py
echo.
echo Terminal 2 - Frontend:
echo   cd frontend
echo   npm start
echo.
echo The app will open at http://localhost:3000
echo API runs at http://localhost:5000
echo.
pause
