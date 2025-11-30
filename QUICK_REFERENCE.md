# ⚡ Quick Reference Card

## 🚀 Installation (Choose One)

```bash
# FASTEST (2 min) - Recommended
pip install -r requirements-minimal.txt

# FULL (10 min) - All features
pip install -r requirements.txt

# WINDOWS - One-click
quick-install.bat

# INTERACTIVE - Choose during install
python install.py
```

## 🔧 Setup

```bash
# 1. Copy environment file
copy .env.example .env

# 2. Add your API key to .env
GOOGLE_API_KEY=your_key_here

# 3. Test installation
python test-install.py
```

## ▶️ Run

```bash
# Web UI (Recommended)
streamlit run streamlit_app/app.py

# Command Line
python run.py

# Examples
python examples.py
```

## 📁 Key Files

| File | Purpose |
|------|---------|
| `requirements-minimal.txt` | Fast install (2 min) |
| `requirements.txt` | Full install (10 min) |
| `test-install.py` | Verify installation |
| `run.py` | CLI entry point |
| `examples.py` | Usage examples |
| `streamlit_app/app.py` | Web interface |

## 📚 Documentation

| Doc | What's Inside |
|-----|---------------|
| `START_HERE.md` | Begin here! |
| `INSTALL_SUMMARY.md` | Installation guide |
| `FAST_INSTALL.md` | Speed tips |
| `README.md` | Main docs |
| `docs/QUICKSTART.md` | Detailed setup |
| `docs/ARCHITECTURE.md` | System design |
| `docs/API_REFERENCE.md` | API docs |

## 🤖 The 8 Agents

1. **Document Intelligence** - PDF, OCR, entities
2. **Legal Retrieval** - Search, re-rank
3. **Case Law Linking** - Citations, precedents
4. **Reasoning & Analysis** - IRAC, interpretation
5. **Explanation** - Role-based output
6. **Memory Graph** - Context, history
7. **Workflow** - Multi-agent tasks
8. **Observability** - Logs, metrics

## 💬 Example Queries

```python
from orchestrator import LawMindOrchestrator

orchestrator = LawMindOrchestrator()

# Basic query
result = orchestrator.query(
    query="What is Section 420 IPC?",
    role="student"
)

# Process document
result = orchestrator.process_document("doc.pdf")

# Execute workflow
result = orchestrator.execute_workflow(
    "analyze_fir",
    {"pdf_path": "fir.pdf"}
)
```

## 🎯 5 Roles

- `student` - Simple explanations
- `lawyer` - Technical depth
- `judge` - Judicial perspective
- `police` - Procedural focus
- `public` - Accessible language

## 🔄 5 Workflows

- `analyze_fir` - FIR analysis
- `prepare_bail_argument` - Bail assistance
- `irac_breakdown` - Legal analysis
- `compare_sections` - Section comparison
- `police_procedure` - Procedural guide

## 🆘 Quick Fixes

| Problem | Solution |
|---------|----------|
| Import error (pdf2image) | `pip install pdf2image Pillow pyyaml` |
| Slow install | Use `requirements-core.txt` |
| Import error | Run `python test-install.py` |
| No API key | Add to `.env` file |
| OCR not working | `pip install pytesseract` |
| ChromaDB error | Delete `data/chroma` folder |

### Emergency Fix
```bash
python fix-install.py
```

## 📊 What's Included

### Fast Install ✅
- All 8 agents
- PDF text processing
- Semantic search
- Legal reasoning
- Web UI
- All workflows

### Not Included ❌
- OCR (scanned PDFs)
- Advanced NLP

### Add Later 💡
```bash
# OCR support
pip install pytesseract Pillow pdf2image

# Advanced NLP
pip install spacy transformers

# Everything
pip install -r requirements.txt
```

## 🔗 Quick Links

- API Key: https://makersuite.google.com/app/apikey
- Tesseract: https://github.com/UB-Mannheim/tesseract/wiki
- Docs: `/docs` folder
- Examples: `examples.py`

## ⚡ One-Liner Install & Run

```bash
pip install -r requirements-minimal.txt && copy .env.example .env && streamlit run streamlit_app/app.py
```

(Don't forget to add your API key to `.env` first!)

## 🎉 Success Checklist

- [ ] Python 3.10+ installed
- [ ] Dependencies installed
- [ ] `.env` file created
- [ ] API key added
- [ ] `test-install.py` passes
- [ ] App runs successfully

## 📞 Get Help

- Run: `python test-install.py`
- Read: `INSTALL_SUMMARY.md`
- Check: `docs/QUICKSTART.md`
- Open: GitHub issue

---

**Ready?** → `pip install -r requirements-minimal.txt` → Add API key → `streamlit run streamlit_app/app.py` → Done! 🚀
