# 🔧 Troubleshooting Guide

## Error: `ERR_CONNECTION_REFUSED` or `Failed to fetch`

This means the **backend server is not running**.

### Solution:

**Open a NEW terminal window** and run:

```powershell
cd "C:\Users\komal.singh\OneDrive - Ampcus Inc\Desktop\SAQ_E\backend"
python main.py
```

You should see:
```
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Verify Backend is Running:

1. Open browser: http://localhost:8000/health
2. You should see: `{"status":"healthy","service":"Smart Form Analyzer API"}`
3. Or check API docs: http://localhost:8000/docs

### Common Issues:

#### 1. Port 8000 Already in Use
```powershell
# Find what's using port 8000
netstat -ano | findstr :8000

# Kill the process (replace PID with actual process ID)
taskkill /PID <PID> /F
```

#### 2. Python Module Not Found
```powershell
cd backend
pip install -r requirements.txt
```

#### 3. Database Error
```powershell
cd backend
python scripts/seed_compliance_docs.py
```

#### 4. Import Errors
Make sure you're running from the `backend` directory:
```powershell
cd backend
python main.py
```

## Frontend Can't Connect to Backend

### Check CORS Settings

Make sure `backend/main.py` has:
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Check Backend URL

In `frontend/src/App.js`, verify:
```javascript
const response = await fetch('http://localhost:8000/api/submit-form', {
```

## Both Servers Must Be Running

✅ **Terminal 1** - Backend (port 8000)
✅ **Terminal 2** - Frontend (port 3000)

## Quick Test

Run this to test connectivity:
```powershell
python test_connection.py
```

## Still Having Issues?

1. Check backend terminal for error messages
2. Check browser console (F12) for errors
3. Verify both servers are running on correct ports
4. Try restarting both servers

