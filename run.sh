#!/bin/bash
# Run the Data Monitoring Dashboard

echo ""
echo "============================================================"
echo "DATA MONITORING DASHBOARD - RUNNING"
echo "============================================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Virtual environment not found. Running setup first..."
    bash setup.sh
fi

# Activate virtual environment
source venv/bin/activate

# Run the dashboard
echo "Starting dashboard generation..."
echo ""

python main.py

echo ""
echo "============================================================"
echo "Dashboard generation complete!"
echo "============================================================"
echo ""
echo "Check outputs/dashboard.html to view the results"
echo ""
