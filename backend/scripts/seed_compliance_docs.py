"""
Script to seed sample compliance documents into the database and vector store
Run this after setting up the backend to populate initial compliance documents
"""

import sys
import os
import logging
import argparse
from typing import Dict, List, Tuple

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import SessionLocal, ComplianceDocument, init_db
from vector_store import VectorStore
from dotenv import load_dotenv

load_dotenv()

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def clean_content(content: str) -> str:
    """Clean and normalize document content"""
    if not content:
        return ""
    # Remove leading/trailing whitespace and normalize newlines
    lines = [line.strip() for line in content.split('\n')]
    return ' '.join(line for line in lines if line)


def validate_document(doc_data: Dict) -> Tuple[bool, str]:
    """Validate document data before insertion"""
    if not doc_data.get("name") or not doc_data["name"].strip():
        return False, "Document name is required"
    
    if not doc_data.get("type") or not doc_data["type"].strip():
        return False, "Document type is required"
    
    content = clean_content(doc_data.get("content", ""))
    if not content or len(content) < 10:
        return False, "Document content is too short (minimum 10 characters)"
    
    return True, ""


def seed_documents(force_update: bool = False, dry_run: bool = False) -> Dict[str, int]:
    """
    Seed sample compliance documents
    
    Args:
        force_update: If True, update existing documents instead of skipping
        dry_run: If True, don't make any changes, just show what would happen
    
    Returns:
        Dictionary with statistics: added, updated, skipped, failed, total
    """
    stats = {
        "added": 0,
        "updated": 0,
        "skipped": 0,
        "failed": 0,
        "total": 0
    }
    
    # Generic compliance and security documents
    documents = [
        {
            "name": "Data Encryption Standards",
            "type": "security_policy",
            "content": """All sensitive data must be encrypted both at rest and in transit. Organizations should use 
            industry-standard encryption algorithms such as AES-256 for data at rest and TLS 1.3 or higher for data in transit. 
            Encryption keys must be managed securely with proper key rotation policies. Access to encryption keys should be 
            restricted to authorized personnel only and logged for audit purposes."""
        },
        {
            "name": "Access Control and Authentication",
            "type": "security_policy",
            "content": """Organizations must implement strong access control measures including multi-factor authentication 
            for all user accounts accessing sensitive systems. User access should follow the principle of least privilege, 
            granting only the minimum permissions necessary for job functions. Regular access reviews must be conducted to ensure 
            access rights remain appropriate. All access attempts should be logged and monitored for suspicious activity."""
        },
        {
            "name": "Network Security Guidelines",
            "type": "security_policy",
            "content": """Network infrastructure must be secured through proper firewall configurations, network segmentation, 
            and intrusion detection systems. All network traffic should be monitored and logged. Remote access must be secured 
            through VPN or other secure channels. Wireless networks must use strong encryption and authentication mechanisms. 
            Regular security assessments and penetration testing should be conducted to identify vulnerabilities."""
        },
        {
            "name": "Data Privacy and Protection",
            "type": "compliance_policy",
            "content": """Organizations must protect personal and sensitive information in accordance with applicable privacy laws. 
            Data collection should be limited to what is necessary for business purposes. Individuals must be informed about 
            how their data is collected, used, and stored. Data retention policies must be established and followed. 
            When data is no longer needed, it should be securely deleted or anonymized."""
        },
        {
            "name": "Incident Response and Monitoring",
            "type": "security_policy",
            "content": """Organizations must have an incident response plan in place to handle security breaches and data incidents. 
            Security monitoring systems should be implemented to detect anomalies and potential threats. All security incidents must be 
            documented, investigated, and reported according to regulatory requirements. Regular security awareness training should 
            be provided to all employees. Backup and disaster recovery procedures must be tested regularly."""
        },
        {
            "name": "System Security and Hardening",
            "type": "security_policy",
            "content": """All systems must be hardened according to security best practices. Default passwords and configurations 
            must be changed. Unnecessary services and ports should be disabled. Operating systems and applications must be kept 
            up to date with security patches. Antivirus and anti-malware software should be installed and kept current. 
            System configurations should be documented and reviewed regularly."""
        },
        {
            "name": "Vendor and Third-Party Management",
            "type": "compliance_policy",
            "content": """Organizations must assess and manage risks associated with third-party vendors and service providers. 
            Vendor contracts should include security and compliance requirements. Regular security assessments of vendors should 
            be conducted. Organizations must ensure vendors have appropriate security controls in place. Data shared with vendors 
            must be protected according to the same standards as internal data."""
        },
        {
            "name": "Business Continuity and Disaster Recovery",
            "type": "compliance_policy",
            "content": """Organizations must have business continuity and disaster recovery plans to ensure operations can continue 
            during disruptions. Critical systems and data must be backed up regularly and backups tested for recoverability. 
            Recovery time objectives (RTO) and recovery point objectives (RPO) should be defined for critical systems. 
            Plans must be documented, reviewed, and updated regularly. Staff should be trained on their roles during incidents."""
        }
    ]
    
    stats["total"] = len(documents)
    
    if dry_run:
        logger.info("=" * 60)
        logger.info("DRY RUN MODE - No changes will be made")
        logger.info("=" * 60)
    
    # Initialize database and vector store
    try:
        init_db()
        db = SessionLocal()
        vector_store = VectorStore()
    except Exception as e:
        logger.error(f"Failed to initialize database or vector store: {e}")
        return stats
    
    try:
        logger.info(f"Seeding {len(documents)} compliance documents...")
        
        for idx, doc_data in enumerate(documents, 1):
            doc_name = doc_data["name"]
            logger.info(f"[{idx}/{len(documents)}] Processing: {doc_name}")
            
            # Validate document
            is_valid, error_msg = validate_document(doc_data)
            if not is_valid:
                logger.error(f"  ✗ Validation failed: {error_msg}")
                stats["failed"] += 1
                continue
            
            # Clean content
            cleaned_content = clean_content(doc_data["content"])
            
            try:
                # Check if document already exists
                existing = db.query(ComplianceDocument).filter(
                    ComplianceDocument.document_name == doc_data["name"]
                ).first()
                
                if existing:
                    if force_update:
                        if dry_run:
                            logger.info(f"  [DRY RUN] Would update: {doc_name}")
                        else:
                            # Update existing document
                            existing.document_type = doc_data["type"]
                            existing.content = cleaned_content
                            existing.doc_metadata = {"source": "seed_script", "updated": True}
                            db.commit()
                            db.refresh(existing)
                            
                            # Update vector store (remove old, add new)
                            # Note: Vector store doesn't have update, so we'd need to rebuild or add update method
                            vector_store.add_document(
                                document_id=existing.id,
                                content=cleaned_content,
                                metadata={
                                    "name": doc_data["name"],
                                    "type": doc_data["type"]
                                }
                            )
                            logger.info(f"  ✓ Updated: {doc_name}")
                        stats["updated"] += 1
                    else:
                        logger.info(f"  ⊙ Skipped (already exists): {doc_name}")
                        stats["skipped"] += 1
                    continue
                
                if dry_run:
                    logger.info(f"  [DRY RUN] Would add: {doc_name}")
                    stats["added"] += 1
                    continue
                
                # Add to database
                doc = ComplianceDocument(
                    document_name=doc_data["name"],
                    document_type=doc_data["type"],
                    content=cleaned_content,
                    doc_metadata={"source": "seed_script"}
                )
                db.add(doc)
                db.commit()
                db.refresh(doc)
                
                # Add to vector store
                try:
                    vector_store.add_document(
                        document_id=doc.id,
                        content=cleaned_content,
                        metadata={
                            "name": doc_data["name"],
                            "type": doc_data["type"]
                        }
                    )
                    logger.info(f"  ✓ Added: {doc_name}")
                    stats["added"] += 1
                except Exception as e:
                    # Rollback database if vector store fails
                    logger.error(f"  ✗ Vector store failed for {doc_name}: {e}")
                    db.rollback()
                    stats["failed"] += 1
                    
            except Exception as e:
                logger.error(f"  ✗ Failed to process {doc_name}: {e}")
                db.rollback()
                stats["failed"] += 1
        
        # Verify results
        if not dry_run:
            total_in_db = db.query(ComplianceDocument).count()
            logger.info(f"\nVerification: {total_in_db} total documents in database")
        
    except Exception as e:
        logger.error(f"Critical error during seeding: {e}", exc_info=True)
        db.rollback()
    finally:
        db.close()
    
    # Print summary
    logger.info("\n" + "=" * 60)
    logger.info("SEEDING SUMMARY")
    logger.info("=" * 60)
    logger.info(f"Total documents:     {stats['total']}")
    logger.info(f"Added:               {stats['added']}")
    logger.info(f"Updated:             {stats['updated']}")
    logger.info(f"Skipped:              {stats['skipped']}")
    logger.info(f"Failed:               {stats['failed']}")
    logger.info("=" * 60)
    
    if stats["failed"] == 0 and not dry_run:
        logger.info("\n[SUCCESS] All documents processed successfully!")
    elif dry_run:
        logger.info("\n[DRY RUN] No changes were made")
    
    return stats


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Seed compliance documents into database and vector store")
    parser.add_argument("--force-update", action="store_true", help="Update existing documents instead of skipping")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without making them")
    parser.add_argument("--verbose", "-v", action="store_true", help="Enable verbose logging")
    
    args = parser.parse_args()
    
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    seed_documents(force_update=args.force_update, dry_run=args.dry_run)
