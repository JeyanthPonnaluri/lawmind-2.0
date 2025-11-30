"""Reasoning & Analysis Agent - IRAC method and legal reasoning"""

from typing import Dict, Any
from loguru import logger
from .base_agent import BaseAgent
from services.gemini_client import GeminiClient
from configs import settings


class ReasoningAnalysisAgent(BaseAgent):
    """Agent for legal reasoning and analysis using IRAC method"""
    
    def __init__(self):
        super().__init__("reasoning_analysis")
        self.thinking_client = GeminiClient(settings.gemini_thinking_model)
    
    def get_system_instruction(self) -> str:
        return """You are the Reasoning & Analysis Agent for LawMind AI.
Your responsibilities: Perform multi-step legal reasoning, Apply IRAC method,
Conduct statutory interpretation, Analyze procedural requirements."""
    
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Process legal reasoning request"""
        try:
            query = input_data.get("query")
            context = input_data.get("context", "")
            analysis_type = input_data.get("analysis_type", "irac")
            use_thinking = input_data.get("use_thinking", True)
            
            logger.info(f"Performing {analysis_type} analysis...")
            
            if analysis_type == "irac":
                result = self._irac_analysis(query, context, use_thinking)
            elif analysis_type == "statutory":
                result = self._statutory_interpretation(query, context, use_thinking)
            elif analysis_type == "procedural":
                result = self._procedural_analysis(query, context, use_thinking)
            else:
                result = self._general_analysis(query, context, use_thinking)
            
            result["status"] = "success"
            self.log_execution(input_data, result)
            return result
            
        except Exception as e:
            logger.error(f"Reasoning analysis error: {str(e)}")
            return {"status": "error", "error": str(e)}
    
    def _irac_analysis(self, query: str, context: str, use_thinking: bool) -> Dict:
        """Perform IRAC analysis"""
        prompt = f"""Perform IRAC analysis:
Query: {query}
Context: {context}

Structure: ISSUE, RULE, APPLICATION, CONCLUSION"""
        
        if use_thinking:
            response = self.thinking_client.generate_with_thinking(prompt)
            return {
                "analysis_type": "irac",
                "full_analysis": response["response"],
                "thinking_process": response["thinking"]
            }
        else:
            response = self.generate_response(prompt)
            return {"analysis_type": "irac", "full_analysis": response}
    
    def _statutory_interpretation(self, query: str, context: str, use_thinking: bool) -> Dict:
        """Perform statutory interpretation"""
        prompt = f"""Statutory interpretation for: {query}\nContext: {context}"""
        
        if use_thinking:
            response = self.thinking_client.generate_with_thinking(prompt)
            return {
                "analysis_type": "statutory_interpretation",
                "interpretation": response["response"],
                "thinking_process": response["thinking"]
            }
        else:
            response = self.generate_response(prompt)
            return {"analysis_type": "statutory_interpretation", "interpretation": response}
    
    def _procedural_analysis(self, query: str, context: str, use_thinking: bool) -> Dict:
        """Analyze procedural requirements"""
        prompt = f"""Procedural analysis for: {query}\nContext: {context}"""
        
        if use_thinking:
            response = self.thinking_client.generate_with_thinking(prompt)
            return {
                "analysis_type": "procedural",
                "procedure": response["response"],
                "thinking_process": response["thinking"]
            }
        else:
            response = self.generate_response(prompt)
            return {"analysis_type": "procedural", "procedure": response}
    
    def _general_analysis(self, query: str, context: str, use_thinking: bool) -> Dict:
        """Perform general legal analysis"""
        prompt = f"""Legal analysis for: {query}\nContext: {context}"""
        
        if use_thinking:
            response = self.thinking_client.generate_with_thinking(prompt)
            return {
                "analysis_type": "general",
                "analysis": response["response"],
                "thinking_process": response["thinking"]
            }
        else:
            response = self.generate_response(prompt)
            return {"analysis_type": "general", "analysis": response}
