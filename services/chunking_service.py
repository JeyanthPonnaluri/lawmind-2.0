"""Semantic chunking service for legal documents"""

from typing import List, Dict
import re
from loguru import logger
from configs import settings


class SemanticChunker:
    """Split documents into semantic chunks with legal structure awareness"""
    
    def __init__(
        self,
        chunk_size: int = None,
        chunk_overlap: int = None
    ):
        """Initialize semantic chunker"""
        self.chunk_size = chunk_size or settings.chunk_size
        self.chunk_overlap = chunk_overlap or settings.chunk_overlap
        logger.info(f"Initialized Semantic Chunker (size={self.chunk_size}, overlap={self.chunk_overlap})")
    
    def chunk_by_structure(self, text: str, document_type: str) -> List[Dict]:
        """Chunk based on legal document structure"""
        
        if document_type == "JUDGMENT":
            return self._chunk_judgment(text)
        elif document_type == "ACT":
            return self._chunk_act(text)
        elif document_type == "FIR":
            return self._chunk_fir(text)
        else:
            return self._chunk_generic(text)
    
    def _chunk_judgment(self, text: str) -> List[Dict]:
        """Chunk judgment into structural sections"""
        chunks = []
        
        # Common judgment sections
        section_markers = [
            r"(?:HEADNOTE|HEAD NOTE)",
            r"(?:FACTS?|BACKGROUND)",
            r"(?:ISSUES?|QUESTIONS?)",
            r"(?:ARGUMENTS?|SUBMISSIONS?)",
            r"(?:ANALYSIS|REASONING|DISCUSSION)",
            r"(?:FINDINGS?|OBSERVATIONS?)",
            r"(?:CONCLUSION|DECISION|JUDGMENT)",
            r"(?:ORDER|DIRECTIONS?)"
        ]
        
        # Try to split by sections
        pattern = "|".join(section_markers)
        sections = re.split(f"({pattern})", text, flags=re.IGNORECASE)
        
        current_section = "PREAMBLE"
        current_text = ""
        
        for i, part in enumerate(sections):
            if re.match(pattern, part, re.IGNORECASE):
                # Save previous section
                if current_text.strip():
                    chunks.extend(self._split_large_chunk(current_text, current_section))
                current_section = part.strip().upper()
                current_text = ""
            else:
                current_text += part
        
        # Add final section
        if current_text.strip():
            chunks.extend(self._split_large_chunk(current_text, current_section))
        
        return chunks if chunks else self._chunk_generic(text)
    
    def _chunk_act(self, text: str) -> List[Dict]:
        """Chunk act by sections and chapters"""
        chunks = []
        
        # Split by sections
        section_pattern = r"(Section\s+\d+[A-Z]?\.?)"
        parts = re.split(section_pattern, text, flags=re.IGNORECASE)
        
        current_section = "PREAMBLE"
        current_text = ""
        
        for i, part in enumerate(parts):
            if re.match(section_pattern, part, re.IGNORECASE):
                if current_text.strip():
                    chunks.append({
                        "text": current_text.strip(),
                        "section": current_section,
                        "chunk_type": "section",
                        "char_count": len(current_text)
                    })
                current_section = part.strip()
                current_text = ""
            else:
                current_text += part
        
        if current_text.strip():
            chunks.append({
                "text": current_text.strip(),
                "section": current_section,
                "chunk_type": "section",
                "char_count": len(current_text)
            })
        
        return chunks if chunks else self._chunk_generic(text)
    
    def _chunk_fir(self, text: str) -> List[Dict]:
        """Chunk FIR into logical sections"""
        chunks = []
        
        # FIR sections
        fir_markers = [
            r"(?:FIR No|First Information Report)",
            r"(?:Police Station|P\.S\.)",
            r"(?:Complainant|Informant)",
            r"(?:Accused|Suspect)",
            r"(?:Incident|Occurrence)",
            r"(?:Sections? Applied|Offences?)",
            r"(?:Action Taken|Investigation)"
        ]
        
        pattern = "|".join(fir_markers)
        sections = re.split(f"({pattern})", text, flags=re.IGNORECASE)
        
        current_section = "HEADER"
        current_text = ""
        
        for part in sections:
            if re.match(pattern, part, re.IGNORECASE):
                if current_text.strip():
                    chunks.append({
                        "text": current_text.strip(),
                        "section": current_section,
                        "chunk_type": "fir_section",
                        "char_count": len(current_text)
                    })
                current_section = part.strip().upper()
                current_text = ""
            else:
                current_text += part
        
        if current_text.strip():
            chunks.append({
                "text": current_text.strip(),
                "section": current_section,
                "chunk_type": "fir_section",
                "char_count": len(current_text)
            })
        
        return chunks if chunks else self._chunk_generic(text)
    
    def _chunk_generic(self, text: str) -> List[Dict]:
        """Generic chunking with overlap"""
        chunks = []
        words = text.split()
        
        for i in range(0, len(words), self.chunk_size - self.chunk_overlap):
            chunk_words = words[i:i + self.chunk_size]
            chunk_text = " ".join(chunk_words)
            
            chunks.append({
                "text": chunk_text,
                "section": f"CHUNK_{len(chunks) + 1}",
                "chunk_type": "generic",
                "char_count": len(chunk_text),
                "word_count": len(chunk_words)
            })
        
        return chunks
    
    def _split_large_chunk(self, text: str, section_name: str) -> List[Dict]:
        """Split large chunks while preserving section info"""
        if len(text) <= self.chunk_size * 5:  # Reasonable size
            return [{
                "text": text.strip(),
                "section": section_name,
                "chunk_type": "structural",
                "char_count": len(text)
            }]
        
        # Split into smaller chunks
        chunks = []
        words = text.split()
        
        for i in range(0, len(words), self.chunk_size - self.chunk_overlap):
            chunk_words = words[i:i + self.chunk_size]
            chunk_text = " ".join(chunk_words)
            
            chunks.append({
                "text": chunk_text,
                "section": f"{section_name}_PART_{len(chunks) + 1}",
                "chunk_type": "structural",
                "char_count": len(chunk_text)
            })
        
        return chunks
