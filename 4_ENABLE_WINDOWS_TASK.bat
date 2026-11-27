@echo off
cd /d "%~dp0"
echo ========================================================
echo       Registering Windows Scheduled Task (Every 3 Hours)
echo ========================================================
echo.

set TASK_NAME=NaukriHourlyUpdater
set VBS_PATH=%~dp0run_silent.vbs

echo Creating scheduled task '%TASK_NAME%' running every 3 hours...
schtasks /create /tn "%TASK_NAME%" /tr "wscript.exe \"%VBS_PATH%\"" /sc HOURLY /mo 3 /f

if %ERRORLEVEL% EQU 0 (
    echo.
    echo [SUCCESS] Task '%TASK_NAME%' registered successfully!
    echo It will run silently in the background every 3 hours.
    echo Check 'updater.log' at any time to verify updates.
) else (
    echo.
    echo [ERROR] Failed to register task. If prompted for admin rights,
    echo right-click this .bat file and select 'Run as administrator'.
)

echo.
pause
