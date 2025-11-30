# 🚀 Installation Summary - Choose Your Speed

## ⚡ Fast Install (2 minutes) - RECOMMENDED

Perfect for getting started quickly with all core features.

```bash
# 1. Install minimal dependencies (FAST!)
pip install -r requirements-minimal.txt

# 2. Create directories
mkdir data\chroma data\uploads logs

# 3. Setup environment
copy .env.example .env
# Edit .env and add: GOOGLE_API_KEY=your_key_here

# 4. Test installation
python test-install.py

# 5. Run the app
streamlit run streamlit_app/app.py
```

**What you get:**
- ✅ All 8 agents working
- ✅ Document processing (PDF text)
- ✅ Semantic search
- ✅ Legal reasoning (IRAC)
- ✅ Role-based explanations
- ✅ Memory graph
- ✅ Web UI
- ✅ All workflows

**What's not included:**
- ❌ OCR for scanned PDFs (install later if needed)
- ❌ Advanced NLP models (optional)

---

## 🐢 Full Install (10+ minutes)

Includes everything, including optional features.

```bash
# 1. Run interactive installer
python install.py
# Choose option 2 for full install

# OR install directly
pip install -r requirements.txt
```

**What you get:**
- ✅ Everything from fast install
- ✅ OCR for scanned PDFs
- ✅ Advanced NLP models
- ✅ All optional features

---

## 🎯 Comparison

| Feature | Fast Install | Full Install |
|---------|-------------|--------------|
| **Time** | ~2 minutes | ~10 minutes |
| **Size** | ~500 MB | ~2 GB |
| **Core Features** | ✅ Yes | ✅ Yes |
| **PDF Text** | ✅ Yes | ✅ Yes |
| **OCR (Scanned)** | ❌ No | ✅ Yes |
| **Advanced NLP** | ❌ No | ✅ Yes |
| **Web UI** | ✅ Yes | ✅ Yes |
| **All Agents** | ✅ Yes | ✅ Yes |

---

## 💡 Recommendation

**Start with Fast Install:**
1. Get up and running in 2 minutes
2. Test all core features
3. See if you need OCR/NLP
4. Install optional features later if needed

**Upgrade Later:**
```bash
# Add OCR support
pip install pytesseract Pillow pdf2image

# Add advanced NLP
pip install spacy transformers

# Or install everything
pip install -r requirements.txt
```

---

## 🔧 Installation Options

### Option 1: Windows Quick Install (Easiest)
```bash
quick-install.bat
```

### Option 2: Python Script (Interactive)
```bash
python install.py
```

### Option 3: Manual (Most Control)
```bash
pip install -r requirements-minimal.txt
mkdir data\chroma data\uploads logs
copy .env.example .env
```

### Option 4: Docker (Isolated)
```bash
docker build -t lawmind-ai:2.0 .
docker run -p 8501:8501 -e GOOGLE_API_KEY=your_key lawmind-ai:2.0
```

---

## ✅ Verify Installation

```bash
python test-install.py
```

This will check:
- ✅ All dependencies installed
- ✅ Directories created
- ✅ Configuration ready
- ✅ API key set

---

## 🚀 After Installation

```bash
# Start web interface
streamlit run streamlit_app/app.py

# Or run CLI
python run.py

# Or try examples
python examples.py
```

---

## 📦 What Gets Installed

### Minimal Install (Fast)
- python-dotenv (config)
- pydantic (validation)
- google-generativeai (AI)
- chromadb (vector DB)
- PyPDF2 (PDF processing)
- pdfplumber (PDF tables)
- networkx (graphs)
- streamlit (web UI)
- loguru (logging)
- requests, tenacity, tqdm (utilities)

### Full Install (Slow)
- Everything above PLUS:
- pytesseract, Pillow, pdf2image (OCR)
- spacy, transformers (NLP)
- sentence-transformers (embeddings)
- Additional tools and libraries

---

## 🆘 Troubleshooting

### Installation too slow?
- Use fast install: `pip install -r requirements-minimal.txt`
- Install packages one by one
- Skip ChromaDB initially (install later)

### Import errors?
- Run: `python test-install.py`
- Install missing packages individually
- Check Python version (3.10+ required)

### Still having issues?
- Check [FAST_INSTALL.md](FAST_INSTALL.md)
- Read [docs/QUICKSTART.md](docs/QUICKSTART.md)
- Open a GitHub issue

---

## 📊 Installation Time Breakdown

**Fast Install (~2 minutes):**
- Core packages: 30 seconds
- ChromaDB: 60 seconds
- Streamlit: 20 seconds
- Other packages: 10 seconds

**Full Install (~10 minutes):**
- Fast install: 2 minutes
- ChromaDB extras: 3 minutes
- Transformers: 3 minutes
- spaCy: 2 minutes

---

## 🎉 Ready to Start?

**Fastest way:**
```bash
pip install -r requirements-minimal.txt && python test-install.py
```

**Then:**
```bash
streamlit run streamlit_app/app.py
```

**Done!** 🚀

---

**Questions?** Check [START_HERE.md](START_HERE.md) or [FAST_INSTALL.md](FAST_INSTALL.md)
