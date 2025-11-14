# 🔧 Fix: ERR_CONNECTION_REFUSED Error

## The Problem
Your frontend is running but can't connect to the backend because the backend server is not running.

## ✅ Solution: Start the Backend Server

### Step 1: Open a NEW Terminal Window
(Keep your frontend terminal running!)

### Step 2: Navigate to Backend Directory
```powershell
cd "C:\Users\komal.singh\OneDrive - Ampcus Inc\Desktop\SAQ_E\backend"
```

### Step 3: Start the Backend Server
```powershell
python main.py
```

### Step 4: Wait for This Message
You should see:
```
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Step 5: Test the Connection
Open in browser: http://localhost:8000/health

You should see:
```json
{"status":"healthy","service":"Smart Form Analyzer API"}
```

### Step 6: Try Your Form Again!
Now go back to your frontend (http://localhost:3000) and try submitting the form again. It should work! 🎉

## 📋 Quick Checklist

- [ ] Frontend is running on http://localhost:3000
- [ ] Backend is running on http://localhost:8000
- [ ] Backend shows "Uvicorn running" message
- [ ] http://localhost:8000/health returns JSON response
- [ ] Try submitting form again

## 🐛 Still Having Issues?

1. **Check if port 8000 is free:**
   ```powershell
   netstat -ano | findstr :8000
   ```

2. **Kill any process using port 8000:**
   ```powershell
   taskkill /PID <PID_NUMBER> /F
   ```

3. **Check for Python errors:**
   - Look at the backend terminal for error messages
   - Make sure all dependencies are installed: `pip install -r requirements.txt`

4. **Verify imports work:**
   ```powershell
   cd backend
   python -c "from main import app; print('OK')"
   ```

## 💡 Remember

You need **TWO terminals running**:
- **Terminal 1**: Frontend (`npm start` in `frontend/` folder)
- **Terminal 2**: Backend (`python main.py` in `backend/` folder)

Both must be running for the app to work!

