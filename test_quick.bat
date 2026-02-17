@echo off
REM Quick Test - Bronze Tier Functionality
REM Tests the complete workflow in one command

echo ============================================================
echo  🧪 Bronze Tier - Quick Test
echo ============================================================
echo.

cd /d "e:\hackton 0\New folder\AI_Employee_Vault\scripts"

echo [1/1] Running automated test suite...
echo.

python test_bronze_tier.py

echo.
echo ============================================================
echo  Test Complete!
echo ============================================================
echo.
echo Check the output above for test results.
echo.
pause
