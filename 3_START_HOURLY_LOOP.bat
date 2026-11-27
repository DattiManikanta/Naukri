@echo off
cd /d "%~dp0"
echo ========================================================
echo       Naukri Profile Updater - Continuous Hourly Loop
echo ========================================================
echo.
py run_hourly.py
if %ERRORLEVEL% NEQ 0 (
    "C:\Users\USER\AppData\Local\Programs\Python\Python313\python.exe" run_hourly.py
)
echo.
pause
