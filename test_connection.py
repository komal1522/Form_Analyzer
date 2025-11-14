"""Quick test to verify backend and frontend connectivity"""
import requests
import time
import sys

def test_backend():
    """Test if backend is running"""
    try:
        response = requests.get("http://localhost:8000/health", timeout=2)
        if response.status_code == 200:
            print("✅ Backend is running!")
            return True
    except:
        print("❌ Backend is not running on http://localhost:8000")
        print("   Start it with: cd backend && python main.py")
        return False

def test_frontend():
    """Test if frontend is running"""
    try:
        response = requests.get("http://localhost:3000", timeout=2)
        if response.status_code == 200:
            print("✅ Frontend is running!")
            return True
    except:
        print("❌ Frontend is not running on http://localhost:3000")
        print("   Start it with: cd frontend && npm start")
        return False

if __name__ == "__main__":
    print("Testing Smart Form Analyzer connectivity...\n")
    
    backend_ok = test_backend()
    frontend_ok = test_frontend()
    
    print("\n" + "="*50)
    if backend_ok and frontend_ok:
        print("🎉 Everything is running! Open http://localhost:3000")
    elif backend_ok:
        print("⚠️  Backend is running, but frontend is not")
    elif frontend_ok:
        print("⚠️  Frontend is running, but backend is not")
    else:
        print("❌ Neither backend nor frontend is running")
        print("\nTo start:")
        print("1. Terminal 1: cd backend && python main.py")
        print("2. Terminal 2: cd frontend && npm start")
    print("="*50)

