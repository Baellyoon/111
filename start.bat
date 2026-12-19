@echo off
cd /d "%~dp0"
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found.
    echo Please install Python 3.8+ and check "Add Python to PATH" during install.
    pause
    exit /b 1
)
echo ================================================
echo   Campus QA Assistant  (zero-dependency)
echo ================================================
echo Starting server ...
echo Browser will open http://127.0.0.1:5000
echo Close this window to stop the server.
echo.
python server.py
pause
