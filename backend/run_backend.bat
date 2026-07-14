@echo off
cd /d "%~dp0"
powershell -ExecutionPolicy Bypass -Command "& .\venv\Scripts\Activate.ps1; cd backend; uvicorn main:app --reload"
pause

