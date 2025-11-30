"""PDF processing service with text and image extraction"""

from typing import Dict, List, Optional, Tuple
from pathlib import Path
import PyPDF2
import pdfplumber
from loguru import logger

# Optional imports - gracefully handle if not installed
try:
    from pdf2image import convert_from_path
    from PIL import Image
    IMAGE_PROCESSING_AVAILABLE = True
except ImportError:
    IMAGE_PROCESSING_AVAILABLE = False
    logger.warning("Image processing libraries not installed. Install with: pip install pdf2image Pillow")


class PDFProcessor:
    """Extract text, tables, and images from PDF documents"""
    
    def __init__(self):
        """Initialize PDF processor"""
        logger.info("Initialized PDF Processor")
    
    def extract_text(self, pdf_path: str) -> Dict[str, any]:
        """Extract text from PDF with page-level granularity"""
        try:
            result = {
                "pages": [],
                "metadata": {},
                "total_pages": 0,
                "has_images": False
            }
            
            # Extract metadata
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                result["total_pages"] = len(pdf_reader.pages)
                result["metadata"] = pdf_reader.metadata or {}
                
                # Extract text page by page
                for page_num, page in enumerate(pdf_reader.pages, 1):
                    text = page.extract_text()
                    result["pages"].append({
                        "page_number": page_num,
                        "text": text,
                        "char_count": len(text)
                    })
            
            logger.info(f"Extracted text from {result['total_pages']} pages")
            return result
            
        except Exception as e:
            logger.error(f"PDF text extraction error: {str(e)}")
            raise
    
    def extract_tables(self, pdf_path: str) -> List[Dict]:
        """Extract tables from PDF using pdfplumber"""
        try:
            tables_data = []
            
            with pdfplumber.open(pdf_path) as pdf:
                for page_num, page in enumerate(pdf.pages, 1):
                    tables = page.extract_tables()
                    
                    for table_idx, table in enumerate(tables):
                        tables_data.append({
                            "page_number": page_num,
                            "table_index": table_idx,
                            "data": table,
                            "rows": len(table),
                            "columns": len(table[0]) if table else 0
                        })
            
            logger.info(f"Extracted {len(tables_data)} tables from PDF")
            return tables_data
            
        except Exception as e:
            logger.error(f"Table extraction error: {str(e)}")
            return []
    
    def extract_images(
        self,
        pdf_path: str,
        output_dir: Optional[str] = None
    ) -> List[Dict]:
        """Extract images from PDF pages"""
        if not IMAGE_PROCESSING_AVAILABLE:
            logger.warning("Image processing not available. Install with: pip install pdf2image Pillow")
            return []
        
        try:
            images_data = []
            
            # Convert PDF pages to images
            images = convert_from_path(pdf_path)
            
            for page_num, image in enumerate(images, 1):
                image_info = {
                    "page_number": page_num,
                    "width": image.width,
                    "height": image.height,
                    "mode": image.mode,
                    "image": image
                }
                
                # Save if output directory provided
                if output_dir:
                    output_path = Path(output_dir) / f"page_{page_num}.png"
                    output_path.parent.mkdir(parents=True, exist_ok=True)
                    image.save(output_path)
                    image_info["saved_path"] = str(output_path)
                
                images_data.append(image_info)
            
            logger.info(f"Extracted {len(images_data)} images from PDF")
            return images_data
            
        except Exception as e:
            logger.error(f"Image extraction error: {str(e)}")
            return []
    
    def detect_document_type(self, text: str) -> str:
        """Detect legal document type from content"""
        text_lower = text.lower()
        
        # Detection patterns
        if any(keyword in text_lower for keyword in ["first information report", "fir no", "police station"]):
            return "FIR"
        elif any(keyword in text_lower for keyword in ["judgment", "honourable", "appellant", "respondent"]):
            return "JUDGMENT"
        elif any(keyword in text_lower for keyword in ["act", "section", "chapter", "parliament"]):
            return "ACT"
        elif any(keyword in text_lower for keyword in ["order", "court order", "directed"]):
            return "ORDER"
        elif any(keyword in text_lower for keyword in ["petition", "petitioner", "prayer"]):
            return "PETITION"
        else:
            return "UNKNOWN"
    
    def extract_metadata_from_content(self, text: str) -> Dict[str, any]:
        """Extract legal metadata from document content"""
        metadata = {
            "document_type": self.detect_document_type(text),
            "word_count": len(text.split()),
            "char_count": len(text),
        }
        
        # Extract case numbers, dates, etc. (basic patterns)
        import re
        
        # Case number patterns
        case_patterns = [
            r"(?:Criminal Appeal|Civil Appeal|Writ Petition|SLP)\s+(?:No\.?)?\s*(\d+/\d+)",
            r"Case No\.?\s*(\d+/\d+)",
        ]
        
        for pattern in case_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                metadata["case_numbers"] = matches
                break
        
        return metadata
