"""Quick test to verify LawMind AI installation"""

import sys

def test_imports():
    """Test if all essential imports work"""
    print("Testing imports...\n")
    
    tests = []
    
    # Test 1: Core dependencies
    try:
        import dotenv
        print("✅ python-dotenv")
        tests.append(True)
    except ImportError:
        print("❌ python-dotenv - Run: pip install python-dotenv")
        tests.append(False)
    
    # Test 2: Pydantic
    try:
        import pydantic
        print("✅ pydantic")
        tests.append(True)
    except ImportError:
        print("❌ pydantic - Run: pip install pydantic")
        tests.append(False)
    
    # Test 3: Google Generative AI
    try:
        import google.generativeai
        print("✅ google-generativeai")
        tests.append(True)
    except ImportError:
        print("❌ google-generativeai - Run: pip install google-generativeai")
        tests.append(False)
    
    # Test 4: ChromaDB
    try:
        import chromadb
        print("✅ chromadb")
        tests.append(True)
    except ImportError:
        print("❌ chromadb - Run: pip install chromadb")
        tests.append(False)
    
    # Test 5: PDF Processing
    try:
        import PyPDF2
        print("✅ PyPDF2")
        tests.append(True)
    except ImportError:
        print("❌ PyPDF2 - Run: pip install PyPDF2")
        tests.append(False)
    
    # Test 6: NetworkX
    try:
        import networkx
        print("✅ networkx")
        tests.append(True)
    except ImportError:
        print("❌ networkx - Run: pip install networkx")
        tests.append(False)
    
    # Test 7: Streamlit
    try:
        import streamlit
        print("✅ streamlit")
        tests.append(True)
    except ImportError:
        print("❌ streamlit - Run: pip install streamlit")
        tests.append(False)
    
    # Test 8: Loguru
    try:
        import loguru
        print("✅ loguru")
        tests.append(True)
    except ImportError:
        print("❌ loguru - Run: pip install loguru")
        tests.append(False)
    
    # Test 9: YAML
    try:
        import yaml
        print("✅ pyyaml")
        tests.append(True)
    except ImportError:
        print("❌ pyyaml - Run: pip install pyyaml")
        tests.append(False)
    
    # Optional tests
    print("\n--- Optional Dependencies ---")
    
    try:
        import pdf2image
        print("✅ pdf2image (Image extraction available)")
    except ImportError:
        print("⚠️  pdf2image not installed (Image extraction won't work)")
        print("   Install with: pip install pdf2image Pillow")
    
    try:
        import pytesseract
        print("✅ pytesseract (OCR available)")
    except ImportError:
        print("⚠️  pytesseract not installed (OCR won't work)")
        print("   Install with: pip install pytesseract")
    
    try:
        import spacy
        print("✅ spacy (Advanced NLP available)")
    except ImportError:
        print("⚠️  spacy not installed (Advanced NLP not available)")
        print("   Install with: pip install spacy")
    
    return all(tests)


def test_directories():
    """Test if directories exist"""
    print("\n\nTesting directories...\n")
    
    from pathlib import Path
    
    dirs = ["data/chroma", "data/uploads", "logs"]
    all_exist = True
    
    for dir_path in dirs:
        if Path(dir_path).exists():
            print(f"✅ {dir_path}")
        else:
            print(f"❌ {dir_path} - Creating...")
            Path(dir_path).mkdir(parents=True, exist_ok=True)
            all_exist = False
    
    return all_exist


def test_env_file():
    """Test if .env file exists"""
    print("\n\nTesting configuration...\n")
    
    from pathlib import Path
    
    if Path(".env").exists():
        print("✅ .env file exists")
        
        # Check if API key is set
        with open(".env", "r") as f:
            content = f.read()
            if "GOOGLE_API_KEY=" in content and "your_" not in content:
                print("✅ GOOGLE_API_KEY appears to be set")
                return True
            else:
                print("⚠️  GOOGLE_API_KEY not set in .env")
                print("   Add your API key: GOOGLE_API_KEY=your_key_here")
                return False
    else:
        print("❌ .env file not found")
        print("   Copy .env.example to .env and add your API key")
        return False


def main():
    """Run all tests"""
    print("="*60)
    print("  LawMind AI 2.0 - Installation Test")
    print("="*60 + "\n")
    
    # Test imports
    imports_ok = test_imports()
    
    # Test directories
    dirs_ok = test_directories()
    
    # Test env file
    env_ok = test_env_file()
    
    # Summary
    print("\n" + "="*60)
    print("  Test Summary")
    print("="*60 + "\n")
    
    if imports_ok:
        print("✅ All essential dependencies installed")
    else:
        print("❌ Some dependencies missing")
        print("   Run: pip install -r requirements-minimal.txt")
    
    if dirs_ok:
        print("✅ All directories exist")
    else:
        print("✅ Directories created")
    
    if env_ok:
        print("✅ Configuration ready")
    else:
        print("⚠️  Configuration needs attention")
    
    print("\n" + "="*60)
    
    if imports_ok and env_ok:
        print("\n🎉 Installation successful!")
        print("\nNext steps:")
        print("  1. Run: streamlit run streamlit_app/app.py")
        print("  2. Or: python run.py")
        print("  3. Or: python examples.py")
    else:
        print("\n⚠️  Installation incomplete")
        print("\nFix the issues above and run this test again:")
        print("  python test-install.py")
    
    print("\n" + "="*60 + "\n")


if __name__ == "__main__":
    main()
