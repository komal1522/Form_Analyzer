# 🔍 Smart Form Analyzer - AI/ML Project

A comprehensive AI-powered form analyzer that processes questionnaires, extracts intent using NLP, and uses RAG (Retrieval-Augmented Generation) to match answers against compliance documents.

## 🎯 Project Overview

This project automates the analysis of forms/questionnaires by:
1. **Extracting Intent** using NLP to understand what the form responses mean
2. **Matching Compliance Docs** using RAG to find relevant regulations/policies
3. **Generating Reports** with compliance scores and recommendations

## 📁 Project Structure

```
SAQ_E/
├── backend/              # FastAPI backend
│   ├── api/             # API routes
│   ├── scripts/         # Utility scripts
│   ├── main.py          # FastAPI app entry point
│   ├── database.py      # Database models
│   ├── models.py        # Pydantic models
│   ├── nlp_processor.py # NLP processing
│   ├── vector_store.py  # FAISS vector DB
│   └── rag_pipeline.py  # RAG implementation
├── frontend/            # React frontend
│   ├── src/
│   │   ├── components/  # React components
│   │   └── App.js       # Main app
│   └── package.json
├── data/                # Sample compliance documents
└── README.md
```

## 🛠️ Tech Stack

- **Backend**: FastAPI (Python)
- **Frontend**: React
- **LLM**: OpenAI GPT-3.5/4
- **Vector DB**: FAISS (local embeddings)
- **Database**: SQLite (dev) / PostgreSQL (production)
- **NLP**: OpenAI API + Sentence Transformers

## ⚡ Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- OpenAI API key

### 1. Backend Setup
```bash
cd backend
pip install -r requirements.txt

# Create .env file with your OPENAI_API_KEY
cp .env.example .env
# Edit .env and add: OPENAI_API_KEY=your_key_here

# Seed compliance documents
python scripts/seed_compliance_docs.py

# Start server
python main.py
```

### 2. Frontend Setup
```bash
cd frontend
npm install
npm start
```

### 3. Use the App
1. Open http://localhost:3000
2. Add form questions and answers
3. Click "Analyze Form"
4. View compliance report!

## 📖 Detailed Documentation

See [SETUP_GUIDE.md](./SETUP_GUIDE.md) for:
- Step-by-step explanations of each component
- How each technology works
- Troubleshooting guide
- Learning resources

## 🎓 Key Features

1. **NLP Intent Extraction**: Understands form responses using AI
2. **Semantic Search**: Finds relevant compliance docs by meaning
3. **RAG Pipeline**: Combines retrieval + generation for accurate insights
4. **Compliance Scoring**: AI-generated compliance scores and recommendations
5. **Beautiful UI**: Modern, responsive React interface

## 🔄 How It Works

```
Form Input → NLP Analysis → Vector Search → RAG Matching → Report Generation
```

1. User submits form responses
2. NLP extracts intent and categories
3. Vector DB searches for relevant compliance documents
4. RAG pipeline generates insights using matched docs
5. Report displayed with scores and recommendations

## 📝 API Endpoints

- `POST /api/submit-form` - Submit form for analysis
- `GET /api/analysis/{id}` - Get analysis results
- `POST /api/add-compliance-doc` - Add compliance document
- `GET /api/submissions` - List all submissions

API docs available at: http://localhost:8000/docs

## 🚀 Next Steps

- Add authentication
- Support file uploads
- Export reports as PDF
- Add more compliance document types
- Deploy to cloud

## 📚 Learn More

Check out [SETUP_GUIDE.md](./SETUP_GUIDE.md) for detailed explanations!

