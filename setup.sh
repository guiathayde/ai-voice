#!/bin/bash

# Create virtual environment
python3 -m venv .venv

# Activate virtual environment
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

echo "Setup complete. Virtual environment created in .venv and dependencies installed."
echo "To activate the environment, run: source .venv/bin/activate"