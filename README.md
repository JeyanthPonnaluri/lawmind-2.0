# ⚖️ LawMind AI 2.0

**Next-Generation Multi-Agent Legal Intelligence System**

LawMind AI 2.0 is a production-quality, fully modular multi-agent system designed for advanced legal reasoning, document analysis, and intelligent legal assistance.

## 🎯 Features

### Core Capabilities
- ✅ **Document Intelligence**: PDF processing, OCR, entity extraction
- ✅ **Semantic Search**: Advanced RAG with metadata filtering and re-ranking
- ✅ **Case Law Linking**: Citation detection, precedent matching
- ✅ **Legal Reasoning**: IRAC method, statutory interpretation, chain-of-thought
- ✅ **Role-Based Explanations**: Tailored for lawyers, judges, police, students, public
- ✅ **Memory Graph**: Long-term conversational memory and knowledge graphs
- ✅ **Workflow Automation**: Pre-defined multi-agent workflows
- ✅ **Observability**: Comprehensive logging, tracing, and metrics

### Document Types Supported
- First Information Reports (FIRs)
- Court Judgments
- Legal Acts and Statutes
- Court Orders
- Petitions
- Legal Briefs

## 🏗️ Architecture

### Multi-Agent System (8 Specialized Agents)

1. **Document Intelligence Agent**
   - PDF text extraction
   - OCR for scanned documents
   - Legal entity recognition (sections, acts, cases, parties)
   - Semantic chunking with structure awareness
   - Vector database storage

2. **Legal Retrieval Agent**
   - Semantic search across documents
   - Metadata filtering
   - Result re-ranking using Gemini
   - Multi-vector retrieval
   - Relevance scoring

3. **Case Law Linking Agent**
   - Case name detection
   - Citation extraction and formatting
   - Precedent suggestion
   - Landmark case database
   - Case summaries

4. **Reasoning & Analysis Agent**
   - IRAC method (Issue, Rule, Application, Conclusion)
   - Statutory interpretation
   - Procedural analysis
   - Chain-of-thought reasoning
   - Uses Gemini Flash Thinking model

5. **Explanation Agent**
   - Role-based explanations
   - Simplification for public
   - Technical depth for lawyers
   - Procedural guides for police
   - Judicial perspective for judges

6. **Memory Graph Agent**
   - Conversational continuity
   - Knowledge graph building
   - Concept relationship tracking
   - Session context management
   - Interaction history

7. **Workflow Agent**
   - Multi-agent orchestration
   - Task planning
   - Pre-defined workflows
   - Result synthesis

8. **Observability Agent**
   - Logging and tracing
   - Performance metrics
   - Safety filtering
   - Response scoring

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Google API Key (for Gemini) - Get it from: https://makersuite.google.com/app/apikey

### ⚡ Fast Installation (2 minutes - Recommended)

```bash
# 1. Install minimal dependencies (FAST!)
pip install -r requirements-minimal.txt

# 2. Setup environment
copy .env.example .env
# Edit .env and add: GOOGLE_API_KEY=your_key_here

# 3. Test installation
python test-install.py

# 4. Run the app
streamlit run streamlit_app/app.py
```

**What you get:** All core features including all 8 agents, document processing, semantic search, legal reasoning, and web UI!

**What's optional:** OCR for scanned PDFs and advanced NLP (install later if needed)

### 🐢 Full Installation (10+ minutes)

For all features including OCR and advanced NLP:

```bash
# Interactive installer
python install.py

# Or direct install
pip install -r requirements.txt
```

### 📖 More Installation Options

See [INSTALL_SUMMARY.md](INSTALL_SUMMARY.md) for:
- Windows quick install script
- Docker deployment
- Manual installation
- Troubleshooting guide

## 📖 Usage

### Command Line Interface

```python
from orchestrator import LawMindOrchestrator

# Initialize
orchestrator = LawMindOrchestrator()

# Process a document
result = orchestrator.process_document("path/to/document.pdf")

# Query the system
result = orchestrator.query(
    query="What is Section 420 IPC?",
    role="student"
)

# Execute a workflow
result = orchestrator.execute_workflow(
    "analyze_fir",
    {"pdf_path": "path/to/fir.pdf"}
)
```

### Web Interface

1. Start the Streamlit app:
```bash
streamlit run streamlit_app/app.py
```

2. Open browser at `http://localhost:8501`

3. Features:
   - Upload and process legal documents
   - Chat interface with role selection
   - Knowledge graph visualization
   - System analytics and metrics
   - Pre-defined workflows

## 🔧 Configuration

### Agent Configuration
Edit `configs/agent_config.yaml` to customize:
- Agent models and parameters
- Temperature and token limits
- Workflow definitions
- Agent capabilities

### Environment Variables
Edit `.env` to configure:
- Google API credentials
- Vector store settings
- Memory configuration
- Logging preferences
- OCR settings

## 📊 Workflows

### Pre-defined Workflows

1. **Analyze FIR**
   - Document processing
   - Entity extraction
   - Legal analysis
   - Role-based explanation

2. **Prepare Bail Argument**
   - Document analysis
   - Case law linking
   - Precedent research
   - Argument structuring

3. **IRAC Breakdown**
   - Issue identification
   - Rule extraction
   - Application analysis
   - Conclusion generation

4. **Compare Sections**
   - Multi-section retrieval
   - Comparative analysis
   - Difference highlighting

5. **Police Procedure**
   - Procedural requirements
   - Step-by-step guide
   - Legal compliance checklist

## 🧪 Testing

Run tests:
```bash
pytest tests/
```

Run specific test:
```bash
pytest tests/test_orchestrator.py
```

## 📁 Project Structure

```
lawmind-2.0/
├── agents/              # 8 specialized agents
├── configs/             # Configuration files
├── data/                # Data storage
├── docs/                # Documentation
├── logs/                # Log files
├── memory/              # Knowledge graph
├── orchestrator/        # Main orchestrator
├── services/            # Core services
├── streamlit_app/       # Web UI
├── tests/               # Test suite
├── tools/               # Utilities
├── vectorstore/         # Vector database
├── requirements.txt     # Dependencies
├── run.py              # Main entry point
└── README.md           # This file
```

## 🔐 Security & Safety

- Input validation and sanitization
- Rate limiting and retry logic
- Error handling and logging
- Safety filtering for content
- Secure API key management

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- Built with Google Gemini 2.0 Flash and Flash Thinking
- Powered by ChromaDB for vector storage
- UI built with Streamlit
- OCR powered by Tesseract

## 📞 Support

For issues, questions, or contributions:
- Open an issue on GitHub
- Check the documentation in `/docs`
- Review the architecture guide

---

**LawMind AI 2.0** - Empowering legal intelligence with multi-agent AI
