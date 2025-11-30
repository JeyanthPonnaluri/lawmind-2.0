"""Legal Retrieval Agent - Semantic search and re-ranking"""

from typing import Dict, Any, List, Optional
from loguru import logger
from .base_agent import BaseAgent
from vectorstore import ChromaVectorStore
from configs import settings


class LegalRetrievalAgent(BaseAgent):
    """Agent for semantic search and document retrieval"""
    
    def __init__(self):
        super().__init__("legal_retrieval")
        self.vector_store = ChromaVectorStore()
    
    def get_system_instruction(self) -> str:
        return """You are the Legal Retrieval Agent for LawMind AI.

Your responsibilities:
- Perform semantic search across legal documents
- Apply metadata filters for precise retrieval
- Re-rank results based on relevance
- Score results for accuracy
- Handle multi-vector retrieval

Prioritize legal accuracy and relevance in all retrievals."""
    
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Process retrieval request"""
        try:
            query = input_data.get("query")
            n_results = input_data.get("n_results", settings.max_retrieval_results)
            metadata_filter = input_data.get("metadata_filter")
            rerank = input_data.get("rerank", True)
            
            logger.info(f"Retrieving documents for query: {query[:100]}...")
            
            # Step 1: Semantic search
            search_results = self.vector_store.search(
                query=query,
                n_results=n_results,
                metadata_filter=metadata_filter
            )
            
            # Step 2: Format results
            formatted_results = self._format_results(search_results)
            
            # Step 3: Re-rank if requested
            if rerank and formatted_results:
                formatted_results = self._rerank_results(query, formatted_results)
            
            result = {
                "query": query,
                "total_results": len(formatted_results),
                "results": formatted_results,
                "status": "success"
            }
            
            self.log_execution(input_data, result)
            return result
            
        except Exception as e:
            logger.error(f"Retrieval error: {str(e)}")
            return {
                "status": "error",
                "error": str(e)
            }
    
    def _format_results(self, search_results: Dict) -> List[Dict]:
        """Format search results"""
        formatted = []
        
        if not search_results.get("documents"):
            return formatted
        
        documents = search_results["documents"][0]
        metadatas = search_results.get("metadatas", [[]])[0]
        distances = search_results.get("distances", [[]])[0]
        ids = search_results.get("ids", [[]])[0]
        
        for i, doc in enumerate(documents):
            formatted.append({
                "id": ids[i] if i < len(ids) else f"result_{i}",
                "text": doc,
                "metadata": metadatas[i] if i < len(metadatas) else {},
                "distance": distances[i] if i < len(distances) else 0.0,
                "relevance_score": 1.0 - (distances[i] if i < len(distances) else 0.0)
            })
        
        return formatted
    
    def _rerank_results(self, query: str, results: List[Dict]) -> List[Dict]:
        """Re-rank results using Gemini"""
        try:
            # Prepare re-ranking prompt
            results_text = "\n\n".join([
                f"Result {i+1}:\n{r['text'][:500]}..."
                for i, r in enumerate(results[:settings.rerank_top_k * 2])
            ])
            
            prompt = f"""Given the query: "{query}"

Rank the following legal document excerpts by relevance (1 being most relevant):

{results_text}

Provide rankings as: Result X: Rank Y, Score Z (0-1)"""
            
            response = self.generate_response(prompt)
            
            # Parse rankings (simplified - in production use structured output)
            # For now, return top K results
            return results[:settings.rerank_top_k]
            
        except Exception as e:
            logger.error(f"Re-ranking error: {str(e)}")
            return results[:settings.rerank_top_k]
