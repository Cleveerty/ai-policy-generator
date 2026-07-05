from fastapi import APIRouter, Depends, HTTPException, File, UploadFile
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.document import Document, DocumentType
from app.services.ai_service import AIService
from app.services.pdf_service import PDFService
from pydantic import BaseModel
from typing import Optional
import os

router = APIRouter(prefix="/api/documents", tags=["documents"])


class DocumentRequest(BaseModel):
    """Request schema for document generation."""
    title: str
    document_type: DocumentType
    user_inputs: dict
    language: Optional[str] = "en"


class DocumentResponse(BaseModel):
    """Response schema for documents."""
    id: int
    title: str
    document_type: DocumentType
    content: str
    status: str
    format: str
    
    class Config:
        from_attributes = True


@router.post("/generate", response_model=DocumentResponse)
async def generate_document(
    request: DocumentRequest,
    db: Session = Depends(get_db)
):
    """Generate a document using AI."""
    try:
        # Generate content using AI
        ai_service = AIService()
        content = await ai_service.generate_document(
            document_type=request.document_type,
            user_inputs=request.user_inputs,
            language=request.language
        )
        
        # Save to database
        document = Document(
            title=request.title,
            document_type=request.document_type,
            content=content,
            user_input=str(request.user_inputs),
            format="html",
            status="completed"
        )
        db.add(document)
        db.commit()
        db.refresh(document)
        
        return document
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/", response_model=list[DocumentResponse])
async def list_documents(
    skip: int = 0,
    limit: int = 10,
    document_type: Optional[DocumentType] = None,
    db: Session = Depends(get_db)
):
    """List all documents with optional filtering."""
    query = db.query(Document)
    
    if document_type:
        query = query.filter(Document.document_type == document_type)
    
    documents = query.offset(skip).limit(limit).all()
    return documents


@router.get("/{document_id}", response_model=DocumentResponse)
async def get_document(document_id: int, db: Session = Depends(get_db)):
    """Get a specific document."""
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    return document


@router.post("/{document_id}/export")
async def export_document(
    document_id: int,
    format: str = "pdf",
    db: Session = Depends(get_db)
):
    """Export a document in the specified format."""
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    
    try:
        pdf_service = PDFService()
        file_path = pdf_service.generate_pdf(document.content, document.title)
        
        return FileResponse(
            file_path,
            media_type="application/pdf",
            filename=f"{document.title}.pdf"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{document_id}")
async def delete_document(document_id: int, db: Session = Depends(get_db)):
    """Delete a document."""
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    
    db.delete(document)
    db.commit()
    
    return {"message": "Document deleted successfully"}
