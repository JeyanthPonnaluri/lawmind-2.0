"""Explanation Agent - Role-based explanations"""

from typing import Dict, Any
from loguru import logger
from .base_agent import BaseAgent


class ExplanationAgent(BaseAgent):
    """Agent for generating role-based explanations"""
    
    def __init__(self):
        super().__init__("explanation")
        self.roles = ["student", "police", "public", "lawyer", "judge"]
    
    def get_system_instruction(self) -> str:
        return """You are the Explanation Agent for LawMind AI.
Convert complex legal analysis into role-appropriate explanations."""
    
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Process explanation request"""
        try:
            content = input_data.get("content")
            role = input_data.get("role", "public")
            query = input_data.get("query", "")
            
            if role not in self.roles:
                role = "public"
            
            logger.info(f"Generating {role}-level explanation...")
            
            explanation = self._generate_role_explanation(content, role, query)
            
            result = {
                "role": role,
                "explanation": explanation,
                "status": "success"
            }
            
            self.log_execution(input_data, result)
            return result
            
        except Exception as e:
            logger.error(f"Explanation error: {str(e)}")
            return {"status": "error", "error": str(e)}
    
    def _generate_role_explanation(self, content: str, role: str, query: str) -> str:
        """Generate explanation based on role"""
        
        role_prompts = {
            "student": """Explain this legal concept in simple terms for a law student.
Use clear language, define legal terms, and provide examples.""",
            
            "police": """Explain this from a police procedural perspective.
Focus on: investigation steps, evidence collection, legal requirements, and practical actions.""",
            
            "public": """Explain this in simple, everyday language for the general public.
Avoid legal jargon. Use analogies and examples from daily life.""",
            
            "lawyer": """Provide a detailed legal analysis for a practicing lawyer.
Include: case law, statutory provisions, procedural considerations, and strategic insights.""",
            
            "judge": """Provide a judicial perspective suitable for a judge.
Focus on: legal principles, precedents, balancing of rights, and judicial reasoning."""
        }
        
        prompt = f"""{role_prompts.get(role, role_prompts["public"])}

Original Query: {query}

Legal Content to Explain:
{content}

Provide a clear, role-appropriate explanation."""
        
        return self.generate_response(prompt)
