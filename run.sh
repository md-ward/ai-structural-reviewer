#!/bin/bash

# Ensure we are in the script's directory
cd "$(dirname "$0")"

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
    .venv/bin/pip install google-genai python-dotenv markdown
fi

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "Creating .env template..."
    echo "GEMINI_API_KEY=YOUR_API_KEY" > .env
fi

# Load env variables and check for placeholder key
if grep -q "YOUR_API_KEY" .env || ! grep -q "GEMINI_API_KEY=" .env; then
    echo "WARNING: Please update GEMINI_API_KEY in the .env file with your actual API key."
    exit 1
fi

# Check if input directory is empty or only has README.md
FILES_COUNT=$(find input -maxdepth 1 -type f ! -name "README.md" ! -name ".DS_Store" | wc -l | tr -d ' ')

if [ "$FILES_COUNT" -eq 0 ]; then
    echo "ERROR: No drawings or documents found in the 'input/' directory."
    echo "Please place your structural/architectural files in the 'input/' folder first."
    exit 1
fi

echo "Starting structural design review report generation..."
.venv/bin/python main.py
