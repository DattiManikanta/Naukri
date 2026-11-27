@echo off
cd /d "%~dp0"
echo ========================================================
echo       Naukri Profile - Update Expected Salary / LPA
echo ========================================================
echo.
py update_salary.py
if %ERRORLEVEL% NEQ 0 (
    "C:\Users\USER\AppData\Local\Programs\Python\Python313\python.exe" update_salary.py
)
echo.
pause
