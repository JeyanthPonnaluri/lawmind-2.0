# 🚨 Emergency Fix - Missing Dependencies

## Quick Fix (30 seconds)

If you're getting import errors, run this:

```bash
pip install pyyaml pdf2image Pillow
```

## Or use the fix script:

```bash
python fix-install.py
```

## Or install minimal requirements:

```bash
pip install -r requirements-minimal.txt
```

## Then test:

```bash
python test-install.py
```

## If still having issues:

Try the super minimal core install:

```bash
pip install -r requirements-core.txt
```

This installs only the absolute essentials (no image processing).

## Then run:

```bash
streamlit run streamlit_app/app.py
```

---

**The system will work without image processing - you can add it later!**