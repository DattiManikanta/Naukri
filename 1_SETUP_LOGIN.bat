@echo off
cd /d "%~dp0"
echo ========================================================
echo       Naukri Profile Updater - One-Time Login Setup
echo ========================================================
echo.
py login_setup.py
if %ERRORLEVEL% NEQ 0 (
    "C:\Users\USER\AppData\Local\Programs\Python\Python313\python.exe" login_setup.py
)
echo.
pause
