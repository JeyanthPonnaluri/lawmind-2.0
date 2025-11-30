"""ChromaDB vector store implementation"""

from typing import List, Dict, Optional, Any
import chromadb
from chromadb.config import Settings as ChromaSettings
from loguru import logger
from configs import settings
from services.gemini_client import GeminiClient


class ChromaVectorStore:
    """Vector store using ChromaDB for document embeddings"""
    
    def __init__(self, collection_name: Optional[str] = None):
        """Initialize ChromaDB vector store"""
        self.collection_name = collection_name or settings.chroma_collection_name
        
        # Initialize ChromaDB client
        self.client = chromadb.PersistentClient(
            path=settings.chroma_persist_dir,
            settings=ChromaSettings(anonymized_telemetry=False)
        )
        
        # Get or create collection
        self.collection = self.client.get_or_create_collection(
            name=self.collection_name,
            metadata={"description": "LawMind AI legal documents"}
        )
        
        # Initialize Gemini for embeddings
        self.gemini = GeminiClient()
        
        logger.info(f"Initialized ChromaDB collection: {self.collection_name}")
    
    def add_documents(
        self,
        documents: List[str],
        metadatas: List[Dict[str, Any]],
        ids: Optional[List[str]] = None
    ) -> None:
        """Add documents to vector store with embeddings"""
        try:
            # Generate embeddings
            embeddings = [self.gemini.embed_text(doc) for doc in documents]
            
            # Generate IDs if not provided
            if ids is None:
                ids = [f"doc_{i}" for i in range(len(documents))]
            
            # Add to collection
            self.collection.add(
                documents=documents,
                embeddings=embeddings,
                metadatas=metadatas,
                ids=ids
            )
            
            logger.info(f"Added {len(documents)} documents to vector store")
            
        except Exception as e:
            logger.error(f"Error adding documents: {str(e)}")
            raise
    
    def search(
        self,
        query: str,
        n_results: int = 10,
        metadata_filter: Optional[Dict] = None
    ) -> Dict[str, List]:
        """Search for similar documents"""
        try:
            # Generate query embedding
            query_embedding = self.gemini.embed_query(query)
            
            # Search
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=n_results,
                where=metadata_filter
            )
            
            logger.info(f"Retrieved {len(results['documents'][0])} results")
            return results
            
        except Exception as e:
            logger.error(f"Search error: {str(e)}")
            raise
    
    def search_by_metadata(
        self,
        metadata_filter: Dict,
        n_results: int = 10
    ) -> Dict[str, List]:
        """Search documents by metadata only"""
        try:
            results = self.collection.get(
                where=metadata_filter,
                limit=n_results
            )
            return results
        except Exception as e:
            logger.error(f"Metadata search error: {str(e)}")
            raise
    
    def delete_documents(self, ids: List[str]) -> None:
        """Delete documents by IDs"""
        try:
            self.collection.delete(ids=ids)
            logger.info(f"Deleted {len(ids)} documents")
        except Exception as e:
            logger.error(f"Delete error: {str(e)}")
            raise
    
    def get_collection_stats(self) -> Dict:
        """Get collection statistics"""
        try:
            count = self.collection.count()
            return {
                "name": self.collection_name,
                "document_count": count,
                "metadata": self.collection.metadata
            }
        except Exception as e:
            logger.error(f"Stats error: {str(e)}")
            return {}
    
    def clear_collection(self) -> None:
        """Clear all documents from collection"""
        try:
            self.client.delete_collection(self.collection_name)
            self.collection = self.client.create_collection(
                name=self.collection_name,
                metadata={"description": "LawMind AI legal documents"}
            )
            logger.info(f"Cleared collection: {self.collection_name}")
        except Exception as e:
            logger.error(f"Clear error: {str(e)}")
            raise
