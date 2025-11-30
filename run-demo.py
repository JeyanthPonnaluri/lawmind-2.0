"""Run LawMind AI in demo mode"""

import subprocess
import sys
from pathlib import Path

def main():
    """Run demo mode"""
    print("🚀 Starting LawMind AI 2.0 - Demo Mode")
    print("=" * 50)
    print("This mode works without API limits!")
    print("Features available:")
    print("✅ Document processing")
    print("✅ Entity extraction") 
    print("✅ Role-based responses")
    print("✅ Core system architecture")
    print("=" * 50)
    
    try:
        # Run streamlit with demo mode
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "demo-mode.py",
            "--server.address", "0.0.0.0",
            "--server.port", "8502"
        ])
    except KeyboardInterrupt:
        print("\n👋 Demo mode stopped")
    except Exception as e:
        print(f"❌ Error starting demo mode: {e}")
        print("\nTry running manually:")
        print("  streamlit run demo-mode.py --server.port 8502")

if __name__ == "__main__":
    main()