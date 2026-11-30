@echo off
title First Project - Flash Flood Risk Assessment (Port 8080)
cd /d "%~dp0"
echo =======================================================
echo Starting Flash-Flood Risk Assessment on Port 8080...
echo URL: http://127.0.0.1:8080
echo =======================================================
python run_server.py
pause
