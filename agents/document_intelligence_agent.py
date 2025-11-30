"""Document Intelligence Agent - PDF processing and entity extraction"""

from typing import Dict, Any, List
from pathlib import Path
from loguru import logger
from .base_agent import BaseAgent
from services import PDFProcessor, OCRService, LegalEntityExtractor, SemanticChunker
from vectorstore import ChromaVectorStore


class DocumentIntelligenceAgent(BaseAgent):
    """Agent for document processing, OCR, and entity extraction"""
    
    def __init__(self):
        super().__init__("document_intelligence")
        self.pdf_processor = PDFProcessor()
        self.ocr_service = OCRService()
        self.entity_extractor = LegalEntityExtractor()
        self.chunker = SemanticChunker()
        self.vector_store = ChromaVectorStore()
    
    def get_system_instruction(self) -> str:
        return """You are the Document Intelligence Agent for LawMind AI.
        
Your responsibilities:
- Extract and structure text from legal PDFs
- Perform OCR on scanned documents
- Identify document type (FIR, Judgment, Act, Order, Petition)
- Extract legal entities (sections, acts, cases, parties)
- Create semantic chunks with proper metadata
- Store documents in vector database

Always maintain accuracy and preserve legal terminology."""
    
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Process a legal document"""
        try:
            pdf_path = input_data.get("pdf_path")
            document_id = input_data.get("document_id", Path(pdf_path).stem)
            
            logger.info(f"Processing document: {pdf_path}")
            
            # Step 1: Extract text from PDF
            pdf_data = self.pdf_processor.extract_text(pdf_path)
            full_text = " ".join([page["text"] for page in pdf_data["pages"]])
            
            # Step 2: OCR if needed (check if text is sparse)
            if len(full_text.strip()) < 500:
                logger.info("Text sparse, attempting OCR...")
                images = self.pdf_processor.extract_images(pdf_path)
                if images:  # Only if image extraction worked
                    ocr_text = ""
                    for img_data in images:
                        ocr_text += self.ocr_service.extract_text_from_image(img_data["image"])
                    full_text = ocr_text if len(ocr_text) > len(full_text) else full_text
                else:
                    logger.warning("Image extraction not available, skipping OCR")
            
            # Step 3: Detect document type
            doc_type = self.pdf_processor.detect_document_type(full_text)
            
            # Step 4: Extract entities
            entities = self.entity_extractor.extract_all_entities(full_text)
            
            # Step 5: Extract metadata
            metadata = self.pdf_processor.extract_metadata_from_content(full_text)
            metadata.update({
                "document_id": document_id,
                "document_type": doc_type,
                "total_pages": pdf_data["total_pages"],
                "entities": entities
            })
            
            # Step 6: Create semantic chunks
            chunks = self.chunker.chunk_by_structure(full_text, doc_type)
            
            # Step 7: Store in vector database
            self._store_chunks(chunks, metadata, document_id)
            
            result = {
                "document_id": document_id,
                "document_type": doc_type,
                "total_pages": pdf_data["total_pages"],
                "total_chunks": len(chunks),
                "entities": entities,
                "metadata": metadata,
                "chunks": chunks[:5],  # Return first 5 chunks as sample
                "status": "success"
            }
            
            self.log_execution(input_data, result)
            return result
            
        except Exception as e:
            logger.error(f"Document processing error: {str(e)}")
            return {
                "status": "error",
                "error": str(e)
            }
    
    def _store_chunks(
        self,
        chunks: List[Dict],
        metadata: Dict,
        document_id: str
    ) -> None:
        """Store chunks in vector database"""
        try:
            documents = [chunk["text"] for chunk in chunks]
            metadatas = []
            ids = []
            
            for i, chunk in enumerate(chunks):
                chunk_metadata = {
                    "document_id": document_id,
                    "document_type": metadata["document_type"],
                    "chunk_index": i,
                    "section": chunk.get("section", ""),
                    "chunk_type": chunk.get("chunk_type", "generic")
                }
                metadatas.append(chunk_metadata)
                ids.append(f"{document_id}_chunk_{i}")
            
            self.vector_store.add_documents(documents, metadatas, ids)
            logger.info(f"Stored {len(chunks)} chunks for document {document_id}")
            
        except Exception as e:
            logger.error(f"Error storing chunks: {str(e)}")
            raise
