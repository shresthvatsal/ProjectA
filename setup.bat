@echo off
REM Setup and run script for Data Monitoring Dashboard on Windows

setlocal enabledelayedexpansion

echo.
echo ============================================================
echo DATA MONITORING DASHBOARD - WINDOWS SETUP
echo ============================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.7+ from https://www.python.org
    pause
    exit /b 1
)

echo Python found: 
python --version

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo.
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo Error: Failed to create virtual environment
        pause
        exit /b 1
    )
    echo Virtual environment created
)

REM Activate virtual environment
echo.
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install/upgrade pip and requirements
echo.
echo Installing dependencies...
pip install --upgrade pip >nul 2>&1
pip install -r requirements.txt

if errorlevel 1 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)

echo Dependencies installed successfully

REM Create directories
echo.
echo Creating project directories...
if not exist "outputs\csv" mkdir "outputs\csv"
if not exist "outputs\graphs" mkdir "outputs\graphs"
if not exist "logs" mkdir "logs"
if not exist "queries" mkdir "queries"

echo Directories created

REM Check for database
echo.
echo Checking for database...
if exist "Chinook.db" (
    echo Database found: Chinook.db
) else (
    echo Warning: Chinook.db not found in project root
    echo Please ensure your database file is present
)

echo.
echo ============================================================
echo SETUP COMPLETE
echo ============================================================
echo.
echo Ready to run the dashboard!
echo.
pause
