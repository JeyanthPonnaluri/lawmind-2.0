"""Simple startup script with error handling"""

import sys
import os
from pathlib import Path

def check_env_file():
    """Check and fix .env file"""
    env_file = Path(".env")
    
    if not env_file.exists():
        print("⚠️  .env file not found. Creating from template...")
        example_file = Path(".env.example")
        if example_file.exists():
            import shutil
            shutil.copy(example_file, env_file)
            print("✅ Created .env file")
        else:
            # Create minimal .env
            with open(".env", "w") as f:
                f.write("GOOGLE_API_KEY=your_key_here\n")
            print("✅ Created minimal .env file")
    
    # Check for API key
    with open(".env", "r") as f:
        content = f.read()
        if "your_key_here" in content or not any("GOOGLE_API_KEY=" in line and len(line.split("=")[1].strip()) > 10 for line in content.split("\n")):
            print("⚠️  Please add your Google API key to .env file")
            print("   Get it from: https://makersuite.google.com/app/apikey")
            return False
    
    return True

def main():
    """Main startup function"""
    print("🚀 Starting LawMind AI 2.0...")
    
    # Check environment
    if not check_env_file():
        print("\n❌ Setup incomplete. Please add your API key to .env file.")
        return
    
    # Try to import and start
    try:
        print("📦 Loading modules...")
        from streamlit.web import cli as stcli
        import streamlit as st
        
        print("✅ Starting Streamlit app...")
        sys.argv = ["streamlit", "run", "streamlit_app/app.py"]
        stcli.main()
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("\nTry installing dependencies:")
        print("  pip install -r requirements-minimal.txt")
        
    except Exception as e:
        print(f"❌ Startup error: {e}")
        print("\nTry running manually:")
        print("  streamlit run streamlit_app/app.py")

if __name__ == "__main__":
    main()