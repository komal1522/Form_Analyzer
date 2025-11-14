"""
NLP Processor - Extracts intent and context from form responses
Uses OpenAI GPT to analyze form data and extract meaningful insights
"""

import os
from openai import OpenAI
from typing import Dict, List
from dotenv import load_dotenv
import json

load_dotenv()

class NLPProcessor:
    """Processes form data using NLP to extract intent and context"""
    
    def __init__(self):
        """Initialize OpenAI client"""
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        self.client = OpenAI(api_key=api_key)
        self.model = "gpt-3.5-turbo"  # Can be upgraded to gpt-4
    
    def extract_intent(self, form_data: Dict[str, any]) -> Dict:
        """
        Extract intent and context from form responses
        
        Args:
            form_data: Dictionary of form responses
            
        Returns:
            Dictionary with intent, categories, summary, and confidence
        """
        # Convert form data to readable text
        form_text = self._format_form_data(form_data)
        
        # Create prompt for intent extraction
        prompt = f"""Analyze the following form responses and extract:
1. Main intent/purpose of the responses
2. Key categories/topics covered
3. A concise summary
4. Confidence level (0-1) in your analysis

Form Responses:
{form_text}

Provide your analysis in JSON format with these keys:
- intent: (string) Main intent
- categories: (array of strings) Key topics
- summary: (string) Brief summary
- confidence: (float) Confidence score between 0 and 1
"""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert NLP analyst specializing in form and questionnaire analysis."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                response_format={"type": "json_object"}
            )
            
            # Parse response
            result = json.loads(response.choices[0].message.content)
            
            return {
                "intent": result.get("intent", "Unknown"),
                "categories": result.get("categories", []),
                "summary": result.get("summary", ""),
                "confidence": float(result.get("confidence", 0.5))
            }
            
        except Exception as e:
            # Fallback if API fails
            return {
                "intent": "Form Analysis",
                "categories": list(form_data.keys())[:5],
                "summary": f"Analyzed {len(form_data)} form responses",
                "confidence": 0.5
            }
    
    def _format_form_data(self, form_data: Dict) -> str:
        """Format form data into readable text"""
        formatted_lines = []
        for key, value in form_data.items():
            formatted_lines.append(f"{key}: {value}")
        return "\n".join(formatted_lines)
    
    def categorize_responses(self, form_data: Dict[str, any]) -> List[str]:
        """
        Categorize form responses into topics
        
        Args:
            form_data: Dictionary of form responses
            
        Returns:
            List of category names
        """
        form_text = self._format_form_data(form_data)
        
        prompt = f"""Categorize the following form responses into 3-5 main topics/categories.
Return only a JSON array of category names.

Form Responses:
{form_text}

Return format: ["category1", "category2", "category3"]
"""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a categorization expert."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.2,
                response_format={"type": "json_object"}
            )
            
            result = json.loads(response.choices[0].message.content)
            return result.get("categories", ["General"])
            
        except Exception as e:
            # Fallback categorization
            return ["General", "Compliance", "Security"]

