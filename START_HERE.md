# 🚀 Quick Start - Run Your App!

## Step 1: Open Two Terminal Windows

You need to run backend and frontend in separate terminals.

## Step 2: Start Backend (Terminal 1)

```powershell
cd "C:\Users\komal.singh\OneDrive - Ampcus Inc\Desktop\SAQ_E\backend"

# Install dependencies (first time only)
python -m pip install -r requirements.txt

# Seed compliance documents (first time only)
python scripts\seed_compliance_docs.py

# Start backend server
python main.py
```

**Backend will run on:** http://localhost:8000
**API Docs:** http://localhost:8000/docs

Wait until you see: `INFO:     Uvicorn running on http://0.0.0.0:8000`

## Step 3: Start Frontend (Terminal 2)

Open a NEW terminal window:

```powershell
cd "C:\Users\komal.singh\OneDrive - Ampcus Inc\Desktop\SAQ_E\frontend"

# Install dependencies (first time only)
npm install

# Start frontend
npm start
```

**Frontend will run on:** http://localhost:3000

The browser should open automatically!

## Step 4: Use the App! 🎉

1. Open http://localhost:3000 in your browser
2. Add form questions and answers
3. Click "Analyze Form"
4. View your compliance report!

## ⚠️ Important: OpenAI API Key

If you want full AI features, add your OpenAI API key to `backend/.env`:

```
OPENAI_API_KEY=your_key_here
```

Get your key from: https://platform.openai.com/api-keys

**Note:** The app will work without the API key but with limited features (fallback mode).

## 🐛 Troubleshooting

**Backend won't start?**
- Check if port 8000 is free
- Make sure all dependencies are installed
- Check for error messages in the terminal

**Frontend can't connect?**
- Make sure backend is running first
- Check browser console (F12) for errors
- Verify CORS settings in `backend/main.py`

**No compliance documents?**
- Run `python backend\scripts\seed_compliance_docs.py` again

## 📝 What's Running?

- **Backend (FastAPI):** http://localhost:8000
- **Frontend (React):** http://localhost:3000
- **API Documentation:** http://localhost:8000/docs

Enjoy your Smart Form Analyzer! 🚀

