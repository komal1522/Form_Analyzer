"""
RAG Pipeline - Retrieval-Augmented Generation
Matches form answers to compliance documents and generates insights
"""

from typing import Dict, List
from vector_store import VectorStore
from nlp_processor import NLPProcessor
import os
from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv()

class RAGPipeline:
    """RAG pipeline for matching form answers to compliance documents"""
    
    def __init__(self):
        """Initialize RAG pipeline components"""
        self.vector_store = VectorStore()
        # Initialize NLP processor only if API key is available
        try:
            self.nlp_processor = NLPProcessor()
        except ValueError:
            self.nlp_processor = None
        api_key = os.getenv("OPENAI_API_KEY")
        if api_key:
            self.llm_client = OpenAI(api_key=api_key)
        else:
            self.llm_client = None
    
    def match_to_compliance_docs(self, form_data: Dict[str, any], intent_summary: str) -> List[Dict]:
        """
        Match form responses to relevant compliance documents
        
        Args:
            form_data: Form responses
            intent_summary: NLP-extracted intent summary
            
        Returns:
            List of matched documents with relevance scores
        """
        # Create search query from form data and intent
        search_query = self._create_search_query(form_data, intent_summary)
        
        # Search vector store
        matched_docs = self.vector_store.search(search_query, top_k=5)
        
        # Format results
        results = []
        for doc in matched_docs:
            # Extract relevant sections
            matched_sections = self._extract_relevant_sections(
                doc["content"], 
                form_data
            )
            
            results.append({
                "document_id": doc["document_id"],
                "document_name": doc["document_name"],
                "relevance_score": doc["relevance_score"],
                "matched_sections": matched_sections,
                "reason": f"Matched based on: {intent_summary[:100]}"
            })
        
        return results
    
    def _create_search_query(self, form_data: Dict, intent_summary: str) -> str:
        """Create search query from form data"""
        # Combine key form responses with intent
        key_responses = " ".join([
            f"{key}: {value}" 
            for key, value in list(form_data.items())[:5]
        ])
        return f"{intent_summary} {key_responses}"
    
    def _extract_relevant_sections(self, document_content: str, form_data: Dict) -> List[str]:
        """Extract relevant sections from document based on form data"""
        # Simple keyword-based extraction
        # In production, use more sophisticated methods
        keywords = []
        for value in form_data.values():
            if isinstance(value, str) and len(value) > 10:
                # Extract key terms
                words = value.lower().split()[:5]
                keywords.extend(words)
        
        # Find sentences containing keywords
        sentences = document_content.split('.')
        relevant_sentences = []
        
        for sentence in sentences[:20]:  # Check first 20 sentences
            sentence_lower = sentence.lower()
            if any(keyword in sentence_lower for keyword in keywords[:10]):
                relevant_sentences.append(sentence.strip())
        
        return relevant_sentences[:3]  # Return top 3 relevant sections
    
    def generate_compliance_insights(self, form_data: Dict, matched_docs: List[Dict]) -> Dict:
        """
        Generate compliance insights using LLM
        
        Args:
            form_data: Form responses
            matched_docs: Matched compliance documents
            
        Returns:
            Dictionary with compliance score and recommendations
        """
        if not self.llm_client:
            # Fallback without LLM
            return {
                "compliance_score": 0.75,
                "recommendations": [
                    "Review matched compliance documents",
                    "Ensure all requirements are met",
                    "Schedule compliance audit"
                ]
            }
        
        # Prepare context
        matched_docs_summary = "\n".join([
            f"- {doc['document_name']} (Relevance: {doc['relevance_score']:.2f})"
            for doc in matched_docs[:3]
        ])
        
        prompt = f"""Based on the form responses and matched compliance documents, provide:
1. A compliance score (0-1)
2. 3-5 specific recommendations

Form Responses Summary:
{json.dumps(form_data, indent=2)[:500]}

Matched Compliance Documents:
{matched_docs_summary}

Provide JSON response with:
- compliance_score: (float) Score between 0 and 1
- recommendations: (array of strings) Specific actionable recommendations
"""
        
        try:
            response = self.llm_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a compliance expert analyzing form responses against regulations."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                response_format={"type": "json_object"}
            )
            
            result = json.loads(response.choices[0].message.content)
            return {
                "compliance_score": float(result.get("compliance_score", 0.5)),
                "recommendations": result.get("recommendations", [])
            }
            
        except Exception as e:
            print(f"Error generating insights: {e}")
            return {
                "compliance_score": 0.5,
                "recommendations": ["Unable to generate insights. Please review manually."]
            }

