"""
Vector Store - FAISS-based vector database for RAG
Stores compliance documents as embeddings for semantic search
"""

import os
import pickle
import numpy as np
from typing import List, Dict, Tuple
from sentence_transformers import SentenceTransformer
import faiss
from dotenv import load_dotenv

load_dotenv()

class VectorStore:
    """FAISS-based vector store for compliance documents"""
    
    def __init__(self, dimension: int = 384):
        """
        Initialize vector store
        
        Args:
            dimension: Embedding dimension (384 for all-MiniLM-L6-v2)
        """
        self.dimension = dimension
        self.index = None
        self.documents = []  # Store document metadata
        self.embeddings_model = SentenceTransformer('all-MiniLM-L6-v2')
        self.index_path = "data/embeddings/faiss_index.index"
        self.documents_path = "data/embeddings/documents.pkl"
        
        # Create directories if they don't exist
        os.makedirs("data/embeddings", exist_ok=True)
        
        # Load existing index if available
        self._load_index()
    
    def _load_index(self):
        """Load existing FAISS index and documents"""
        try:
            if os.path.exists(self.index_path) and os.path.exists(self.documents_path):
                self.index = faiss.read_index(self.index_path)
                with open(self.documents_path, 'rb') as f:
                    self.documents = pickle.load(f)
                print(f"Loaded {len(self.documents)} documents from existing index")
            else:
                # Create new index
                self.index = faiss.IndexFlatL2(self.dimension)
                print("Created new FAISS index")
        except Exception as e:
            print(f"Error loading index: {e}. Creating new index.")
            self.index = faiss.IndexFlatL2(self.dimension)
    
    def _save_index(self):
        """Save FAISS index and documents to disk"""
        try:
            os.makedirs(os.path.dirname(self.index_path), exist_ok=True)
            faiss.write_index(self.index, self.index_path)
            with open(self.documents_path, 'wb') as f:
                pickle.dump(self.documents, f)
            print(f"Saved index with {len(self.documents)} documents")
        except Exception as e:
            print(f"Error saving index: {e}")
    
    def add_document(self, document_id: int, content: str, metadata: Dict = None):
        """
        Add a document to the vector store
        
        Args:
            document_id: Unique document ID
            content: Document text content
            metadata: Additional metadata (name, type, etc.)
        """
        # Generate embedding
        embedding = self.embeddings_model.encode(content, convert_to_numpy=True)
        embedding = embedding.reshape(1, -1).astype('float32')
        
        # Add to FAISS index
        self.index.add(embedding)
        
        # Store document metadata
        doc_metadata = {
            "id": document_id,
            "content": content,
            "metadata": metadata or {}
        }
        self.documents.append(doc_metadata)
        
        # Save index
        self._save_index()
    
    def search(self, query: str, top_k: int = 5) -> List[Dict]:
        """
        Search for similar documents using semantic search
        
        Args:
            query: Search query text
            top_k: Number of results to return
            
        Returns:
            List of matched documents with relevance scores
        """
        if self.index.ntotal == 0:
            return []
        
        # Generate query embedding
        query_embedding = self.embeddings_model.encode(query, convert_to_numpy=True)
        query_embedding = query_embedding.reshape(1, -1).astype('float32')
        
        # Search in FAISS
        distances, indices = self.index.search(query_embedding, min(top_k, self.index.ntotal))
        
        # Format results
        results = []
        for i, (distance, idx) in enumerate(zip(distances[0], indices[0])):
            if idx < len(self.documents):
                doc = self.documents[idx]
                # Convert distance to similarity score (lower distance = higher similarity)
                similarity_score = 1 / (1 + distance)
                
                results.append({
                    "document_id": doc["id"],
                    "document_name": doc["metadata"].get("name", f"Document {doc['id']}"),
                    "relevance_score": float(similarity_score),
                    "content": doc["content"][:500],  # First 500 chars
                    "metadata": doc["metadata"]
                })
        
        return results
    
    def get_document_by_id(self, document_id: int) -> Dict:
        """Get document by ID"""
        for doc in self.documents:
            if doc["id"] == document_id:
                return doc
        return None
    
    def get_all_documents(self) -> List[Dict]:
        """Get all documents"""
        return self.documents

