"""Memory Graph Agent - Conversational memory and knowledge graph"""

from typing import Dict, Any, List
from loguru import logger
from .base_agent import BaseAgent
from memory import MemoryGraph


class MemoryGraphAgent(BaseAgent):
    """Agent for managing conversational memory and knowledge graph"""
    
    def __init__(self):
        super().__init__("memory_graph")
        self.memory = MemoryGraph()
    
    def get_system_instruction(self) -> str:
        return """You are the Memory Graph Agent for LawMind AI.
Track user interactions, build knowledge graphs, and maintain conversational continuity."""
    
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Process memory operation"""
        try:
            operation = input_data.get("operation", "store")
            session_id = input_data.get("session_id", "default")
            
            if operation == "store":
                return self._store_interaction(input_data, session_id)
            elif operation == "retrieve":
                return self._retrieve_context(session_id)
            elif operation == "add_concept":
                return self._add_concept(input_data)
            elif operation == "get_related":
                return self._get_related_concepts(input_data)
            else:
                return {"status": "error", "error": "Unknown operation"}
                
        except Exception as e:
            logger.error(f"Memory graph error: {str(e)}")
            return {"status": "error", "error": str(e)}
    
    def _store_interaction(self, input_data: Dict, session_id: str) -> Dict:
        """Store user interaction"""
        query = input_data.get("query", "")
        concepts = input_data.get("concepts", [])
        
        self.memory.add_user_interaction(query, concepts, session_id)
        
        return {
            "operation": "store",
            "session_id": session_id,
            "concepts_stored": len(concepts),
            "status": "success"
        }
    
    def _retrieve_context(self, session_id: str) -> Dict:
        """Retrieve session context"""
        context = self.memory.get_session_context(session_id)
        
        return {
            "operation": "retrieve",
            "session_id": session_id,
            "context": context,
            "interaction_count": len(context),
            "status": "success"
        }
    
    def _add_concept(self, input_data: Dict) -> Dict:
        """Add concept to knowledge graph"""
        concept_id = input_data.get("concept_id")
        concept_type = input_data.get("concept_type")
        attributes = input_data.get("attributes", {})
        
        self.memory.add_concept(concept_id, concept_type, attributes)
        
        return {
            "operation": "add_concept",
            "concept_id": concept_id,
            "status": "success"
        }
    
    def _get_related_concepts(self, input_data: Dict) -> Dict:
        """Get related concepts"""
        concept_id = input_data.get("concept_id")
        max_depth = input_data.get("max_depth", 2)
        
        related = self.memory.get_related_concepts(concept_id, max_depth)
        
        return {
            "operation": "get_related",
            "concept_id": concept_id,
            "related_concepts": related,
            "count": len(related),
            "status": "success"
        }
