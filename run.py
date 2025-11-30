"""Main entry point for LawMind AI 2.0"""

import sys
from pathlib import Path
from loguru import logger
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Setup logging
log_path = Path("logs")
log_path.mkdir(exist_ok=True)

logger.add(
    "logs/lawmind.log",
    rotation="500 MB",
    retention="10 days",
    level="INFO"
)

from orchestrator import LawMindOrchestrator


def main():
    """Main function"""
    logger.info("Starting LawMind AI 2.0...")
    
    # Initialize orchestrator
    orchestrator = LawMindOrchestrator()
    
    # Example usage
    print("\n⚖️  LawMind AI 2.0 - Legal Intelligence System\n")
    print("=" * 60)
    
    # Example 1: Process a document
    print("\n📄 Example 1: Process Document")
    print("-" * 60)
    # result = orchestrator.process_document("path/to/document.pdf")
    # print(result)
    
    # Example 2: Query the system
    print("\n💬 Example 2: Query System")
    print("-" * 60)
    result = orchestrator.query(
        query="What is Section 420 IPC?",
        role="student"
    )
    print(f"Status: {result['status']}")
    if result['status'] == 'success':
        print(f"\nExplanation:\n{result['explanation'][:500]}...")
    
    # Example 3: Get metrics
    print("\n📊 Example 3: System Metrics")
    print("-" * 60)
    metrics = orchestrator.get_metrics()
    print(metrics)
    
    print("\n" + "=" * 60)
    print("\n✅ LawMind AI 2.0 is ready!")
    print("\nTo start the web interface, run:")
    print("  streamlit run streamlit_app/app.py")
    print("\n")


if __name__ == "__main__":
    main()
