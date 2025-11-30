# ⚡ Fast Installation Guide

## Quick Install (2 minutes)

### Option 1: Windows Batch Script
```bash
quick-install.bat
```

### Option 2: Manual Commands
```bash
# 1. Create directories
mkdir data\chroma data\uploads logs

# 2. Install minimal dependencies (FAST!)
pip install -r requirements-minimal.txt

# 3. Copy environment file
copy .env.example .env

# 4. Edit .env and add your Google API key
# GOOGLE_API_KEY=your_key_here
```

### Option 3: Python Script with Choice
```bash
python install.py
# Choose option 1 for fast install
```

## What's Included in Minimal Install?

✅ **Core Features** (All working):
- Google Gemini AI integration
- Document processing (PDF text extraction)
- Semantic search (ChromaDB)
- All 8 agents
- Legal reasoning (IRAC)
- Role-based explanations
- Memory graph
- Streamlit web UI
- Workflows

❌ **Not Included** (Optional):
- OCR for scanned PDFs (install separately if needed)
- Advanced NLP models (spacy, transformers)
- Additional visualization tools

## Install Optional Features Later

### For OCR Support (Scanned PDFs):
```bash
pip install pytesseract Pillow pdf2image
```

### For Advanced NLP:
```bash
pip install spacy transformers
```

### For Full Features:
```bash
pip install -r requirements.txt
```

## Quick Start After Install

```bash
# 1. Add API key to .env
echo GOOGLE_API_KEY=your_key_here > .env

# 2. Run the app
streamlit run streamlit_app/app.py
```

## Troubleshooting

### Still too slow?
Try installing packages one by one:
```bash
pip install python-dotenv pydantic google-generativeai
pip install chromadb streamlit
pip install PyPDF2 pdfplumber networkx
pip install requests tenacity loguru pytest
```

### Need even faster?
Skip ChromaDB initially (it's the slowest):
```bash
pip install python-dotenv pydantic google-generativeai streamlit PyPDF2 networkx loguru
```
Note: Vector search won't work without ChromaDB, but you can still test other features.

## Estimated Install Times

| Option | Time | Features |
|--------|------|----------|
| Minimal | ~2 min | Core features (90% functionality) |
| Full | ~10 min | All features including OCR, NLP |
| ChromaDB only | ~5 min | Just the vector database |

## What Takes the Longest?

1. **ChromaDB** (~5 min) - Vector database with dependencies
2. **Transformers** (~3 min) - Large NLP models
3. **spaCy** (~2 min) - NLP library
4. **Everything else** (~2 min) - Fast installs

## Recommendation

✅ **Start with minimal install** - Get up and running in 2 minutes
✅ **Test the system** - Make sure everything works
✅ **Add features later** - Install OCR/NLP only if you need them

---

**Ready?** Run `pip install -r requirements-minimal.txt` and you'll be done in 2 minutes!
