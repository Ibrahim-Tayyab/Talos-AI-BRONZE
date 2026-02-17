@echo off
REM Start All AI Employee Watchers
REM Run this script to start all background watchers

echo ============================================================
echo  Starting AI Employee Watchers
echo ============================================================
echo.

cd /d "e:\hackton 0\New folder\AI_Employee_Vault\scripts"

echo [1/3] Starting Gmail Watcher...
start "Gmail Watcher" cmd /k "python gmail_watcher.py"
timeout /t 2 /nobreak >nul

echo [2/3] Starting File System Watcher...
start "File Watcher" cmd /k "python filesystem_watcher.py"
timeout /t 2 /nobreak >nul

echo [3/3] Starting Orchestrator...
start "Orchestrator" cmd /k "python orchestrator.py"
timeout /t 2 /nobreak >nul

echo.
echo ============================================================
echo  All watchers started successfully!
echo ============================================================
echo.
echo Check the opened windows for logs
echo Press Ctrl+C in each window to stop individual watchers
echo.
pause
