"""Test individual agent imports"""

import sys
from pathlib import Path

def test_individual_imports():
    """Test each agent import individually"""
    
    agents = [
        ("DocumentIntelligenceAgent", "agents.document_intelligence_agent"),
        ("LegalRetrievalAgent", "agents.legal_retrieval_agent"),
        ("CaseLawLinkingAgent", "agents.case_law_linking_agent"),
        ("ReasoningAnalysisAgent", "agents.reasoning_analysis_agent"),
        ("ExplanationAgent", "agents.explanation_agent"),
        ("MemoryGraphAgent", "agents.memory_graph_agent"),
        ("WorkflowAgent", "agents.workflow_agent"),
        ("ObservabilityAgent", "agents.observability_agent"),
    ]
    
    print("Testing individual agent imports...\n")
    
    for agent_name, module_name in agents:
        try:
            module = __import__(module_name, fromlist=[agent_name])
            agent_class = getattr(module, agent_name)
            print(f"✅ {agent_name}")
        except Exception as e:
            print(f"❌ {agent_name}: {e}")
    
    print("\nTesting bulk import...")
    try:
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
        print("✅ All agents imported successfully")
        return True
    except Exception as e:
        print(f"❌ Bulk import failed: {e}")
        return False

if __name__ == "__main__":
    test_individual_imports()