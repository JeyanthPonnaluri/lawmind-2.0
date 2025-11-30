# 📚 LawMind AI 2.0 - API Reference

## Orchestrator API

### LawMindOrchestrator

Main orchestrator class for coordinating all agents.

#### `__init__()`
Initialize the orchestrator and all agents.

```python
from orchestrator import LawMindOrchestrator

orchestrator = LawMindOrchestrator()
```

#### `process_document(pdf_path: str, document_id: Optional[str] = None) -> Dict`

Process a legal document.

**Parameters**:
- `pdf_path` (str): Path to PDF file
- `document_id` (str, optional): Unique document identifier

**Returns**: Dict with:
- `status`: "success" or "error"
- `document_id`: Document identifier
- `document_type`: Detected type (FIR, JUDGMENT, ACT, etc.)
- `total_pages`: Number of pages
- `total_chunks`: Number of chunks created
- `entities`: Extracted legal entities
- `metadata`: Document metadata

**Example**:
```python
result = orchestrator.process_document(
    pdf_path="documents/judgment.pdf",
    document_id="judgment_001"
)
```

#### `query(query: str, role: str = "public", session_id: str = "default", use_memory: bool = True) -> Dict`

Process a user query with role-based explanation.

**Parameters**:
- `query` (str): User question
- `role` (str): User role (student, lawyer, judge, police, public)
- `session_id` (str): Session identifier for memory
- `use_memory` (bool): Whether to use conversational memory

**Returns**: Dict with:
- `status`: "success" or "error"
- `query`: Original query
- `role`: User role
- `explanation`: Role-based explanation
- `analysis`: Detailed legal analysis
- `retrieved_documents`: Number of documents retrieved

**Example**:
```python
result = orchestrator.query(
    query="What is Section 420 IPC?",
    role="student",
    session_id="user_123"
)
print(result['explanation'])
```

#### `execute_workflow(workflow_name: str, workflow_input: Dict) -> Dict`

Execute a predefined workflow.

**Parameters**:
- `workflow_name` (str): Workflow name (analyze_fir, prepare_bail_argument, etc.)
- `workflow_input` (Dict): Input data for workflow

**Returns**: Dict with workflow execution plan and results

**Example**:
```python
result = orchestrator.execute_workflow(
    workflow_name="analyze_fir",
    workflow_input={"pdf_path": "fir.pdf"}
)
```

#### `get_session_context(session_id: str) -> Dict`

Get conversational context for a session.

**Parameters**:
- `session_id` (str): Session identifier

**Returns**: Dict with session interactions and concepts

**Example**:
```python
context = orchestrator.get_session_context("user_123")
```

#### `get_metrics() -> Dict`

Get system performance metrics.

**Returns**: Dict with system metrics

**Example**:
```python
metrics = orchestrator.get_metrics()
print(f"Total requests: {metrics['metrics']['total_requests']}")
```

## Agent APIs

### DocumentIntelligenceAgent

#### `process(input_data: Dict) -> Dict`

Process a legal document.

**Input**:
```python
{
    "pdf_path": "path/to/document.pdf",
    "document_id": "doc_001"
}
```

**Output**:
```python
{
    "status": "success",
    "document_id": "doc_001",
    "document_type": "JUDGMENT",
    "total_pages": 25,
    "total_chunks": 50,
    "entities": {...},
    "metadata": {...}
}
```

### LegalRetrievalAgent

#### `process(input_data: Dict) -> Dict`

Retrieve relevant legal documents.

**Input**:
```python
{
    "query": "Section 420 IPC",
    "n_results": 10,
    "metadata_filter": {"document_type": "ACT"},
    "rerank": True
}
```

**Output**:
```python
{
    "status": "success",
    "query": "Section 420 IPC",
    "total_results": 10,
    "results": [
        {
            "id": "doc_001_chunk_5",
            "text": "...",
            "metadata": {...},
            "relevance_score": 0.95
        }
    ]
}
```

### CaseLawLinkingAgent

#### `process(input_data: Dict) -> Dict`

Detect and link case law references.

**Input**:
```python
{
    "text": "In Kesavananda Bharati v. State of Kerala...",
    "query": "basic structure doctrine",
    "suggest_precedents": True
}
```

**Output**:
```python
{
    "status": "success",
    "detected_cases": [...],
    "citations": [...],
    "suggested_precedents": {...},
    "case_summaries": [...]
}
```

### ReasoningAnalysisAgent

#### `process(input_data: Dict) -> Dict`

Perform legal reasoning and analysis.

**Input**:
```python
{
    "query": "Is bail applicable in this case?",
    "context": "...",
    "analysis_type": "irac",  # or "statutory", "procedural", "general"
    "use_thinking": True
}
```

**Output**:
```python
{
    "status": "success",
    "analysis_type": "irac",
    "full_analysis": "...",
    "thinking_process": "..."  # if use_thinking=True
}
```

### ExplanationAgent

#### `process(input_data: Dict) -> Dict`

Generate role-based explanations.

**Input**:
```python
{
    "content": "Legal analysis text...",
    "role": "student",  # or "lawyer", "judge", "police", "public"
    "query": "Original question"
}
```

**Output**:
```python
{
    "status": "success",
    "role": "student",
    "explanation": "Simplified explanation..."
}
```

### MemoryGraphAgent

#### `process(input_data: Dict) -> Dict`

Manage conversational memory and knowledge graph.

**Operations**:

1. **Store Interaction**:
```python
{
    "operation": "store",
    "session_id": "user_123",
    "query": "What is Section 420?",
    "concepts": ["section", "ipc", "cheating"]
}
```

2. **Retrieve Context**:
```python
{
    "operation": "retrieve",
    "session_id": "user_123"
}
```

3. **Add Concept**:
```python
{
    "operation": "add_concept",
    "concept_id": "section_420",
    "concept_type": "legal_provision",
    "attributes": {"act": "IPC", "topic": "cheating"}
}
```

4. **Get Related Concepts**:
```python
{
    "operation": "get_related",
    "concept_id": "section_420",
    "max_depth": 2
}
```

### WorkflowAgent

#### `process(input_data: Dict) -> Dict`

Execute multi-agent workflows.

**Input**:
```python
{
    "workflow": "analyze_fir",
    "input": {"pdf_path": "fir.pdf"}
}
```

**Output**:
```python
{
    "status": "success",
    "workflow": "analyze_fir",
    "steps": ["document_intelligence", "legal_retrieval", ...],
    "execution_plan": [...]
}
```

### ObservabilityAgent

#### `process(input_data: Dict) -> Dict`

Monitor system and log events.

**Operations**:

1. **Log Event**:
```python
{
    "operation": "log",
    "event_type": "info",  # or "error"
    "agent_name": "document_intelligence",
    "message": "Document processed successfully"
}
```

2. **Get Metrics**:
```python
{
    "operation": "metrics"
}
```

3. **Safety Check**:
```python
{
    "operation": "safety_check",
    "content": "Text to check..."
}
```

## Service APIs

### GeminiClient

#### `generate(prompt: str, temperature: float = 0.3, max_tokens: int = 8000, system_instruction: str = None) -> str`

Generate text using Gemini.

#### `generate_with_thinking(prompt: str, temperature: float = 0.4) -> Dict`

Generate with thinking model.

**Returns**:
```python
{
    "thinking": "Internal reasoning...",
    "response": "Final answer..."
}
```

#### `embed_text(text: str) -> List[float]`

Generate embeddings for text.

#### `embed_query(query: str) -> List[float]`

Generate embeddings for query.

### ChromaVectorStore

#### `add_documents(documents: List[str], metadatas: List[Dict], ids: List[str] = None) -> None`

Add documents to vector store.

#### `search(query: str, n_results: int = 10, metadata_filter: Dict = None) -> Dict`

Search for similar documents.

#### `delete_documents(ids: List[str]) -> None`

Delete documents by IDs.

#### `get_collection_stats() -> Dict`

Get collection statistics.

### MemoryGraph

#### `add_concept(concept_id: str, concept_type: str, attributes: Dict = None) -> None`

Add concept to knowledge graph.

#### `add_relationship(source: str, target: str, relationship_type: str, attributes: Dict = None) -> None`

Add relationship between concepts.

#### `get_related_concepts(concept_id: str, max_depth: int = 2) -> List[Dict]`

Get related concepts.

#### `add_user_interaction(query: str, concepts: List[str], session_id: str) -> None`

Record user interaction.

#### `get_session_context(session_id: str, limit: int = 10) -> List[Dict]`

Get session context.

## Error Handling

All API methods return a dict with `status` field:
- `"success"`: Operation completed successfully
- `"error"`: Operation failed, check `error` field for details

**Example**:
```python
result = orchestrator.query("What is Section 420?")

if result["status"] == "success":
    print(result["explanation"])
else:
    print(f"Error: {result['error']}")
```

## Rate Limiting

The system implements automatic retry logic with exponential backoff:
- Max retries: 3 (configurable in `.env`)
- Initial delay: 2 seconds
- Exponential multiplier: 2x

## Async Support (Future)

Future versions will support async operations:
```python
result = await orchestrator.query_async("What is Section 420?")
```

---

**API Version**: 2.0
**Last Updated**: 2025-11-30
