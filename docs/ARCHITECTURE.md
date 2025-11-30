# 🏗️ LawMind AI 2.0 - Architecture

## System Overview

LawMind AI 2.0 is a multi-agent legal intelligence system built on a modular, scalable architecture. The system uses 8 specialized agents coordinated by a central orchestrator.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    User Interface Layer                      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │  Streamlit   │  │     CLI      │  │     API      │      │
│  │     UI       │  │  Interface   │  │  (Future)    │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                   Orchestrator Layer                         │
│  ┌───────────────────────────────────────────────────────┐  │
│  │         LawMindOrchestrator                           │  │
│  │  - Agent coordination                                 │  │
│  │  - Workflow execution                                 │  │
│  │  - Result synthesis                                   │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                      Agent Layer                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │  Document    │  │   Legal      │  │  Case Law    │      │
│  │Intelligence  │  │  Retrieval   │  │   Linking    │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │  Reasoning   │  │ Explanation  │  │   Memory     │      │
│  │  & Analysis  │  │    Agent     │  │    Graph     │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│  ┌──────────────┐  ┌──────────────┐                        │
│  │  Workflow    │  │Observability │                        │
│  │    Agent     │  │    Agent     │                        │
│  └──────────────┘  └──────────────┘                        │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                    Service Layer                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │     PDF      │  │     OCR      │  │   Entity     │      │
│  │  Processor   │  │   Service    │  │  Extractor   │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│  ┌──────────────┐  ┌──────────────┐                        │
│  │   Semantic   │  │    Gemini    │                        │
│  │   Chunker    │  │    Client    │                        │
│  └──────────────┘  └──────────────┘                        │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                   Storage Layer                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   ChromaDB   │  │    Memory    │  │     Logs     │      │
│  │   (Vector)   │  │    Graph     │  │              │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                   External Services                          │
│  ┌──────────────┐  ┌──────────────┐                        │
│  │    Google    │  │  Tesseract   │                        │
│  │    Gemini    │  │     OCR      │                        │
│  └──────────────┘  └──────────────┘                        │
└─────────────────────────────────────────────────────────────┘
```

## Component Details

### 1. User Interface Layer

#### Streamlit UI
- Interactive web interface
- Document upload and processing
- Chat interface with role selection
- Knowledge graph visualization
- System analytics dashboard

#### CLI Interface
- Command-line access
- Batch processing
- Scripting support

### 2. Orchestrator Layer

**LawMindOrchestrator**
- Central coordination hub
- Agent lifecycle management
- Workflow execution engine
- Result aggregation and synthesis
- Error handling and recovery

Key Methods:
- `process_document()`: Document ingestion pipeline
- `query()`: User query processing
- `execute_workflow()`: Workflow execution
- `get_session_context()`: Memory retrieval
- `get_metrics()`: System monitoring

### 3. Agent Layer

#### Document Intelligence Agent
**Purpose**: Document processing and understanding

**Capabilities**:
- PDF text extraction (PyPDF2, pdfplumber)
- OCR for scanned documents (Tesseract)
- Document type detection (FIR, Judgment, Act, etc.)
- Legal entity extraction (sections, acts, cases, parties)
- Semantic chunking with structure awareness
- Vector database storage

**Flow**:
```
PDF → Text Extraction → OCR (if needed) → Type Detection →
Entity Extraction → Semantic Chunking → Vector Storage
```

#### Legal Retrieval Agent
**Purpose**: Semantic search and document retrieval

**Capabilities**:
- Semantic search using embeddings
- Metadata filtering
- Result re-ranking with Gemini
- Relevance scoring
- Multi-vector retrieval

**Flow**:
```
Query → Embedding → Vector Search → Metadata Filter →
Re-ranking → Relevance Scoring → Results
```

#### Case Law Linking Agent
**Purpose**: Citation and precedent management

**Capabilities**:
- Case name detection
- Citation extraction and formatting
- Precedent suggestion
- Landmark case database
- Case summaries generation

**Flow**:
```
Text → Case Detection → Citation Extraction →
Precedent Matching → Summary Generation
```

#### Reasoning & Analysis Agent
**Purpose**: Legal reasoning and analysis

**Capabilities**:
- IRAC method (Issue, Rule, Application, Conclusion)
- Statutory interpretation
- Procedural analysis
- Chain-of-thought reasoning
- Uses Gemini Flash Thinking model

**Flow**:
```
Query + Context → Thinking Model → IRAC Analysis →
Structured Output → Reasoning Chain
```

#### Explanation Agent
**Purpose**: Role-based explanations

**Capabilities**:
- Student-friendly simplification
- Police procedural guides
- Public-accessible language
- Lawyer-level technical depth
- Judge-style judicial reasoning

**Flow**:
```
Legal Content + Role → Role-Specific Prompt →
Gemini Generation → Tailored Explanation
```

#### Memory Graph Agent
**Purpose**: Conversational memory and knowledge graphs

**Capabilities**:
- Interaction tracking
- Concept relationship mapping
- Knowledge graph building
- Session context management
- Conversational continuity

**Data Structure**:
```
Graph: NetworkX DiGraph
Nodes: Concepts, Interactions
Edges: Relationships (mentioned, related, cited)
```

#### Workflow Agent
**Purpose**: Multi-agent orchestration

**Capabilities**:
- Task planning
- Agent coordination
- Multi-step execution
- Result synthesis

**Workflows**:
- analyze_fir
- prepare_bail_argument
- irac_breakdown
- compare_sections
- police_procedure

#### Observability Agent
**Purpose**: System monitoring and safety

**Capabilities**:
- Event logging
- Performance metrics
- Tracing
- Safety filtering
- Response scoring

### 4. Service Layer

#### PDF Processor
- Text extraction from PDFs
- Table extraction
- Image extraction
- Metadata extraction

#### OCR Service
- Image-to-text conversion
- Scanned document processing
- Text-heavy image detection

#### Legal Entity Extractor
- Section references (Section 420, Sec. 302)
- Act references (IPC, CrPC, Evidence Act)
- Case names (Petitioner v. Respondent)
- Party names (accused, complainant)

#### Semantic Chunker
- Structure-aware chunking
- Judgment sections (headnote, facts, reasoning, order)
- Act sections (chapters, sections)
- FIR sections (complainant, incident, accused)
- Generic chunking with overlap

#### Gemini Client
- API wrapper with retry logic
- Text generation
- Thinking model support
- Embedding generation
- Error handling

### 5. Storage Layer

#### ChromaDB (Vector Store)
- Document embeddings
- Semantic search
- Metadata filtering
- Persistent storage

**Schema**:
```python
{
    "id": "doc_id_chunk_0",
    "document": "chunk text",
    "metadata": {
        "document_id": "doc_id",
        "document_type": "JUDGMENT",
        "chunk_index": 0,
        "section": "FACTS",
        "chunk_type": "structural"
    },
    "embedding": [0.1, 0.2, ...]
}
```

#### Memory Graph
- NetworkX graph
- JSON persistence
- Node types: concepts, interactions
- Edge types: relationships

#### Logs
- Structured logging (Loguru)
- File rotation
- Multiple log levels
- Trace information

## Data Flow

### Document Processing Flow
```
1. User uploads PDF
2. Document Intelligence Agent:
   - Extracts text
   - Performs OCR if needed
   - Detects document type
   - Extracts entities
   - Creates semantic chunks
3. Vector Store:
   - Generates embeddings
   - Stores chunks with metadata
4. Memory Graph:
   - Records document concepts
   - Links to entities
```

### Query Processing Flow
```
1. User submits query
2. Legal Retrieval Agent:
   - Generates query embedding
   - Searches vector store
   - Filters by metadata
   - Re-ranks results
3. Reasoning & Analysis Agent:
   - Analyzes query + context
   - Applies IRAC method
   - Generates reasoning chain
4. Explanation Agent:
   - Adapts to user role
   - Generates explanation
5. Memory Graph Agent:
   - Records interaction
   - Updates knowledge graph
6. Return synthesized response
```

### Workflow Execution Flow
```
1. User selects workflow
2. Workflow Agent:
   - Creates execution plan
   - Identifies required agents
3. Orchestrator:
   - Executes agents in sequence
   - Passes outputs between agents
   - Handles errors
4. Result synthesis:
   - Combines agent outputs
   - Formats final result
5. Return to user
```

## Technology Stack

### Core Technologies
- **Python 3.10+**: Primary language
- **Google Gemini 2.0**: LLM (Flash & Flash Thinking)
- **ChromaDB**: Vector database
- **NetworkX**: Graph operations
- **Streamlit**: Web UI

### Document Processing
- **PyPDF2**: PDF text extraction
- **pdfplumber**: Table extraction
- **pdf2image**: PDF to image conversion
- **Tesseract OCR**: Optical character recognition
- **Pillow**: Image processing

### Utilities
- **Loguru**: Logging
- **Pydantic**: Configuration management
- **python-dotenv**: Environment variables
- **tenacity**: Retry logic
- **pytest**: Testing

## Scalability Considerations

### Current Architecture
- Single-process execution
- In-memory agent instances
- Local vector store
- File-based memory graph

### Future Enhancements
- Multi-process agent execution
- Distributed vector store (Pinecone, Weaviate)
- Graph database (Neo4j)
- Message queue for agent communication
- Horizontal scaling with load balancer
- Caching layer (Redis)
- API gateway

## Security

### Current Measures
- API key management via environment variables
- Input validation
- Error handling
- Rate limiting (via tenacity)
- Logging for audit trails

### Future Enhancements
- Authentication and authorization
- Role-based access control
- Data encryption at rest
- Secure API endpoints
- Input sanitization
- Output filtering

## Performance

### Optimization Strategies
- Batch embedding generation
- Result caching
- Lazy agent initialization
- Async operations (future)
- Connection pooling
- Query optimization

### Benchmarks
- Document processing: 30-60s per document
- Query response: 2-5s
- Embedding generation: 0.5-1s per chunk
- Vector search: <1s

---

**Architecture Version**: 2.0
**Last Updated**: 2025-11-30
