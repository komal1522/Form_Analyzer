# ⚡ Quick Start Guide

Get your Smart Form Analyzer running in 5 minutes!

## Step 1: Install Dependencies

### Backend (Python)
```bash
cd backend
pip install -r requirements.txt
```

### Frontend (Node.js)
```bash
cd frontend
npm install
```

## Step 2: Configure Environment

Create `backend/.env` file:
```env
OPENAI_API_KEY=your_openai_api_key_here
```

Get your API key from: https://platform.openai.com/api-keys

## Step 3: Initialize Database & Seed Documents

```bash
cd backend
python scripts/seed_compliance_docs.py
```

This will:
- Create the database
- Add sample compliance documents
- Build the vector embeddings

## Step 4: Start Backend Server

```bash
cd backend
python main.py
```

Backend runs on: http://localhost:8000
API docs: http://localhost:8000/docs

## Step 5: Start Frontend

Open a new terminal:
```bash
cd frontend
npm start
```

Frontend runs on: http://localhost:3000

## Step 6: Test It!

1. Open http://localhost:3000
2. Add a question: "Do you use encryption?"
3. Add an answer: "Yes, we use AES-256 encryption for all data"
4. Click "Analyze Form"
5. View your compliance report! 🎉

## 🎯 What Happens Behind the Scenes

1. **Form Submission** → Saved to database
2. **NLP Processing** → Extracts intent using OpenAI GPT
3. **Vector Search** → Finds relevant compliance documents
4. **RAG Generation** → Creates compliance insights
5. **Report Display** → Shows score, matches, and recommendations

## 🐛 Troubleshooting

**Backend won't start?**
- Check if port 8000 is free
- Verify OPENAI_API_KEY in .env

**Frontend can't connect?**
- Make sure backend is running
- Check browser console for errors

**No compliance docs?**
- Run `python backend/scripts/seed_compliance_docs.py` again

## 📚 Next Steps

- Read [SETUP_GUIDE.md](./SETUP_GUIDE.md) for detailed explanations
- Add your own compliance documents via API
- Customize the prompts for your use case

Happy analyzing! 🚀

