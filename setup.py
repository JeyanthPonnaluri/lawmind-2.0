"""Setup script for LawMind AI 2.0"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text() if readme_file.exists() else ""

setup(
    name="lawmind-ai",
    version="2.0.0",
    description="Next-Generation Multi-Agent Legal Intelligence System",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="LawMind AI Team",
    author_email="contact@lawmind.ai",
    url="https://github.com/lawmind/lawmind-ai-2.0",
    packages=find_packages(exclude=["tests", "docs"]),
    python_requires=">=3.10",
    install_requires=[
        "python-dotenv>=1.0.0",
        "pydantic>=2.5.0",
        "pydantic-settings>=2.1.0",
        "google-genai>=0.3.0",
        "google-generativeai>=0.3.2",
        "chromadb>=0.4.22",
        "sentence-transformers>=2.2.2",
        "PyPDF2>=3.0.1",
        "pdfplumber>=0.10.3",
        "pytesseract>=0.3.10",
        "Pillow>=10.1.0",
        "pdf2image>=1.16.3",
        "spacy>=3.7.2",
        "transformers>=4.36.0",
        "networkx>=3.2.1",
        "neo4j>=5.15.0",
        "streamlit>=1.29.0",
        "streamlit-agraph>=0.0.45",
        "requests>=2.31.0",
        "aiohttp>=3.9.1",
        "tenacity>=8.2.3",
        "tqdm>=4.66.1",
        "python-dateutil>=2.8.2",
        "loguru>=0.7.2",
        "opentelemetry-api>=1.22.0",
        "opentelemetry-sdk>=1.22.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.3",
            "pytest-asyncio>=0.21.1",
            "pytest-cov>=4.1.0",
            "black>=23.12.1",
            "flake8>=6.1.0",
            "mypy>=1.7.1",
        ]
    },
    entry_points={
        "console_scripts": [
            "lawmind=run:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Legal Industry",
        "Intended Audience :: Developers",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    keywords="legal ai multi-agent nlp gemini law",
    project_urls={
        "Documentation": "https://github.com/lawmind/lawmind-ai-2.0/docs",
        "Source": "https://github.com/lawmind/lawmind-ai-2.0",
        "Tracker": "https://github.com/lawmind/lawmind-ai-2.0/issues",
    },
)
