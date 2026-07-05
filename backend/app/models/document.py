from sqlalchemy import Column, Integer, String, Text, DateTime, Enum
from sqlalchemy.sql import func
from app.database import Base
from datetime import datetime
import enum


class DocumentType(str, enum.Enum):
    """Enumeration of supported document types."""
    PRIVACY_POLICY = "privacy_policy"
    TERMS_OF_SERVICE = "terms_of_service"
    RETURN_POLICY = "return_policy"
    COOKIE_POLICY = "cookie_policy"
    DISCLAIMER = "disclaimer"
    SERVICE_AGREEMENT = "service_agreement"


class Document(Base):
    """Database model for generated documents."""
    
    __tablename__ = "documents"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    document_type = Column(Enum(DocumentType), nullable=False)
    content = Column(Text, nullable=False)
    user_input = Column(Text, nullable=True)  # Store original user inputs
    format = Column(String(50), default="pdf")  # pdf, docx, html
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    status = Column(String(50), default="completed")  # completed, processing, failed
    
    def __repr__(self):
        return f"<Document(id={self.id}, title={self.title}, type={self.document_type})>"
