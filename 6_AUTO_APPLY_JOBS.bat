@echo off
cd /d "%~dp0"
echo ========================================================
echo       Naukri Auto Job Applicant - Suitable Roles
echo ========================================================
echo.
py auto_apply.py
if %ERRORLEVEL% NEQ 0 (
    "C:\Users\USER\AppData\Local\Programs\Python\Python313\python.exe" auto_apply.py
)
echo.
pause
