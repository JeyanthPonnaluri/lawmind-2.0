# 🚀 START HERE - LawMind AI 2.0

Welcome to **LawMind AI 2.0**, your next-generation multi-agent legal intelligence system!

## ⚡ Quick Start (2 Minutes - Fast Install!)

### Step 1: Install Dependencies

**Option A: Fast Install (Recommended - 2 minutes)**
```bash
pip install -r requirements-minimal.txt
```

**Option B: Interactive Install**
```bash
python install.py
# Choose option 1 for fast install
```

**Option C: Windows Quick Install**
```bash
quick-install.bat
```

This will:
- ✅ Check Python version (3.10+ required)
- ✅ Create necessary directories
- ✅ Install essential dependencies (fast!)
- ✅ Set up environment file

💡 **Note**: Fast install includes all core features. Install OCR/NLP later if needed.
See [FAST_INSTALL.md](FAST_INSTALL.md) for details.

### Step 2: Configure API Key
```bash
# Edit .env file
GOOGLE_API_KEY=your_google_api_key_here
```

Get your API key from: https://makersuite.google.com/app/apikey

### Step 3: Run the System

**Option A: Web Interface (Recommended)**
```bash
streamlit run streamlit_app/app.py
```
Then open: http://localhost:8501

**Option B: Command Line**
```bash
python run.py
```

**Option C: Examples**
```bash
python examples.py
```

## 📚 What Can You Do?

### 1. Upload and Analyze Documents
- Upload legal PDFs (FIRs, Judgments, Acts, Orders)
- Automatic document type detection
- Entity extraction (sections, acts, cases, parties)
- Semantic chunking and storage

### 2. Ask Legal Questions
- Get role-based explanations (student, lawyer, judge, police, public)
- Semantic search across documents
- IRAC analysis
- Case law linking
- Precedent suggestions

### 3. Execute Workflows
- **Analyze FIR**: Complete FIR analysis
- **Prepare Bail Argument**: Bail application assistance
- **IRAC Breakdown**: Structured legal analysis
- **Compare Sections**: Multi-section comparison
- **Police Procedure**: Procedural guidance

### 4. Build Knowledge
- Conversational memory
- Knowledge graph building
- Session context tracking
- Concept relationships

## 🎯 Example Queries

Try these in the chat interface:

**For Students:**
- "Explain Section 420 IPC in simple terms"
- "What is the difference between bail and anticipatory bail?"
- "How does the Indian Evidence Act work?"

**For Lawyers:**
- "Analyze the precedent value of Kesavananda Bharati case"
- "What are the procedural requirements for filing a writ petition?"
- "Compare Section 420 and 406 IPC"

**For Police:**
- "What is the procedure for registering an FIR?"
- "What evidence is required for Section 376 IPC?"
- "How to conduct investigation under CrPC Section 157?"

**For Public:**
- "What are my rights if arrested?"
- "How do I file a complaint?"
- "What is a cognizable offense?"

## 📖 Documentation

### Essential Reading
1. **README.md** - Main documentation
2. **docs/QUICKSTART.md** - Detailed setup guide
3. **docs/ARCHITECTURE.md** - System architecture
4. **docs/API_REFERENCE.md** - API documentation

### Advanced Topics
- **docs/AGENT_DESIGN.md** - Agent specifications
- **docs/ROADMAP.md** - Future plans
- **PROJECT_SUMMARY.md** - Complete project overview

## 🏗️ Project Structure

```
lawmind-2.0/
├── agents/              # 8 specialized AI agents
├── services/            # Core services (PDF, OCR, NLP)
├── vectorstore/         # Document embeddings
├── memory/              # Knowledge graph
├── orchestrator/        # Central coordinator
├── streamlit_app/       # Web interface
├── configs/             # Configuration
├── tests/               # Test suite
└── docs/                # Documentation
```

## 🤖 The 8 Agents

1. **Document Intelligence** - PDF processing, OCR, entity extraction
2. **Legal Retrieval** - Semantic search, re-ranking
3. **Case Law Linking** - Citation detection, precedents
4. **Reasoning & Analysis** - IRAC, statutory interpretation
5. **Explanation** - Role-based explanations
6. **Memory Graph** - Conversational memory
7. **Workflow** - Multi-agent orchestration
8. **Observability** - Logging, metrics, monitoring

## 💡 Usage Examples

### Python API
```python
from orchestrator import LawMindOrchestrator

# Initialize
orchestrator = LawMindOrchestrator()

# Process document
result = orchestrator.process_document("document.pdf")

# Ask question
result = orchestrator.query(
    query="What is Section 420 IPC?",
    role="student"
)

print(result['explanation'])
```

### Web Interface
1. Select your role (student, lawyer, etc.)
2. Upload documents (optional)
3. Ask questions in chat
4. View detailed analysis
5. Explore knowledge graph

## 🔧 Configuration

### Environment Variables (.env)
```bash
# Required
GOOGLE_API_KEY=your_key_here

# Optional
GEMINI_MODEL=gemini-2.0-flash-exp
CHUNK_SIZE=1000
MAX_RETRIEVAL_RESULTS=10
LOG_LEVEL=INFO
```

### Agent Configuration (configs/agent_config.yaml)
- Model selection
- Temperature settings
- Token limits
- Workflow definitions

## 🐛 Troubleshooting

### "Google API Key not found"
**Solution**: Add `GOOGLE_API_KEY` to `.env` file

### "ChromaDB error"
**Solution**: Delete `data/chroma` folder and restart

### "OCR not working"
**Solution**: Install Tesseract OCR
- Windows: https://github.com/UB-Mannheim/tesseract/wiki
- Mac: `brew install tesseract`
- Linux: `sudo apt-get install tesseract-ocr`

### "Module not found"
**Solution**: Run `pip install -r requirements.txt`

## 🚢 Docker Deployment

```bash
# Build image
docker build -t lawmind-ai:2.0 .

# Run container
docker run -p 8501:8501 -e GOOGLE_API_KEY=your_key lawmind-ai:2.0
```

## 🧪 Testing

```bash
# Run all tests
pytest tests/

# Run specific test
pytest tests/test_orchestrator.py

# Run with coverage
pytest --cov=. tests/
```

## 📊 System Requirements

### Minimum
- Python 3.10+
- 4GB RAM
- 2GB disk space
- Internet connection

### Recommended
- Python 3.11+
- 8GB RAM
- 5GB disk space
- Fast internet connection

## 🎓 Learning Path

### Beginner
1. Run `python install.py`
2. Start web interface
3. Try example queries
4. Upload a document
5. Explore different roles

### Intermediate
1. Read ARCHITECTURE.md
2. Run `python examples.py`
3. Try different workflows
4. Explore API reference
5. Customize agent config

### Advanced
1. Study agent design
2. Write custom agents
3. Create new workflows
4. Extend services
5. Contribute to project

## 🤝 Getting Help

### Documentation
- Check `/docs` folder
- Read API reference
- Review examples

### Common Issues
- See troubleshooting section
- Check GitHub issues
- Review logs in `/logs`

### Community
- Open GitHub issue
- Join discussions
- Contribute improvements

## 🎉 Next Steps

Now that you're set up:

1. ✅ **Try the web interface** - Most user-friendly
2. ✅ **Run examples** - Learn by doing
3. ✅ **Upload a document** - See document intelligence
4. ✅ **Ask questions** - Test different roles
5. ✅ **Execute workflows** - See multi-agent coordination
6. ✅ **Read documentation** - Deep dive into features
7. ✅ **Customize configuration** - Make it yours
8. ✅ **Contribute** - Help improve the system

## 🌟 Key Features to Explore

### Must Try
- ⭐ Role-based explanations
- ⭐ Document processing
- ⭐ IRAC analysis
- ⭐ Case law linking
- ⭐ Knowledge graph

### Advanced
- 🚀 Custom workflows
- 🚀 Memory graph
- 🚀 Multi-document search
- 🚀 Precedent suggestions
- 🚀 System metrics

## 📞 Support

- **Documentation**: `/docs` folder
- **Examples**: `examples.py`
- **Issues**: GitHub issues
- **Email**: contact@lawmind.ai

---

## 🎯 Quick Commands Reference

```bash
# Installation
python install.py

# Run web interface
streamlit run streamlit_app/app.py

# Run CLI
python run.py

# Run examples
python examples.py

# Run tests
pytest tests/

# Docker build
docker build -t lawmind-ai:2.0 .

# Docker run
docker run -p 8501:8501 lawmind-ai:2.0
```

---

**Ready to start?** Run `streamlit run streamlit_app/app.py` and open http://localhost:8501

**Need help?** Check `docs/QUICKSTART.md` for detailed instructions

**Want to learn more?** Read `README.md` and explore `/docs`

---

**LawMind AI 2.0** - Empowering legal intelligence with multi-agent AI ⚖️
