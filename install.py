"""Installation and setup script for LawMind AI 2.0"""

import os
import sys
from pathlib import Path
import subprocess


def print_header(text):
    """Print formatted header"""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60 + "\n")


def check_python_version():
    """Check Python version"""
    print("Checking Python version...")
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 10):
        print("❌ Python 3.10+ required")
        print(f"   Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro}")
    return True


def create_directories():
    """Create necessary directories"""
    print("\nCreating directories...")
    directories = [
        "data/chroma",
        "data/uploads",
        "data/memory_embeddings",
        "logs"
    ]
    
    for directory in directories:
        path = Path(directory)
        path.mkdir(parents=True, exist_ok=True)
        print(f"✅ Created: {directory}")


def create_env_file():
    """Create .env file if it doesn't exist"""
    print("\nSetting up environment file...")
    env_file = Path(".env")
    
    if env_file.exists():
        print("⚠️  .env file already exists, skipping...")
        return
    
    example_file = Path(".env.example")
    if example_file.exists():
        import shutil
        shutil.copy(example_file, env_file)
        print("✅ Created .env from .env.example")
        print("\n⚠️  IMPORTANT: Edit .env and add your GOOGLE_API_KEY")
    else:
        print("❌ .env.example not found")


def install_dependencies():
    """Install Python dependencies"""
    print("\nChoose installation type:")
    print("1. Core (Super Fast - ~1 minute, basic features)")
    print("2. Minimal (Fast - ~3 minutes, includes image processing)")
    print("3. Full (Slow - ~10 minutes, all features including OCR, NLP)")
    
    choice = input("\nEnter choice (1, 2, or 3) [default: 2]: ").strip() or "2"
    
    if choice == "1":
        requirements_file = "requirements-core.txt"
        print("\n📦 Installing core dependencies...")
        print("⚡ This will be super fast (~1 minute)")
        note = "Core install - no image processing. Add later if needed."
    elif choice == "2":
        requirements_file = "requirements-minimal.txt"
        print("\n📦 Installing minimal dependencies...")
        print("⚡ This will be fast (~3 minutes)")
        note = "Minimal install with image processing. OCR available separately."
    else:
        requirements_file = "requirements.txt"
        print("\n📦 Installing full dependencies...")
        print("⏳ This may take 10+ minutes...")
        note = "Full install with all features."
    
    print("\nInstalling...\n")
    
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", requirements_file
        ])
        print("\n✅ Dependencies installed successfully")
        print(f"\n💡 Note: {note}")
        
        if choice in ["1", "2"]:
            print("   For OCR support, install: pip install pytesseract")
            print("   For advanced NLP, install: pip install spacy transformers")
        
        return True
    except subprocess.CalledProcessError:
        print("\n❌ Failed to install dependencies")
        print(f"   Try manually: pip install -r {requirements_file}")
        return False


def check_tesseract():
    """Check if Tesseract OCR is installed"""
    print("\nChecking Tesseract OCR...")
    try:
        result = subprocess.run(
            ["tesseract", "--version"],
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            print("✅ Tesseract OCR is installed")
            return True
    except FileNotFoundError:
        pass
    
    print("⚠️  Tesseract OCR not found (optional for scanned PDFs)")
    print("   Install from: https://github.com/UB-Mannheim/tesseract/wiki")
    return False


def verify_installation():
    """Verify installation"""
    print("\nVerifying installation...")
    
    try:
        # Try importing key modules
        import google.generativeai
        print("✅ Google Generative AI")
        
        import chromadb
        print("✅ ChromaDB")
        
        import streamlit
        print("✅ Streamlit")
        
        import PyPDF2
        print("✅ PyPDF2")
        
        import networkx
        print("✅ NetworkX")
        
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False


def print_next_steps():
    """Print next steps"""
    print_header("Installation Complete!")
    
    print("📝 Next Steps:\n")
    print("1. Edit .env file and add your GOOGLE_API_KEY")
    print("   Get API key from: https://makersuite.google.com/app/apikey\n")
    print("2. Run the system:")
    print("   python run.py\n")
    print("3. Or start the web interface:")
    print("   streamlit run streamlit_app/app.py\n")
    print("4. Read the documentation:")
    print("   - README.md")
    print("   - docs/QUICKSTART.md")
    print("   - docs/ARCHITECTURE.md\n")
    print("=" * 60)


def main():
    """Main installation function"""
    print_header("LawMind AI 2.0 - Installation")
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create directories
    create_directories()
    
    # Create .env file
    create_env_file()
    
    # Install dependencies
    if not install_dependencies():
        print("\n⚠️  Installation incomplete. Please install dependencies manually:")
        print("   pip install -r requirements.txt")
        sys.exit(1)
    
    # Check Tesseract
    check_tesseract()
    
    # Verify installation
    if not verify_installation():
        print("\n⚠️  Installation verification failed")
        sys.exit(1)
    
    # Print next steps
    print_next_steps()


if __name__ == "__main__":
    main()
