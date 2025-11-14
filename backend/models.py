"""
Pydantic Models for API Request/Response
"""

from pydantic import BaseModel, Field
from typing import List, Dict, Optional, Any
from datetime import datetime

# Request Models
class FormSubmissionRequest(BaseModel):
    """Request model for form submission"""
    form_name: str = Field(..., description="Name of the form")
    form_data: Dict[str, Any] = Field(..., description="Form responses as key-value pairs")
    
    class Config:
        json_schema_extra = {
            "example": {
                "form_name": "Security Assessment Form",
                "form_data": {
                    "question_1": "Yes, we use encryption for sensitive data",
                    "question_2": "We implement multi-factor authentication",
                    "question_3": "We conduct regular security audits"
                }
            }
        }

class ComplianceDocumentRequest(BaseModel):
    """Request model for adding compliance documents"""
    document_name: str
    document_type: str
    content: str
    metadata: Optional[Dict] = None

# Response Models
class IntentAnalysis(BaseModel):
    """NLP Intent Analysis Result"""
    intent: str = Field(..., description="Main intent extracted")
    categories: List[str] = Field(..., description="Categorized topics")
    summary: str = Field(..., description="Summary of responses")
    confidence: float = Field(..., description="Confidence score")

class MatchedDocument(BaseModel):
    """Matched compliance document"""
    document_id: int
    document_name: str
    relevance_score: float
    matched_sections: List[str]
    reason: str

class ComplianceReport(BaseModel):
    """Generated compliance report"""
    submission_id: int
    intent_analysis: IntentAnalysis
    matched_documents: List[MatchedDocument]
    compliance_score: float
    recommendations: List[str]
    generated_at: datetime

class FormSubmissionResponse(BaseModel):
    """Response model for form submission"""
    submission_id: int
    status: str
    message: str

