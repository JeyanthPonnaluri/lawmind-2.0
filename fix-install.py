"""Quick fix for missing dependencies and configuration issues"""

import subprocess
import sys
from pathlib import Path

def fix_env_file():
    """Fix .env file issues"""
    print("🔧 Fixing .env file...")
    
    env_file = Path(".env")
    if env_file.exists():
        # Read and clean .env file
        with open(env_file, "r") as f:
            content = f.read()
        
        # Remove corrupted lines
        lines = content.split("\n")
        clean_lines = []
        for line in lines:
            if line.strip() and not line.startswith("streamlit run"):
                clean_lines.append(line)
        
        # Write clean content
        with open(env_file, "w") as f:
            f.write("\n".join(clean_lines))
        
        print("✅ .env file cleaned")
    else:
        # Create from example
        example_file = Path(".env.example")
        if example_file.exists():
            import shutil
            shutil.copy(example_file, env_file)
            print("✅ Created .env from example")

def install_missing():
    """Install commonly missing packages"""
    print("🔧 Installing missing dependencies...")
    
    missing_packages = [
        "pyyaml",
        "pdf2image", 
        "Pillow"
    ]
    
    for package in missing_packages:
        try:
            print(f"Installing {package}...")
            subprocess.check_call([
                sys.executable, "-m", "pip", "install", package
            ])
            print(f"✅ {package} installed")
        except subprocess.CalledProcessError:
            print(f"❌ Failed to install {package}")

def test_config():
    """Test configuration loading"""
    print("🔧 Testing configuration...")
    try:
        from configs import settings
        print("✅ Configuration loads successfully")
        return True
    except Exception as e:
        print(f"❌ Configuration error: {e}")
        return False

def clear_cache():
    """Clear Python cache"""
    print("🧹 Clearing Python cache...")
    import shutil
    from pathlib import Path
    
    # Remove __pycache__ directories
    for cache_dir in Path(".").rglob("__pycache__"):
        try:
            shutil.rmtree(cache_dir)
            print(f"✅ Removed {cache_dir}")
        except:
            pass
    
    # Remove .pyc files
    for pyc_file in Path(".").rglob("*.pyc"):
        try:
            pyc_file.unlink()
        except:
            pass

def test_imports():
    """Test agent imports"""
    print("🔧 Testing imports...")
    try:
        from agents.reasoning_analysis_agent import ReasoningAnalysisAgent
        print("✅ ReasoningAnalysisAgent imports successfully")
        return True
    except Exception as e:
        print(f"❌ Import error: {e}")
        return False

def main():
    """Run all fixes"""
    print("🚨 LawMind AI 2.0 - Emergency Fix")
    print("=" * 40)
    
    # Fix .env file
    fix_env_file()
    
    # Install missing packages
    install_missing()
    
    # Clear Python cache
    clear_cache()
    
    # Test configuration
    config_ok = test_config()
    
    # Test imports
    imports_ok = test_imports()
    
    print("\n" + "=" * 40)
    if config_ok and imports_ok:
        print("🎉 All fixes applied successfully!")
        print("\nTry running:")
        print("  python start.py")
        print("  OR")
        print("  streamlit run streamlit_app/app.py")
    else:
        print("⚠️  Some issues remain.")
        if not config_ok:
            print("- Check your .env file and API key")
        if not imports_ok:
            print("- Run: python test-imports.py for detailed import testing")
            print("- Try: python clear-cache.py to clear Python cache")

if __name__ == "__main__":
    main()