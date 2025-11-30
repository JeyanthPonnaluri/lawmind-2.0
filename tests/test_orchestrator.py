"""Tests for orchestrator"""

import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from orchestrator import LawMindOrchestrator


def test_orchestrator_initialization():
    """Test orchestrator initialization"""
    orchestrator = LawMindOrchestrator()
    assert orchestrator is not None
    assert len(orchestrator.agents) == 8


def test_query_processing():
    """Test query processing"""
    orchestrator = LawMindOrchestrator()
    result = orchestrator.query(
        query="What is Section 420 IPC?",
        role="student"
    )
    assert result is not None
    assert "status" in result


def test_metrics():
    """Test metrics retrieval"""
    orchestrator = LawMindOrchestrator()
    metrics = orchestrator.get_metrics()
    assert metrics is not None
    assert metrics["status"] == "success"


if __name__ == "__main__":
    pytest.main([__file__])
