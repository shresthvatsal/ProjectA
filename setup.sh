#!/bin/bash
# Setup and run script for Data Monitoring Dashboard on macOS/Linux

set -e

echo ""
echo "============================================================"
echo "DATA MONITORING DASHBOARD - SETUP (macOS/Linux)"
echo "============================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    echo "Please install Python 3.7+ from https://www.python.org"
    exit 1
fi

echo "Python found:"
python3 --version

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo ""
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "Virtual environment created"
fi

# Activate virtual environment
echo ""
echo "Activating virtual environment..."
source venv/bin/activate

# Install/upgrade pip and requirements
echo ""
echo "Installing dependencies..."
pip install --upgrade pip > /dev/null 2>&1
pip install -r requirements.txt

echo "Dependencies installed successfully"

# Create directories
echo ""
echo "Creating project directories..."
mkdir -p outputs/csv
mkdir -p outputs/graphs
mkdir -p logs
mkdir -p queries

echo "Directories created"

# Check for database
echo ""
echo "Checking for database..."
if [ -f "Chinook.db" ]; then
    echo "Database found: Chinook.db"
else
    echo "Warning: Chinook.db not found in project root"
    echo "Please ensure your database file is present"
fi

echo ""
echo "============================================================"
echo "SETUP COMPLETE"
echo "============================================================"
echo ""
echo "Ready to run the dashboard!"
echo "Run: source venv/bin/activate && python main.py"
echo ""
