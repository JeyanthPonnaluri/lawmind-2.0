"""OCR service for extracting text from images"""

from typing import Optional
from loguru import logger
from configs import settings

# Optional imports - gracefully handle if not installed
try:
    from PIL import Image
    import pytesseract
    OCR_AVAILABLE = True
except ImportError:
    OCR_AVAILABLE = False
    logger.warning("OCR libraries not installed. Install with: pip install pytesseract Pillow pdf2image")


class OCRService:
    """Extract text from images using Tesseract OCR"""
    
    def __init__(self):
        """Initialize OCR service"""
        if not OCR_AVAILABLE:
            logger.warning("OCR Service initialized but libraries not available")
            return
        
        if settings.tesseract_path:
            pytesseract.pytesseract.tesseract_cmd = settings.tesseract_path
        logger.info("Initialized OCR Service")
    
    def extract_text_from_image(
        self,
        image,
        language: Optional[str] = None
    ) -> str:
        """Extract text from PIL Image"""
        if not OCR_AVAILABLE:
            logger.warning("OCR not available. Install with: pip install pytesseract Pillow")
            return ""
        
        try:
            lang = language or settings.ocr_language
            text = pytesseract.image_to_string(image, lang=lang)
            logger.info(f"Extracted {len(text)} characters via OCR")
            return text
        except Exception as e:
            logger.error(f"OCR extraction error: {str(e)}")
            return ""
    
    def extract_text_from_file(
        self,
        image_path: str,
        language: Optional[str] = None
    ) -> str:
        """Extract text from image file"""
        if not OCR_AVAILABLE:
            logger.warning("OCR not available")
            return ""
        
        try:
            from PIL import Image
            image = Image.open(image_path)
            return self.extract_text_from_image(image, language)
        except Exception as e:
            logger.error(f"OCR file processing error: {str(e)}")
            return ""
    
    def is_text_heavy(self, image, threshold: int = 100) -> bool:
        """Check if image contains significant text"""
        if not OCR_AVAILABLE:
            return False
        
        try:
            text = self.extract_text_from_image(image)
            return len(text.strip()) > threshold
        except:
            return False
