@echo off
title PSX Intelligent Stock Analysis System
echo.
echo  Starting PSX Dashboard...
echo  Open http://localhost:8501 in your browser
echo  Press Ctrl+C to stop.
echo.
python -m streamlit run app.py
pause
