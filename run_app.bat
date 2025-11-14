@echo off
echo ========================================
echo Smart Form Analyzer - Starting App
echo ========================================
echo.

echo Step 1: Checking backend setup...
cd backend
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)
call venv\Scripts\activate

echo Installing/updating dependencies...
pip install -q -r requirements.txt

echo.
echo Step 2: Checking .env file...
if not exist ".env" (
    echo Creating .env file...
    copy .env.example .env
    echo.
    echo ⚠️  IMPORTANT: Please edit backend\.env and add your OPENAI_API_KEY
    echo    Get your API key from: https://platform.openai.com/api-keys
    echo.
    pause
)

echo.
echo Step 3: Initializing database and seeding documents...
python scripts\seed_compliance_docs.py

echo.
echo Step 4: Starting backend server...
echo Backend will run on http://localhost:8000
echo API docs: http://localhost:8000/docs
echo.
start "Backend Server" cmd /k "python main.py"

echo.
echo Step 5: Waiting 5 seconds for backend to start...
timeout /t 5 /nobreak >nul

echo.
echo Step 6: Starting frontend...
cd ..\frontend
if not exist "node_modules" (
    echo Installing frontend dependencies...
    call npm install
)

echo.
echo Frontend will run on http://localhost:3000
echo.
start "Frontend Server" cmd /k "npm start"

echo.
echo ========================================
echo ✅ App is starting!
echo ========================================
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo.
echo Press any key to exit this window...
pause >nul

