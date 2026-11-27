@echo off
cd /d "%~dp0"
echo ========================================================
echo       Naukri Profile - Update Key Skills
echo ========================================================
echo.
py update_skills.py
if %ERRORLEVEL% NEQ 0 (
    "C:\Users\USER\AppData\Local\Programs\Python\Python313\python.exe" update_skills.py
)
echo.
pause
