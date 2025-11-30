"""Case Law Linking Agent - Citation and precedent detection"""

from typing import Dict, Any, List
from loguru import logger
from .base_agent import BaseAgent
from services import LegalEntityExtractor


class CaseLawLinkingAgent(BaseAgent):
    """Agent for case law detection and citation linking"""
    
    def __init__(self):
        super().__init__("case_law_linking")
        self.entity_extractor = LegalEntityExtractor()
        
        # Landmark cases database (simplified - in production use comprehensive DB)
        self.landmark_cases = {
            "Kesavananda Bharati": {
                "citation": "Kesavananda Bharati v. State of Kerala (1973)",
                "topic": "Basic Structure Doctrine",
                "summary": "Established the basic structure doctrine of the Constitution"
            },
            "Maneka Gandhi": {
                "citation": "Maneka Gandhi v. Union of India (1978)",
                "topic": "Article 21 - Right to Life",
                "summary": "Expanded interpretation of Article 21"
            },
            "Vishaka": {
                "citation": "Vishaka v. State of Rajasthan (1997)",
                "topic": "Sexual Harassment",
                "summary": "Guidelines for prevention of sexual harassment at workplace"
            }
        }
    
    def get_system_instruction(self) -> str:
        return """You are the Case Law Linking Agent for LawMind AI.

Your responsibilities:
- Detect case name references in legal text
- Extract and format citations
- Link to relevant precedents
- Suggest landmark cases
- Provide case summaries
- Identify similar cases

Maintain citation accuracy and legal precision."""
    
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Process case law linking request"""
        try:
            text = input_data.get("text", "")
            query = input_data.get("query", "")
            suggest_precedents = input_data.get("suggest_precedents", True)
            
            logger.info("Processing case law linking...")
            
            # Step 1: Extract case names from text
            cases = self.entity_extractor.extract_case_names(text)
            
            # Step 2: Extract citations
            citations = self._extract_citations(text)
            
            # Step 3: Suggest relevant precedents
            precedents = []
            if suggest_precedents:
                precedents = self._suggest_precedents(query or text)
            
            # Step 4: Generate case summaries
            case_summaries = self._generate_case_summaries(cases)
            
            result = {
                "detected_cases": cases,
                "citations": citations,
                "suggested_precedents": precedents,
                "case_summaries": case_summaries,
                "total_cases": len(cases),
                "status": "success"
            }
            
            self.log_execution(input_data, result)
            return result
            
        except Exception as e:
            logger.error(f"Case law linking error: {str(e)}")
            return {
                "status": "error",
                "error": str(e)
            }
    
    def _extract_citations(self, text: str) -> List[Dict]:
        """Extract legal citations from text"""
        import re
        
        citations = []
        
        # Citation patterns
        patterns = [
            r"\((\d{4})\)\s+(\d+)\s+([A-Z]+)\s+(\d+)",  # (2020) 5 SCC 1
            r"AIR\s+(\d{4})\s+([A-Z]+)\s+(\d+)",  # AIR 2020 SC 100
        ]
        
        for pattern in patterns:
            matches = re.finditer(pattern, text)
            for match in matches:
                citations.append({
                    "citation": match.group(0),
                    "position": match.start(),
                    "context": text[max(0, match.start()-50):match.end()+50]
                })
        
        return citations
    
    def _suggest_precedents(self, query: str) -> List[Dict]:
        """Suggest relevant landmark cases"""
        prompt = f"""Based on the following legal query or text, suggest 3-5 relevant landmark Indian cases:

Query: {query[:1000]}

For each case, provide:
1. Case name and citation
2. Relevant legal principle
3. Brief summary (2-3 sentences)

Format as a structured list."""
        
        try:
            response = self.generate_response(prompt)
            
            # Also check our landmark database
            suggested = []
            query_lower = query.lower()
            
            for case_key, case_data in self.landmark_cases.items():
                if any(keyword in query_lower for keyword in case_key.lower().split()):
                    suggested.append(case_data)
            
            return {
                "ai_suggested": response,
                "database_matches": suggested
            }
            
        except Exception as e:
            logger.error(f"Precedent suggestion error: {str(e)}")
            return {"ai_suggested": "", "database_matches": []}
    
    def _generate_case_summaries(self, cases: List[Dict]) -> List[Dict]:
        """Generate summaries for detected cases"""
        summaries = []
        
        for case in cases[:5]:  # Limit to first 5
            case_name = case.get("full_name", "")
            
            prompt = f"""Provide a brief 2-3 sentence summary of the landmark case: {case_name}

Include:
- Key legal principle
- Significance
- Year (if known)

If this is not a well-known case, indicate that."""
            
            try:
                summary = self.generate_response(prompt)
                summaries.append({
                    "case_name": case_name,
                    "summary": summary
                })
            except Exception as e:
                logger.error(f"Summary generation error: {str(e)}")
                continue
        
        return summaries
