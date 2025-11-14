"""
API Routes - Endpoints for form submission and analysis
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from typing import List

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import get_db, FormSubmission, ComplianceDocument, AnalysisResult, init_db
from models import (
    FormSubmissionRequest, 
    FormSubmissionResponse,
    ComplianceDocumentRequest,
    ComplianceReport,
    IntentAnalysis,
    MatchedDocument
)
from nlp_processor import NLPProcessor
from rag_pipeline import RAGPipeline

router = APIRouter()

# Initialize components (lazy initialization to handle missing API key)
nlp_processor = None
rag_pipeline = None

def get_nlp_processor():
    """Get or initialize NLP processor"""
    global nlp_processor
    if nlp_processor is None:
        try:
            nlp_processor = NLPProcessor()
        except ValueError as e:
            print(f"Warning: {e}. Some features may not work without OpenAI API key.")
            return None
    return nlp_processor

def get_rag_pipeline():
    """Get or initialize RAG pipeline"""
    global rag_pipeline
    if rag_pipeline is None:
        try:
            rag_pipeline = RAGPipeline()
        except Exception as e:
            print(f"Warning: Could not initialize RAG pipeline: {e}")
            return None
    return rag_pipeline

# Initialize database on startup
init_db()

@router.post("/submit-form", response_model=FormSubmissionResponse)
async def submit_form(
    request: FormSubmissionRequest,
    db: Session = Depends(get_db)
    # Uncomment for authentication:
    # current_user: User = Depends(get_current_user)
):
    """
    Submit a form for analysis
    
    Step 1: Store form submission in database
    Step 2: Process with NLP to extract intent
    Step 3: Use RAG to match compliance documents
    Step 4: Generate compliance report
    """
    try:
        # Step 1: Save form submission
        submission = FormSubmission(
            form_name=request.form_name,
            form_data=request.form_data,
            status="processing"
        )
        db.add(submission)
        db.commit()
        db.refresh(submission)
        
        # Step 2: Extract intent using NLP
        nlp = get_nlp_processor()
        if nlp:
            intent_result = nlp.extract_intent(request.form_data)
        else:
            # Fallback if API key not configured
            intent_result = {
                "intent": "Form Analysis",
                "categories": list(request.form_data.keys())[:3],
                "summary": f"Analyzed {len(request.form_data)} form responses",
                "confidence": 0.5
            }
        
        # Step 3: Match to compliance documents using RAG
        rag = get_rag_pipeline()
        if rag:
            matched_docs = rag.match_to_compliance_docs(
                request.form_data,
                intent_result["summary"]
            )
            
            # Step 4: Generate compliance insights
            insights = rag.generate_compliance_insights(
                request.form_data,
                matched_docs
            )
        else:
            # Fallback if RAG not available
            matched_docs = []
            insights = {
                "compliance_score": 0.5,
                "recommendations": [
                    "Please configure OpenAI API key for full analysis",
                    "Review form responses manually",
                    "Add compliance documents to the system"
                ]
            }
        
        # Step 5: Save analysis result
        analysis_result = AnalysisResult(
            submission_id=submission.id,
            intent_summary=intent_result["summary"],
            matched_documents=matched_docs,
            compliance_report={
                "compliance_score": insights["compliance_score"],
                "recommendations": insights["recommendations"]
            }
        )
        db.add(analysis_result)
        
        # Update submission status
        submission.status = "completed"
        db.commit()
        
        return FormSubmissionResponse(
            submission_id=submission.id,
            status="completed",
            message="Form analyzed successfully"
        )
        
    except Exception as e:
        if submission:
            submission.status = "failed"
            db.commit()
        raise HTTPException(status_code=500, detail=f"Error processing form: {str(e)}")


@router.get("/analysis/{submission_id}", response_model=ComplianceReport)
async def get_analysis(
    submission_id: int,
    db: Session = Depends(get_db)
):
    """Get analysis results for a submission"""
    analysis = db.query(AnalysisResult).filter(
        AnalysisResult.submission_id == submission_id
    ).first()
    
    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found")
    
    # Format response
    intent_analysis = IntentAnalysis(
        intent=analysis.intent_summary.split(".")[0] if analysis.intent_summary else "Unknown",
        categories=[],
        summary=analysis.intent_summary or "",
        confidence=0.8
    )
    
    matched_docs = [
        MatchedDocument(**doc) for doc in analysis.matched_documents
    ]
    
    report = analysis.compliance_report or {}
    
    return ComplianceReport(
        submission_id=submission_id,
        intent_analysis=intent_analysis,
        matched_documents=matched_docs,
        compliance_score=report.get("compliance_score", 0.5),
        recommendations=report.get("recommendations", []),
        generated_at=analysis.created_at
    )


@router.post("/add-compliance-doc")
async def add_compliance_document(
    request: ComplianceDocumentRequest,
    db: Session = Depends(get_db)
):
    """
    Add a compliance document to the vector store
    
    This allows you to upload compliance documents that will be
    used for RAG matching against form submissions
    """
    try:
        # Save to database
        doc = ComplianceDocument(
            document_name=request.document_name,
            document_type=request.document_type,
            content=request.content,
            doc_metadata=request.metadata or {}
        )
        db.add(doc)
        db.commit()
        db.refresh(doc)
        
        # Add to vector store for RAG
        rag = get_rag_pipeline()
        if rag:
            metadata_dict = {
                "name": request.document_name,
                "type": request.document_type
            }
            if request.metadata:
                metadata_dict.update(request.metadata)
            
            rag.vector_store.add_document(
                document_id=doc.id,
                content=request.content,
                metadata=metadata_dict
            )
        else:
            raise HTTPException(
                status_code=500, 
                detail="RAG pipeline not initialized. Please check OpenAI API key configuration."
            )
        
        return {
            "message": "Compliance document added successfully",
            "document_id": doc.id
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error adding document: {str(e)}")


@router.get("/submissions")
async def get_submissions(db: Session = Depends(get_db)):
    """Get all form submissions"""
    submissions = db.query(FormSubmission).all()
    return [
        {
            "id": s.id,
            "form_name": s.form_name,
            "status": s.status,
            "created_at": s.created_at
        }
        for s in submissions
    ]

