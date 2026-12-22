@echo off
title Running Fraud Detection Ecosystem via Streamlit
cd /d "%~dp0"
echo ========================================================
echo   Launching Fraud Detection Ecosystem via Streamlit...
echo   Opening in your default browser at http://localhost:8501
echo ========================================================
python -m streamlit run unified_app.py
pause
