@echo off
cd /d "%~dp0"
echo ========================================================
echo       Naukri Profile Updater - Test Single Update
echo ========================================================
echo.
py update_profile.py
if %ERRORLEVEL% NEQ 0 (
    "C:\Users\USER\AppData\Local\Programs\Python\Python313\python.exe" update_profile.py
)
echo.
pause
