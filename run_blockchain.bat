@echo off
title Educational Certificate Blockchain System

:: Check if Python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.7+ and try again
    pause
    exit /b 1
)

:: Navigate to the script directory
cd /d "%~dp0"

:: Check if virtual environment exists
if exist "blockchainvenv\Scripts\python.exe" (
    echo Using virtual environment...
    blockchainvenv\Scripts\python.exe main.py
) else (
    echo Using system Python...
    python main.py
)

pause
