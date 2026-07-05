from io import BytesIO
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_LEFT, TA_CENTER
import os
from datetime import datetime


class PDFService:
    """Service for generating PDF documents."""
    
    def __init__(self):
        """Initialize PDF service."""
        self.temp_dir = "temp_exports"
        if not os.path.exists(self.temp_dir):
            os.makedirs(self.temp_dir)
    
    def generate_pdf(self, content: str, title: str) -> str:
        """Generate a PDF file from HTML/text content."""
        
        try:
            # Create PDF file path
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{self.temp_dir}/{title.replace(' ', '_')}_{timestamp}.pdf"
            
            # Create PDF document
            doc = SimpleDocTemplate(
                filename,
                pagesize=letter,
                rightMargin=72,
                leftMargin=72,
                topMargin=72,
                bottomMargin=18,
            )
            
            # Create styles
            styles = getSampleStyleSheet()
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=24,
                textColor='#333333',
                spaceAfter=30,
                alignment=TA_CENTER,
            )
            
            body_style = ParagraphStyle(
                'CustomBody',
                parent=styles['BodyText'],
                fontSize=11,
                leading=16,
                alignment=TA_LEFT,
            )
            
            # Build content
            story = []
            story.append(Paragraph(title, title_style))
            story.append(Spacer(1, 12))
            
            # Split content into paragraphs
            paragraphs = content.split('\n\n')
            for para in paragraphs:
                if para.strip():
                    story.append(Paragraph(para.strip(), body_style))
                    story.append(Spacer(1, 12))
            
            # Build PDF
            doc.build(story)
            
            return filename
        except Exception as e:
            raise Exception(f"Failed to generate PDF: {str(e)}")
    
    def generate_docx(self, content: str, title: str) -> str:
        """Generate a DOCX file from content."""
        try:
            from docx import Document
            from docx.shared import Pt, RGBColor
            from docx.enum.text import WD_ALIGN_PARAGRAPH
            
            doc = Document()
            
            # Add title
            title_para = doc.add_paragraph(title)
            title_para.style = 'Heading 1'
            title_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            
            # Add content
            paragraphs = content.split('\n\n')
            for para_text in paragraphs:
                if para_text.strip():
                    doc.add_paragraph(para_text.strip())
            
            # Save document
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{self.temp_dir}/{title.replace(' ', '_')}_{timestamp}.docx"
            doc.save(filename)
            
            return filename
        except Exception as e:
            raise Exception(f"Failed to generate DOCX: {str(e)}")
