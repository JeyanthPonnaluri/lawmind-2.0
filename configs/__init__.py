"""Configuration module for LawMind AI 2.0"""

from pathlib import Path
from typing import Dict, Any
import yaml
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    # Google AI
    google_api_key: str = Field(default="", alias="GOOGLE_API_KEY")  # Made optional for testing
    gemini_model: str = Field(default="gemini-2.0-flash-exp", alias="GEMINI_MODEL")
    gemini_thinking_model: str = Field(default="gemini-2.0-flash-thinking-exp", alias="GEMINI_THINKING_MODEL")
    
    # Vector Store
    chroma_persist_dir: str = Field(default="./data/chroma", alias="CHROMA_PERSIST_DIR")
    chroma_collection_name: str = Field(default="lawmind_documents", alias="CHROMA_COLLECTION_NAME")
    
    # Memory
    memory_graph_path: str = Field(default="./data/memory_graph.json", alias="MEMORY_GRAPH_PATH")
    memory_embeddings_path: str = Field(default="./data/memory_embeddings", alias="MEMORY_EMBEDDINGS_PATH")
    
    # Logging
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")
    log_file: str = Field(default="./logs/lawmind.log", alias="LOG_FILE")
    
    # Application
    max_context_tokens: int = Field(default=30000, alias="MAX_CONTEXT_TOKENS")
    chunk_size: int = Field(default=1000, alias="CHUNK_SIZE")
    chunk_overlap: int = Field(default=200, alias="CHUNK_OVERLAP")
    max_retrieval_results: int = Field(default=10, alias="MAX_RETRIEVAL_RESULTS")
    rerank_top_k: int = Field(default=5, alias="RERANK_TOP_K")
    
    # OCR
    tesseract_path: str = Field(default="", alias="TESSERACT_PATH")
    ocr_language: str = Field(default="eng", alias="OCR_LANGUAGE")
    
    # Rate Limiting
    max_retries: int = Field(default=3, alias="MAX_RETRIES")
    retry_delay: int = Field(default=2, alias="RETRY_DELAY")
    request_timeout: int = Field(default=60, alias="REQUEST_TIMEOUT")
    
    # UI Configuration
    streamlit_port: int = Field(default=8501, alias="STREAMLIT_PORT")
    streamlit_theme: str = Field(default="light", alias="STREAMLIT_THEME")
    
    class Config:
        env_file = ".env"
        case_sensitive = False
        extra = "ignore"  # Ignore extra fields in .env


def load_agent_config() -> Dict[str, Any]:
    """Load agent configuration from YAML file"""
    config_path = Path(__file__).parent / "agent_config.yaml"
    with open(config_path, "r") as f:
        return yaml.safe_load(f)


# Global settings instance with error handling
try:
    settings = Settings()
except Exception as e:
    print(f"Warning: Configuration error: {e}")
    print("Using default settings. Please check your .env file.")
    # Create settings with defaults
    import os
    os.environ.setdefault("GOOGLE_API_KEY", "")
    settings = Settings()

try:
    agent_config = load_agent_config()
except Exception as e:
    print(f"Warning: Agent config error: {e}")
    # Minimal agent config
    agent_config = {
        "agents": {
            "document_intelligence": {"name": "Document Intelligence Agent", "model": "gemini-2.0-flash-exp"},
            "legal_retrieval": {"name": "Legal Retrieval Agent", "model": "gemini-2.0-flash-exp"},
            "case_law_linking": {"name": "Case Law Linking Agent", "model": "gemini-2.0-flash-exp"},
            "reasoning_analysis": {"name": "Reasoning Analysis Agent", "model": "gemini-2.0-flash-thinking-exp"},
            "explanation": {"name": "Explanation Agent", "model": "gemini-2.0-flash-exp"},
            "memory_graph": {"name": "Memory Graph Agent", "model": "gemini-2.0-flash-exp"},
            "workflow": {"name": "Workflow Agent", "model": "gemini-2.0-flash-exp"},
            "observability": {"name": "Observability Agent", "model": "gemini-2.0-flash-exp"}
        }
    }
