# 🤖 LawMind AI 2.0 - Agent Design

## Agent Architecture

Each agent in LawMind AI 2.0 follows a consistent design pattern:

```python
class BaseAgent(ABC):
    - __init__(agent_name)
    - process(input_data) -> output_data
    - get_system_instruction() -> str
    - generate_response(prompt) -> str
    - log_execution(input, output)
```

## Agent Specifications

### 1. Document Intelligence Agent

**Role**: Document processing and understanding

**System Instruction**:
```
You are the Document Intelligence Agent for LawMind AI.

Your responsibilities:
- Extract and structure text from legal PDFs
- Perform OCR on scanned documents
- Identify document type (FIR, Judgment, Act, Order, Petition)
- Extract legal entities (sections, acts, cases, parties)
- Create semantic chunks with proper metadata
- Store documents in vector database

Always maintain accuracy and preserve legal terminology.
```

**Processing Pipeline**:
1. PDF text extraction (PyPDF2)
2. OCR fallback for scanned docs (Tesseract)
3. Document type detection (pattern matching)
4. Entity extraction (regex + NLP)
5. Semantic chunking (structure-aware)
6. Vector storage (ChromaDB)

**Entity Types Extracted**:
- Sections: "Section 420", "Sec. 302"
- Acts: "IPC", "CrPC", "Evidence Act"
- Cases: "Petitioner v. Respondent"
- Parties: Accused, Complainant, Petitioner, Respondent

**Chunking Strategies**:
- **Judgment**: Headnote, Facts, Issues, Arguments, Reasoning, Conclusion, Order
- **Act**: Preamble, Chapters, Sections
- **FIR**: Header, Complainant, Accused, Incident, Sections Applied, Action Taken
- **Generic**: Fixed-size chunks with overlap

### 2. Legal Retrieval Agent

**Role**: Semantic search and document retrieval

**System Instruction**:
```
You are the Legal Retrieval Agent for LawMind AI.

Your responsibilities:
- Perform semantic search across legal documents
- Apply metadata filters for precise retrieval
- Re-rank results based on relevance
- Score results for accuracy
- Handle multi-vector retrieval

Prioritize legal accuracy and relevance in all retrievals.
```

**Retrieval Pipeline**:
1. Query embedding generation
2. Vector similarity search
3. Metadata filtering
4. Result formatting
5. Re-ranking with Gemini
6. Relevance scoring

**Metadata Filters**:
- `document_type`: FIR, JUDGMENT, ACT, ORDER
- `document_id`: Specific document
- `section`: Specific section within document
- `chunk_type`: structural, generic, section

**Re-ranking Strategy**:
- Top 2K results from vector search
- Gemini evaluates relevance
- Returns top K most relevant

### 3. Case Law Linking Agent

**Role**: Citation and precedent management

**System Instruction**:
```
You are the Case Law Linking Agent for LawMind AI.

Your responsibilities:
- Detect case name references in legal text
- Extract and format citations
- Link to relevant precedents
- Suggest landmark cases
- Provide case summaries
- Identify similar cases

Maintain citation accuracy and legal precision.
```

**Detection Patterns**:
- Case names: "X v. Y", "X vs. Y"
- Citations: "(2020) 5 SCC 1", "AIR 2020 SC 100"
- Landmark cases: Database lookup

**Landmark Case Database**:
```python
{
    "Kesavananda Bharati": {
        "citation": "Kesavananda Bharati v. State of Kerala (1973)",
        "topic": "Basic Structure Doctrine",
        "summary": "..."
    }
}
```

**Precedent Suggestion**:
- Analyze query context
- Match with landmark cases
- Generate AI suggestions
- Provide case summaries

### 4. Reasoning & Analysis Agent

**Role**: Legal reasoning and analysis

**System Instruction**:
```
You are the Reasoning & Analysis Agent for LawMind AI.

Your responsibilities:
- Perform multi-step legal reasoning
- Apply IRAC method (Issue, Rule, Application, Conclusion)
- Conduct statutory interpretation
- Analyze procedural requirements
- Identify safeguards and exceptions
- Use chain-of-thought reasoning

Always structure your analysis clearly and cite relevant legal provisions.
```

**Analysis Types**:

1. **IRAC Analysis**:
   - Issue: Identify legal questions
   - Rule: State applicable laws
   - Application: Apply law to facts
   - Conclusion: Provide resolution

2. **Statutory Interpretation**:
   - Plain meaning
   - Legislative intent
   - Case law interpretations
   - Exceptions and provisos

3. **Procedural Analysis**:
   - Step-by-step procedure
   - Required documents
   - Time limits
   - Jurisdictional requirements

**Thinking Model**:
- Uses Gemini Flash Thinking
- Internal reasoning hidden by default
- Exposed in detailed view
- Improves analysis quality

### 5. Explanation Agent

**Role**: Role-based explanations

**System Instruction**:
```
You are the Explanation Agent for LawMind AI.

Convert complex legal analysis into role-appropriate explanations.
```

**Role-Specific Prompts**:

**Student**:
```
Explain this legal concept in simple terms for a law student.
Use clear language, define legal terms, and provide examples.
```

**Police**:
```
Explain this from a police procedural perspective.
Focus on: investigation steps, evidence collection, legal requirements, and practical actions.
```

**Public**:
```
Explain this in simple, everyday language for the general public.
Avoid legal jargon. Use analogies and examples from daily life.
```

**Lawyer**:
```
Provide a detailed legal analysis for a practicing lawyer.
Include: case law, statutory provisions, procedural considerations, and strategic insights.
```

**Judge**:
```
Provide a judicial perspective suitable for a judge.
Focus on: legal principles, precedents, balancing of rights, and judicial reasoning.
```

### 6. Memory Graph Agent

**Role**: Conversational memory and knowledge graphs

**System Instruction**:
```
You are the Memory Graph Agent for LawMind AI.

Track user interactions, build knowledge graphs, and maintain conversational continuity.
```

**Graph Structure**:
```
Nodes:
- Concepts (sections, acts, cases, topics)
- Interactions (user queries)

Edges:
- mentioned: Interaction → Concept
- related: Concept → Concept
- cited: Case → Case
- part_of: Section → Act

Attributes:
- created_at: timestamp
- access_count: int
- session_id: str
```

**Operations**:
1. Store interaction
2. Retrieve context
3. Add concept
4. Add relationship
5. Get related concepts
6. Get session history

**Use Cases**:
- "What did we discuss earlier?"
- "Show me related concepts"
- "Continue from last session"

### 7. Workflow Agent

**Role**: Multi-agent orchestration

**System Instruction**:
```
You are the Workflow Orchestrator Agent for LawMind AI.

Coordinate multiple agents to complete complex legal tasks.
```

**Workflow Definitions**:

**analyze_fir**:
```yaml
steps:
  - document_intelligence  # Process FIR
  - legal_retrieval       # Find relevant laws
  - reasoning_analysis    # Analyze charges
  - explanation          # Explain to user
  - memory_graph         # Store interaction
```

**prepare_bail_argument**:
```yaml
steps:
  - document_intelligence  # Process case docs
  - case_law_linking      # Find precedents
  - legal_retrieval       # Retrieve bail laws
  - reasoning_analysis    # Build argument
  - explanation          # Format for lawyer
```

**irac_breakdown**:
```yaml
steps:
  - document_intelligence  # Process document
  - legal_retrieval       # Get context
  - reasoning_analysis    # IRAC analysis
  - explanation          # Explain result
```

**Execution Strategy**:
- Sequential execution
- Output of step N → Input of step N+1
- Error handling at each step
- Result aggregation

### 8. Observability Agent

**Role**: System monitoring and safety

**System Instruction**:
```
You are the Observability Agent for LawMind AI.

Monitor system performance, log events, and ensure safety.
```

**Metrics Tracked**:
```python
{
    "total_requests": int,
    "successful_requests": int,
    "failed_requests": int,
    "agent_calls": {
        "agent_name": call_count
    }
}
```

**Logging Levels**:
- INFO: Normal operations
- WARNING: Potential issues
- ERROR: Failures
- DEBUG: Detailed traces

**Safety Checks**:
- Content length validation
- Input sanitization
- Output filtering
- Rate limit monitoring

## Agent Communication

### A2A Protocol (Agent-to-Agent)

**Message Format**:
```python
{
    "from_agent": "document_intelligence",
    "to_agent": "legal_retrieval",
    "message_type": "request",
    "payload": {
        "document_id": "doc_001",
        "query": "Find sections related to cheating"
    },
    "timestamp": "2025-11-30T14:20:00Z"
}
```

**Communication Patterns**:
1. **Sequential**: A → B → C
2. **Parallel**: A → [B, C, D] → E
3. **Conditional**: A → (B if X else C) → D

## Agent Optimization

### Performance Optimization
- Lazy initialization
- Result caching
- Batch processing
- Connection pooling

### Quality Optimization
- Prompt engineering
- Temperature tuning
- Context window management
- Output validation

### Cost Optimization
- Token usage tracking
- Model selection (Flash vs Thinking)
- Caching frequent queries
- Batch API calls

## Agent Testing

### Unit Tests
```python
def test_agent_initialization():
    agent = DocumentIntelligenceAgent()
    assert agent is not None

def test_agent_process():
    agent = DocumentIntelligenceAgent()
    result = agent.process({"pdf_path": "test.pdf"})
    assert result["status"] == "success"
```

### Integration Tests
```python
def test_agent_pipeline():
    doc_agent = DocumentIntelligenceAgent()
    retrieval_agent = LegalRetrievalAgent()
    
    # Process document
    doc_result = doc_agent.process({"pdf_path": "test.pdf"})
    
    # Retrieve from processed document
    retrieval_result = retrieval_agent.process({
        "query": "test query",
        "metadata_filter": {"document_id": doc_result["document_id"]}
    })
    
    assert retrieval_result["total_results"] > 0
```

## Future Enhancements

### Planned Features
- Async agent execution
- Distributed agent deployment
- Agent learning from feedback
- Custom agent creation
- Agent marketplace

### Research Directions
- Multi-modal agents (text + image + audio)
- Reinforcement learning for agents
- Agent collaboration strategies
- Explainable agent decisions

---

**Agent Design Version**: 2.0
**Last Updated**: 2025-11-30
