#!/bin/bash

# Educational Certificate Blockchain System Launcher Script

echo "🎓 Educational Certificate Blockchain System"
echo "============================================="

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    if ! command -v python &> /dev/null; then
        echo "❌ Error: Python is not installed or not in PATH"
        echo "Please install Python 3.7+ and try again"
        exit 1
    else
        PYTHON_CMD="python"
    fi
else
    PYTHON_CMD="python3"
fi

# Get the directory where this script is located
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"
cd "$DIR"

# Check if virtual environment exists
if [ -f "blockchainvenv/bin/python" ]; then
    echo "Using virtual environment..."
    ./blockchainvenv/bin/python main.py
else
    echo "Using system Python..."
    $PYTHON_CMD main.py
fi
