# 🚀 LawMind AI 2.0 - Quick Start Guide

## Installation (5 minutes)

### Step 1: Prerequisites
```bash
# Check Python version (3.10+ required)
python --version

# Install Tesseract OCR (optional, for scanned PDFs)
# Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki
# Mac: brew install tesseract
# Linux: sudo apt-get install tesseract-ocr
```

### Step 2: Install Dependencies
```bash
cd lawmind-2.0
pip install -r requirements.txt
```

### Step 3: Configure Environment
```bash
# Copy example environment file
cp .env.example .env

# Edit .env and add your Google API key
# Get API key from: https://makersuite.google.com/app/apikey
```

Required in `.env`:
```
GOOGLE_API_KEY=your_api_key_here
```

### Step 4: Create Data Directories
```bash
mkdir -p data/chroma data/uploads logs
```

## First Run

### Option 1: Command Line
```bash
python run.py
```

### Option 2: Web Interface
```bash
streamlit run streamlit_app/app.py
```

Then open: http://localhost:8501

## Basic Usage

### 1. Process a Document
```python
from orchestrator import LawMindOrchestrator

orchestrator = LawMindOrchestrator()

# Process PDF
result = orchestrator.process_document(
    pdf_path="path/to/document.pdf",
    document_id="my_document"
)

print(f"Document Type: {result['document_type']}")
print(f"Total Chunks: {result['total_chunks']}")
```

### 2. Ask a Question
```python
# Query with role-based explanation
result = orchestrator.query(
    query="What is Section 420 IPC?",
    role="student"  # or: lawyer, judge, police, public
)

print(result['explanation'])
```

### 3. Execute a Workflow
```python
# Run pre-defined workflow
result = orchestrator.execute_workflow(
    workflow_name="analyze_fir",
    workflow_input={"pdf_path": "fir.pdf"}
)
```

## Web Interface Guide

### Upload Document
1. Click sidebar "Upload Legal PDF"
2. Select PDF file
3. Click "Process Document"
4. View extracted entities and metadata

### Chat Interface
1. Select your role (student, lawyer, etc.)
2. Type question in chat input
3. View role-appropriate explanation
4. Expand "Detailed Analysis" for full reasoning

### Workflows
1. Select workflow from sidebar
2. Provide required inputs
3. View step-by-step execution
4. Get synthesized results

## Example Queries

### For Students
```
"Explain Section 302 IPC in simple terms"
"What is the difference between bail and anticipatory bail?"
"How does the Indian Evidence Act work?"
```

### For Lawyers
```
"Analyze the precedent value of Kesavananda Bharati case"
"What are the procedural requirements for filing a writ petition?"
"Compare Section 420 and 406 IPC"
```

### For Police
```
"What is the procedure for registering an FIR?"
"What evidence is required for Section 376 IPC?"
"How to conduct investigation under CrPC Section 157?"
```

## Troubleshooting

### Issue: "Google API Key not found"
**Solution**: Add `GOOGLE_API_KEY` to `.env` file

### Issue: "ChromaDB error"
**Solution**: Delete `data/chroma` folder and restart

### Issue: "OCR not working"
**Solution**: Install Tesseract and set path in `.env`:
```
TESSERACT_PATH=C:/Program Files/Tesseract-OCR/tesseract.exe
```

### Issue: "Module not found"
**Solution**: Install dependencies:
```bash
pip install -r requirements.txt
```

## Next Steps

1. Read [ARCHITECTURE.md](ARCHITECTURE.md) for system design
2. Check [API_REFERENCE.md](API_REFERENCE.md) for detailed API docs
3. Explore [AGENT_DESIGN.md](AGENT_DESIGN.md) for agent details
4. Review example workflows in `examples/`

## Performance Tips

1. **First Query**: May take 10-15 seconds (model initialization)
2. **Subsequent Queries**: 2-5 seconds
3. **Document Processing**: 30-60 seconds per document
4. **Large PDFs**: Use OCR only if needed

## Support

- GitHub Issues: Report bugs and request features
- Documentation: Check `/docs` folder
- Examples: See `/examples` folder

---

**You're ready to use LawMind AI 2.0!** 🎉
