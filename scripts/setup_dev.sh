#!/bin/bash
# Development environment setup script
# 개발 환경 설정 스크립트

set -e

echo "=================================="
echo "Context-Aware Assistant"
echo "Development Setup"
echo "=================================="
echo ""

# Check Python version
echo "Checking Python version..."
python --version
if [ $? -ne 0 ]; then
    echo "Error: Python not found"
    exit 1
fi

# Create virtual environment
echo ""
echo "Creating virtual environment..."
python -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
elif [ -f "venv/Scripts/activate" ]; then
    source venv/Scripts/activate
else
    echo "Error: Could not find activation script"
    exit 1
fi

# Upgrade pip
echo ""
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo ""
echo "Installing dependencies..."
pip install -r requirements-dev.txt

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo ""
    echo "Creating .env file..."
    cp .env.example .env
    echo "✓ .env created - please edit it with your API keys"
fi

# Create data directories
echo ""
echo "Creating data directories..."
mkdir -p data/recordings
mkdir -p data/summaries
mkdir -p data/vectors
mkdir -p logs

# Install pre-commit hooks
echo ""
echo "Installing pre-commit hooks..."
pre-commit install

echo ""
echo "=================================="
echo "✓ Setup complete!"
echo "=================================="
echo ""
echo "Next steps:"
echo "1. Edit .env with your API keys"
echo "2. Run tests: pytest"
echo "3. Start assistant: python -m assistant"
echo ""
