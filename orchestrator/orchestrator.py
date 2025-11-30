"""Main orchestrator for LawMind AI multi-agent system"""

from typing import Dict, Any, Optional
from loguru import logger
from agents import (
    DocumentIntelligenceAgent,
    LegalRetrievalAgent,
    CaseLawLinkingAgent,
    ReasoningAnalysisAgent,
    ExplanationAgent,
    MemoryGraphAgent,
    WorkflowAgent,
    ObservabilityAgent
)


class LawMindOrchestrator:
    """Central orchestrator for all agents"""
    
    def __init__(self):
        """Initialize all agents"""
        logger.info("Initializing LawMind AI Orchestrator...")
        
        self.agents = {
            "document_intelligence": DocumentIntelligenceAgent(),
            "legal_retrieval": LegalRetrievalAgent(),
            "case_law_linking": CaseLawLinkingAgent(),
            "reasoning_analysis": ReasoningAnalysisAgent(),
            "explanation": ExplanationAgent(),
            "memory_graph": MemoryGraphAgent(),
            "workflow": WorkflowAgent(),
            "observability": ObservabilityAgent()
        }
        
        logger.info("All agents initialized successfully")
    
    def process_document(self, pdf_path: str, document_id: Optional[str] = None) -> Dict:
        """Process a legal document"""
        try:
            result = self.agents["document_intelligence"].process({
                "pdf_path": pdf_path,
                "document_id": document_id
            })
            
            self._log_event("document_processed", "document_intelligence", result)
            return result
            
        except Exception as e:
            logger.error(f"Document processing failed: {str(e)}")
            return {"status": "error", "error": str(e)}
    
    def query(
        self,
        query: str,
        role: str = "public",
        session_id: str = "default",
        use_memory: bool = True
    ) -> Dict:
        """Process a user query"""
        try:
            logger.info(f"Processing query: {query[:100]}...")
            
            # Step 1: Retrieve relevant documents
            retrieval_result = self.agents["legal_retrieval"].process({
                "query": query,
                "n_results": 5,
                "rerank": True
            })
            
            if retrieval_result["status"] != "success":
                return retrieval_result
            
            # Step 2: Build context from retrieved documents
            context = self._build_context(retrieval_result["results"])
            
            # Step 3: Perform reasoning analysis
            analysis_result = self.agents["reasoning_analysis"].process({
                "query": query,
                "context": context,
                "analysis_type": "general",
                "use_thinking": True
            })
            
            if analysis_result["status"] != "success":
                return analysis_result
            
            # Step 4: Generate role-based explanation
            explanation_result = self.agents["explanation"].process({
                "content": analysis_result.get("analysis", ""),
                "role": role,
                "query": query
            })
            
            # Step 5: Store in memory if enabled
            if use_memory:
                self.agents["memory_graph"].process({
                    "operation": "store",
                    "session_id": session_id,
                    "query": query,
                    "concepts": self._extract_concepts(query)
                })
            
            # Combine results
            final_result = {
                "query": query,
                "role": role,
                "explanation": explanation_result.get("explanation", ""),
                "analysis": analysis_result,
                "retrieved_documents": len(retrieval_result["results"]),
                "status": "success"
            }
            
            self._log_event("query_processed", "orchestrator", final_result)
            return final_result
            
        except Exception as e:
            logger.error(f"Query processing failed: {str(e)}")
            return {"status": "error", "error": str(e)}
    
    def execute_workflow(self, workflow_name: str, workflow_input: Dict) -> Dict:
        """Execute a predefined workflow"""
        try:
            return self.agents["workflow"].process({
                "workflow": workflow_name,
                "input": workflow_input
            })
        except Exception as e:
            logger.error(f"Workflow execution failed: {str(e)}")
            return {"status": "error", "error": str(e)}
    
    def get_session_context(self, session_id: str) -> Dict:
        """Get conversation context for a session"""
        return self.agents["memory_graph"].process({
            "operation": "retrieve",
            "session_id": session_id
        })
    
    def get_metrics(self) -> Dict:
        """Get system metrics"""
        return self.agents["observability"].process({
            "operation": "metrics"
        })
    
    def _build_context(self, results: list) -> str:
        """Build context from retrieval results"""
        context_parts = []
        for i, result in enumerate(results[:3], 1):
            context_parts.append(f"Document {i}:\n{result['text'][:500]}...")
        return "\n\n".join(context_parts)
    
    def _extract_concepts(self, query: str) -> list:
        """Extract legal concepts from query"""
        # Simplified concept extraction
        concepts = []
        keywords = ["section", "act", "case", "law", "court", "judgment"]
        
        for keyword in keywords:
            if keyword in query.lower():
                concepts.append(keyword)
        
        return concepts
    
    def _log_event(self, event_type: str, agent_name: str, data: Dict) -> None:
        """Log an event"""
        self.agents["observability"].process({
            "operation": "log",
            "event_type": "info",
            "agent_name": agent_name,
            "message": f"{event_type}: {str(data)[:100]}"
        })
