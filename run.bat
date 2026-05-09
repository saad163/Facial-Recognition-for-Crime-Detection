@echo off
setlocal
cd /d "%~dp0"
if not exist "venv" (
    echo [ERROR] Virtual environment 'venv' not found.
    echo Please run the setup first.
    pause
    exit /b
)
echo Starting Facial Recognition System...
.\venv\Scripts\python home.py
if %errorlevel% neq 0 (
    echo [ERROR] Application crashed. Check the console above for details.
    pause
)
pause
