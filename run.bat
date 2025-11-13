@echo off
REM Run the Data Monitoring Dashboard

echo.
echo ============================================================
echo DATA MONITORING DASHBOARD - RUNNING
echo ============================================================
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Virtual environment not found. Running setup first...
    call setup.bat
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Run the dashboard
echo Starting dashboard generation...
echo.

python main.py

echo.
echo ============================================================
echo Dashboard generation complete!
echo ============================================================
echo.
echo Check outputs\dashboard.html to view the results
echo.

pause
