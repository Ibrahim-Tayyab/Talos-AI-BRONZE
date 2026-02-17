@echo off
REM Test File Watcher - Quick Demo
echo ============================================================
echo  File Watcher Test
echo ============================================================
echo.
echo Starting file watcher...
echo Drop a file in Inbox folder to test!
echo Press Ctrl+C to stop
echo.
echo ============================================================
echo.

cd /d "e:\hackton 0\New folder\AI_Employee_Vault\scripts"
python filesystem_watcher.py

pause
