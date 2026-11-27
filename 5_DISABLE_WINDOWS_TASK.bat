@echo off
echo ========================================================
echo       Removing Windows Scheduled Task
echo ========================================================
echo.

set TASK_NAME=NaukriHourlyUpdater

schtasks /delete /tn "%TASK_NAME%" /f

if %ERRORLEVEL% EQU 0 (
    echo.
    echo [SUCCESS] Task '%TASK_NAME%' has been removed.
) else (
    echo.
    echo [INFO] Task was not found or already deleted.
)

echo.
pause
