"""
Database Configuration
Supports both PostgreSQL and MongoDB
"""

from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

# Database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./form_analyzer.db")

# SQLAlchemy setup
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Database Models
class FormSubmission(Base):
    """Model for storing form submissions"""
    __tablename__ = "form_submissions"
    
    id = Column(Integer, primary_key=True, index=True)
    form_name = Column(String, index=True)
    form_data = Column(JSON)  # Stores the form responses as JSON
    created_at = Column(DateTime, default=datetime.utcnow)
    status = Column(String, default="pending")  # pending, processed, completed

class ComplianceDocument(Base):
    """Model for storing compliance documents metadata"""
    __tablename__ = "compliance_documents"
    
    id = Column(Integer, primary_key=True, index=True)
    document_name = Column(String, index=True)
    document_type = Column(String)  # policy, guideline, regulation, etc.
    content = Column(Text)  # Full text content
    doc_metadata = Column(JSON)  # Additional metadata (renamed from metadata to avoid SQLAlchemy conflict)
    created_at = Column(DateTime, default=datetime.utcnow)

class AnalysisResult(Base):
    """Model for storing analysis results"""
    __tablename__ = "analysis_results"
    
    id = Column(Integer, primary_key=True, index=True)
    submission_id = Column(Integer, index=True)
    intent_summary = Column(Text)  # NLP extracted intent
    matched_documents = Column(JSON)  # RAG matched documents
    compliance_report = Column(JSON)  # Generated report
    created_at = Column(DateTime, default=datetime.utcnow)

# Create tables
def init_db():
    """Initialize database tables"""
    Base.metadata.create_all(bind=engine)

# Dependency to get DB session
def get_db():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

