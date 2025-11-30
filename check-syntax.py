"""Check syntax of all Python files"""

import ast
import sys
from pathlib import Path

def check_file_syntax(file_path):
    """Check syntax of a single Python file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            source = f.read()
        
        # Try to parse the AST
        ast.parse(source, filename=str(file_path))
        return True, None
    except SyntaxError as e:
        return False, f"Syntax error: {e}"
    except Exception as e:
        return False, f"Error: {e}"

def main():
    """Check syntax of all Python files"""
    print("🔍 Checking Python file syntax...\n")
    
    # Key files to check
    key_files = [
        "agents/reasoning_analysis_agent.py",
        "agents/__init__.py",
        "agents/base_agent.py",
        "services/gemini_client.py",
        "configs/__init__.py",
        "orchestrator/orchestrator.py",
    ]
    
    all_good = True
    
    for file_path in key_files:
        path = Path(file_path)
        if path.exists():
            is_valid, error = check_file_syntax(path)
            if is_valid:
                print(f"✅ {file_path}")
            else:
                print(f"❌ {file_path}: {error}")
                all_good = False
        else:
            print(f"⚠️  {file_path}: File not found")
            all_good = False
    
    print("\n" + "="*50)
    if all_good:
        print("🎉 All files have valid syntax!")
    else:
        print("❌ Some files have syntax errors")
    
    return all_good

if __name__ == "__main__":
    main()