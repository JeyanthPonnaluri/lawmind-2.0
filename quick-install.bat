@echo off
echo ========================================
echo LawMind AI 2.0 - Quick Install
echo ========================================
echo.

echo Creating directories...
mkdir data\chroma 2>nul
mkdir data\uploads 2>nul
mkdir logs 2>nul
echo Done!
echo.

echo Installing minimal dependencies...
echo This will take about 2 minutes...
echo.
pip install -r requirements-minimal.txt

echo.
echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Copy .env.example to .env
echo 2. Add your GOOGLE_API_KEY to .env
echo 3. Run: streamlit run streamlit_app/app.py
echo.
pause
