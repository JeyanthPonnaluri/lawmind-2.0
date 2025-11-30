"""Clear Python cache files"""

import os
import shutil
from pathlib import Path

def clear_python_cache():
    """Clear all Python cache files"""
    print("🧹 Clearing Python cache...")
    
    # Find and remove __pycache__ directories
    cache_dirs = []
    for root, dirs, files in os.walk("."):
        if "__pycache__" in dirs:
            cache_path = Path(root) / "__pycache__"
            cache_dirs.append(cache_path)
    
    for cache_dir in cache_dirs:
        try:
            shutil.rmtree(cache_dir)
            print(f"✅ Removed {cache_dir}")
        except Exception as e:
            print(f"❌ Failed to remove {cache_dir}: {e}")
    
    # Remove .pyc files
    pyc_files = []
    for root, dirs, files in os.walk("."):
        for file in files:
            if file.endswith(".pyc"):
                pyc_path = Path(root) / file
                pyc_files.append(pyc_path)
    
    for pyc_file in pyc_files:
        try:
            pyc_file.unlink()
            print(f"✅ Removed {pyc_file}")
        except Exception as e:
            print(f"❌ Failed to remove {pyc_file}: {e}")
    
    print(f"\n🎉 Cache cleared! Removed {len(cache_dirs)} cache directories and {len(pyc_files)} .pyc files")

if __name__ == "__main__":
    clear_python_cache()