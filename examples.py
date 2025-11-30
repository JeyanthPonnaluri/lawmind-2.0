"""
LawMind AI 2.0 - Usage Examples

This file demonstrates various ways to use the LawMind AI system.
"""

from orchestrator import LawMindOrchestrator
from pathlib import Path


def example_1_basic_query():
    """Example 1: Basic legal query"""
    print("\n" + "="*60)
    print("Example 1: Basic Legal Query")
    print("="*60 + "\n")
    
    orchestrator = LawMindOrchestrator()
    
    result = orchestrator.query(
        query="What is Section 420 IPC?",
        role="student"
    )
    
    if result["status"] == "success":
        print(f"Query: {result['query']}")
        print(f"Role: {result['role']}")
        print(f"\nExplanation:\n{result['explanation'][:500]}...")
    else:
        print(f"Error: {result['error']}")


def example_2_role_based_explanations():
    """Example 2: Same query with different roles"""
    print("\n" + "="*60)
    print("Example 2: Role-Based Explanations")
    print("="*60 + "\n")
    
    orchestrator = LawMindOrchestrator()
    query = "What is bail under CrPC?"
    
    roles = ["student", "lawyer", "police"]
    
    for role in roles:
        print(f"\n--- {role.upper()} PERSPECTIVE ---")
        result = orchestrator.query(query=query, role=role)
        
        if result["status"] == "success":
            print(result['explanation'][:300] + "...")
        else:
            print(f"Error: {result['error']}")


def example_3_document_processing():
    """Example 3: Process a legal document"""
    print("\n" + "="*60)
    print("Example 3: Document Processing")
    print("="*60 + "\n")
    
    orchestrator = LawMindOrchestrator()
    
    # Note: Replace with actual PDF path
    pdf_path = "path/to/your/document.pdf"
    
    if Path(pdf_path).exists():
        result = orchestrator.process_document(
            pdf_path=pdf_path,
            document_id="example_doc_001"
        )
        
        if result["status"] == "success":
            print(f"Document ID: {result['document_id']}")
            print(f"Document Type: {result['document_type']}")
            print(f"Total Pages: {result['total_pages']}")
            print(f"Total Chunks: {result['total_chunks']}")
            print(f"\nEntities Found:")
            print(f"  Sections: {len(result['entities']['sections'])}")
            print(f"  Acts: {len(result['entities']['acts'])}")
            print(f"  Cases: {len(result['entities']['cases'])}")
        else:
            print(f"Error: {result['error']}")
    else:
        print(f"⚠️  PDF file not found: {pdf_path}")
        print("   Please provide a valid PDF path")


def example_4_workflow_execution():
    """Example 4: Execute a workflow"""
    print("\n" + "="*60)
    print("Example 4: Workflow Execution")
    print("="*60 + "\n")
    
    orchestrator = LawMindOrchestrator()
    
    # Execute IRAC breakdown workflow
    result = orchestrator.execute_workflow(
        workflow_name="irac_breakdown",
        workflow_input={
            "query": "Can bail be granted in a murder case?",
            "context": "The accused has no prior criminal record."
        }
    )
    
    if result["status"] == "success":
        print(f"Workflow: {result['workflow']}")
        print(f"\nExecution Plan:")
        for step in result['execution_plan']:
            print(f"  Step {step['step_number']}: {step['agent']}")
    else:
        print(f"Error: {result['error']}")


def example_5_session_memory():
    """Example 5: Using session memory"""
    print("\n" + "="*60)
    print("Example 5: Session Memory")
    print("="*60 + "\n")
    
    orchestrator = LawMindOrchestrator()
    session_id = "user_123"
    
    # First query
    print("Query 1: What is Section 302 IPC?")
    result1 = orchestrator.query(
        query="What is Section 302 IPC?",
        role="student",
        session_id=session_id,
        use_memory=True
    )
    
    # Second query (related)
    print("\nQuery 2: What is the punishment for it?")
    result2 = orchestrator.query(
        query="What is the punishment for it?",
        role="student",
        session_id=session_id,
        use_memory=True
    )
    
    # Get session context
    print("\n--- Session Context ---")
    context = orchestrator.get_session_context(session_id)
    
    if context["status"] == "success":
        print(f"Total interactions: {context['interaction_count']}")
        for interaction in context['context'][:3]:
            print(f"  - {interaction['query'][:50]}...")
    else:
        print(f"Error: {context['error']}")


def example_6_system_metrics():
    """Example 6: Get system metrics"""
    print("\n" + "="*60)
    print("Example 6: System Metrics")
    print("="*60 + "\n")
    
    orchestrator = LawMindOrchestrator()
    
    # Perform some operations first
    orchestrator.query("What is IPC?", role="public")
    orchestrator.query("What is CrPC?", role="public")
    
    # Get metrics
    metrics = orchestrator.get_metrics()
    
    if metrics["status"] == "success":
        m = metrics["metrics"]
        print(f"Total Requests: {m['total_requests']}")
        print(f"Successful: {m['successful_requests']}")
        print(f"Failed: {m['failed_requests']}")
        print(f"\nAgent Calls:")
        for agent, count in m['agent_calls'].items():
            print(f"  {agent}: {count}")
    else:
        print(f"Error: {metrics['error']}")


def example_7_advanced_retrieval():
    """Example 7: Advanced retrieval with filters"""
    print("\n" + "="*60)
    print("Example 7: Advanced Retrieval")
    print("="*60 + "\n")
    
    from agents import LegalRetrievalAgent
    
    agent = LegalRetrievalAgent()
    
    # Search with metadata filter
    result = agent.process({
        "query": "bail provisions",
        "n_results": 5,
        "metadata_filter": {"document_type": "ACT"},
        "rerank": True
    })
    
    if result["status"] == "success":
        print(f"Query: {result['query']}")
        print(f"Total Results: {result['total_results']}")
        print("\nTop Results:")
        for i, res in enumerate(result['results'][:3], 1):
            print(f"\n{i}. Relevance: {res['relevance_score']:.2f}")
            print(f"   {res['text'][:150]}...")
    else:
        print(f"Error: {result['error']}")


def example_8_case_law_linking():
    """Example 8: Case law linking"""
    print("\n" + "="*60)
    print("Example 8: Case Law Linking")
    print("="*60 + "\n")
    
    from agents import CaseLawLinkingAgent
    
    agent = CaseLawLinkingAgent()
    
    text = """
    In the landmark case of Kesavananda Bharati v. State of Kerala,
    the Supreme Court established the basic structure doctrine.
    This principle was further elaborated in Maneka Gandhi v. Union of India.
    """
    
    result = agent.process({
        "text": text,
        "query": "basic structure doctrine",
        "suggest_precedents": True
    })
    
    if result["status"] == "success":
        print(f"Detected Cases: {result['total_cases']}")
        for case in result['detected_cases']:
            print(f"  - {case['full_name']}")
        
        print(f"\nCitations Found: {len(result['citations'])}")
    else:
        print(f"Error: {result['error']}")


def example_9_irac_analysis():
    """Example 9: IRAC legal analysis"""
    print("\n" + "="*60)
    print("Example 9: IRAC Analysis")
    print("="*60 + "\n")
    
    from agents import ReasoningAnalysisAgent
    
    agent = ReasoningAnalysisAgent()
    
    result = agent.process({
        "query": "Can a person be arrested without a warrant for theft?",
        "context": "The theft involves property worth Rs. 50,000",
        "analysis_type": "irac",
        "use_thinking": True
    })
    
    if result["status"] == "success":
        print("IRAC Analysis:")
        print(f"\n{result['full_analysis'][:500]}...")
        
        if "thinking_process" in result:
            print(f"\n--- Thinking Process (Hidden by default) ---")
            print(f"{result['thinking_process'][:200]}...")
    else:
        print(f"Error: {result['error']}")


def example_10_memory_graph():
    """Example 10: Knowledge graph operations"""
    print("\n" + "="*60)
    print("Example 10: Knowledge Graph")
    print("="*60 + "\n")
    
    from agents import MemoryGraphAgent
    
    agent = MemoryGraphAgent()
    
    # Add concepts
    agent.process({
        "operation": "add_concept",
        "concept_id": "section_420_ipc",
        "concept_type": "legal_provision",
        "attributes": {
            "act": "IPC",
            "topic": "cheating",
            "punishment": "imprisonment"
        }
    })
    
    agent.process({
        "operation": "add_concept",
        "concept_id": "section_406_ipc",
        "concept_type": "legal_provision",
        "attributes": {
            "act": "IPC",
            "topic": "criminal breach of trust"
        }
    })
    
    # Get related concepts
    result = agent.process({
        "operation": "get_related",
        "concept_id": "section_420_ipc",
        "max_depth": 2
    })
    
    if result["status"] == "success":
        print(f"Related concepts to section_420_ipc:")
        print(f"Total: {result['count']}")
        for concept in result['related_concepts'][:5]:
            print(f"  - {concept['concept']} ({concept['relationship']})")
    else:
        print(f"Error: {result['error']}")


def main():
    """Run all examples"""
    print("\n" + "="*60)
    print("  LawMind AI 2.0 - Usage Examples")
    print("="*60)
    
    examples = [
        ("Basic Query", example_1_basic_query),
        ("Role-Based Explanations", example_2_role_based_explanations),
        ("Document Processing", example_3_document_processing),
        ("Workflow Execution", example_4_workflow_execution),
        ("Session Memory", example_5_session_memory),
        ("System Metrics", example_6_system_metrics),
        ("Advanced Retrieval", example_7_advanced_retrieval),
        ("Case Law Linking", example_8_case_law_linking),
        ("IRAC Analysis", example_9_irac_analysis),
        ("Knowledge Graph", example_10_memory_graph),
    ]
    
    print("\nAvailable Examples:")
    for i, (name, _) in enumerate(examples, 1):
        print(f"{i}. {name}")
    
    print("\nRunning Example 1 (Basic Query)...")
    example_1_basic_query()
    
    print("\n\nTo run other examples, call them individually:")
    print("  python -c 'from examples import example_2_role_based_explanations; example_2_role_based_explanations()'")
    
    print("\n" + "="*60)
    print("Examples complete!")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
