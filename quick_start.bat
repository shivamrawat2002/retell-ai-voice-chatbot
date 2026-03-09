@echo off
REM Retell AI + Groq Chatbot - Quick Start Script for Windows

echo.
echo 🤖 Retell AI + Groq Chatbot - Quick Start
echo ==========================================
echo.

REM Check Python
echo [1/5] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found. Please install Python 3.8+
    pause
    exit /b 1
)
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo ✓ Python %PYTHON_VERSION% found
echo.

REM Check .env file
echo [2/5] Checking environment configuration...
if not exist "backend\.env" (
    echo ❌ .env file not found in backend\
    echo.
    echo Please create backend\.env file with:
    echo GROQ_API_KEY=your_groq_key_here
    echo RETELL_API_KEY=your_retell_key_here
    echo.
    echo Steps:
    echo 1. Get free Groq key: https://console.groq.com
    echo 2. Copy backend\.env.example to backend\.env
    echo 3. Add your API keys
    pause
    exit /b 1
)
echo ✓ .env file found
echo.

REM Install backend dependencies
echo [3/5] Installing backend dependencies...
cd backend
pip install -q -r requirements.txt
cd ..
echo ✓ Backend dependencies installed
echo.

REM Install frontend dependencies
echo [4/5] Installing frontend dependencies...
cd frontend
pip install -q -r requirements.txt
cd ..
echo ✓ Frontend dependencies installed
echo.

REM Ready
echo [5/5] Starting services...
echo.
echo ==========================================
echo ✓ All checks passed!
echo ==========================================
echo.
echo Start the backend in Command Prompt 1:
echo cd backend ^&^& python main.py
echo.
echo Start the frontend in Command Prompt 2:
echo cd frontend ^&^& streamlit run app.py
echo.
echo Then open: http://localhost:8501
echo.
echo Enjoy chatting! 🎉
echo.
pause
