@echo off
title SDAD - Simple Data Audit Dashboard

cd /d "%~dp0"

echo Starting SDAD...
echo.

streamlit run main.py --server.address=127.0.0.1 --server.port=8501

echo.
echo SDAD has closed.
pause