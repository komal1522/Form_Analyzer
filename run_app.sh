#!/bin/bash

echo "========================================"
echo "Smart Form Analyzer - Starting App"
echo "========================================"
echo ""

echo "Step 1: Checking backend setup..."
cd backend

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

source venv/bin/activate

echo "Installing/updating dependencies..."
pip install -q -r requirements.txt

echo ""
echo "Step 2: Checking .env file..."
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo ""
    echo "⚠️  IMPORTANT: Please edit backend/.env and add your OPENAI_API_KEY"
    echo "   Get your API key from: https://platform.openai.com/api-keys"
    echo ""
    read -p "Press enter to continue..."
fi

echo ""
echo "Step 3: Initializing database and seeding documents..."
python scripts/seed_compliance_docs.py

echo ""
echo "Step 4: Starting backend server..."
echo "Backend will run on http://localhost:8000"
echo "API docs: http://localhost:8000/docs"
echo ""
python main.py &
BACKEND_PID=$!

echo ""
echo "Step 5: Waiting 5 seconds for backend to start..."
sleep 5

echo ""
echo "Step 6: Starting frontend..."
cd ../frontend

if [ ! -d "node_modules" ]; then
    echo "Installing frontend dependencies..."
    npm install
fi

echo ""
echo "Frontend will run on http://localhost:3000"
echo ""
npm start &
FRONTEND_PID=$!

echo ""
echo "========================================"
echo "✅ App is starting!"
echo "========================================"
echo "Backend: http://localhost:8000"
echo "Frontend: http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop both servers"
echo ""

# Wait for user interrupt
trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit" INT
wait

