"""Tests for individual agents"""

import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from agents import (
    LegalRetrievalAgent,
    ExplanationAgent,
    MemoryGraphAgent,
    ObservabilityAgent
)


def test_retrieval_agent():
    """Test legal retrieval agent"""
    agent = LegalRetrievalAgent()
    assert agent is not None


def test_explanation_agent():
    """Test explanation agent"""
    agent = ExplanationAgent()
    result = agent.process({
        "content": "Section 420 deals with cheating",
        "role": "student",
        "query": "What is Section 420?"
    })
    assert result is not None
    assert "explanation" in result


def test_memory_agent():
    """Test memory graph agent"""
    agent = MemoryGraphAgent()
    result = agent.process({
        "operation": "store",
        "session_id": "test",
        "query": "test query",
        "concepts": ["section", "law"]
    })
    assert result["status"] == "success"


def test_observability_agent():
    """Test observability agent"""
    agent = ObservabilityAgent()
    result = agent.process({
        "operation": "metrics"
    })
    assert result["status"] == "success"


if __name__ == "__main__":
    pytest.main([__file__])
