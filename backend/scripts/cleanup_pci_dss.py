"""
Script to remove all PCI DSS and SAQ documents from database and vector store
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import SessionLocal, ComplianceDocument, init_db
from vector_store import VectorStore
import re

def cleanup_pci_dss():
    """Remove all PCI DSS and SAQ related documents"""
    db = SessionLocal()
    
    # Find all PCI DSS and SAQ documents
    all_docs = db.query(ComplianceDocument).all()
    pci_docs = []
    
    for doc in all_docs:
        name_lower = doc.document_name.lower()
        content_lower = doc.content.lower() if doc.content else ""
        
        # Check if document contains PCI DSS or SAQ references
        if ("pci" in name_lower or "dss" in name_lower or "saq" in name_lower or
            "pci" in content_lower or "cardholder" in content_lower or
            "payment card" in content_lower):
            pci_docs.append(doc)
            print(f"Found PCI DSS/SAQ document: {doc.document_name}")
    
    if not pci_docs:
        print("No PCI DSS or SAQ documents found!")
        db.close()
        return
    
    # Delete from database
    for doc in pci_docs:
        db.delete(doc)
        print(f"Deleted from database: {doc.document_name}")
    
    db.commit()
    print(f"\nDeleted {len(pci_docs)} PCI DSS/SAQ documents from database")
    
    # Rebuild vector store without PCI DSS documents
    print("\nRebuilding vector store...")
    vector_store = VectorStore()
    
    # Delete old index files
    if os.path.exists(vector_store.index_path):
        os.remove(vector_store.index_path)
        print("Deleted old FAISS index")
    if os.path.exists(vector_store.documents_path):
        os.remove(vector_store.documents_path)
        print("Deleted old documents pickle")
    
    # Create new vector store
    vector_store = VectorStore()
    
    # Add all remaining documents to vector store
    remaining_docs = db.query(ComplianceDocument).all()
    print(f"\nAdding {len(remaining_docs)} remaining documents to vector store...")
    
    for doc in remaining_docs:
        vector_store.add_document(
            document_id=doc.id,
            content=doc.content,
            metadata={
                "name": doc.document_name,
                "type": doc.document_type
            }
        )
        print(f"Added to vector store: {doc.document_name}")
    
    db.close()
    print(f"\n[SUCCESS] Cleanup complete! Vector store now has {len(remaining_docs)} documents (all PCI DSS/SAQ removed)")

if __name__ == "__main__":
    cleanup_pci_dss()

