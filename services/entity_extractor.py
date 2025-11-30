"""Legal entity extraction using NLP and pattern matching"""

import re
from typing import List, Dict, Set
from loguru import logger


class LegalEntityExtractor:
    """Extract legal entities from text"""
    
    def __init__(self):
        """Initialize entity extractor"""
        self.section_patterns = [
            r"Section\s+(\d+[A-Z]?(?:\(\d+\))?)",
            r"Sec\.?\s+(\d+[A-Z]?)",
            r"§\s*(\d+[A-Z]?)",
        ]
        
        self.act_patterns = [
            r"(Indian Penal Code|IPC)",
            r"(Code of Criminal Procedure|CrPC|Cr\.P\.C\.)",
            r"(Constitution of India)",
            r"(Evidence Act)",
            r"(\w+\s+Act,?\s+\d{4})",
        ]
        
        self.case_patterns = [
            r"([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s+v\.?\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)",
            r"([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s+vs\.?\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)",
        ]
        
        logger.info("Initialized Legal Entity Extractor")
    
    def extract_sections(self, text: str) -> List[Dict[str, str]]:
        """Extract section references"""
        sections = []
        seen = set()
        
        for pattern in self.section_patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                section_num = match.group(1)
                if section_num not in seen:
                    sections.append({
                        "type": "section",
                        "value": section_num,
                        "context": text[max(0, match.start()-50):match.end()+50]
                    })
                    seen.add(section_num)
        
        return sections
    
    def extract_acts(self, text: str) -> List[Dict[str, str]]:
        """Extract act references"""
        acts = []
        seen = set()
        
        for pattern in self.act_patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                act_name = match.group(1)
                if act_name not in seen:
                    acts.append({
                        "type": "act",
                        "value": act_name,
                        "context": text[max(0, match.start()-50):match.end()+50]
                    })
                    seen.add(act_name)
        
        return acts
    
    def extract_case_names(self, text: str) -> List[Dict[str, str]]:
        """Extract case name references"""
        cases = []
        seen = set()
        
        for pattern in self.case_patterns:
            matches = re.finditer(pattern, text)
            for match in matches:
                petitioner = match.group(1).strip()
                respondent = match.group(2).strip()
                case_name = f"{petitioner} v. {respondent}"
                
                if case_name not in seen and len(petitioner) > 2 and len(respondent) > 2:
                    cases.append({
                        "type": "case",
                        "petitioner": petitioner,
                        "respondent": respondent,
                        "full_name": case_name,
                        "context": text[max(0, match.start()-50):match.end()+50]
                    })
                    seen.add(case_name)
        
        return cases
    
    def extract_parties(self, text: str) -> Dict[str, List[str]]:
        """Extract party names (petitioner, respondent, accused, etc.)"""
        parties = {
            "petitioners": [],
            "respondents": [],
            "accused": [],
            "complainants": []
        }
        
        # Simple pattern matching
        petitioner_pattern = r"Petitioner[s]?:\s*([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)"
        respondent_pattern = r"Respondent[s]?:\s*([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)"
        accused_pattern = r"Accused:\s*([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)"
        
        for match in re.finditer(petitioner_pattern, text):
            parties["petitioners"].append(match.group(1))
        
        for match in re.finditer(respondent_pattern, text):
            parties["respondents"].append(match.group(1))
        
        for match in re.finditer(accused_pattern, text):
            parties["accused"].append(match.group(1))
        
        return parties
    
    def extract_all_entities(self, text: str) -> Dict[str, List]:
        """Extract all legal entities from text"""
        return {
            "sections": self.extract_sections(text),
            "acts": self.extract_acts(text),
            "cases": self.extract_case_names(text),
            "parties": self.extract_parties(text)
        }
