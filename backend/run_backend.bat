@echo off
cd /d "%~dp0"
powershell -ExecutionPolicy Bypass -Command "& .\venv\Scripts\Activate.ps1; cd backend; uvicorn main:app --reload"
pause



cd backend; uvicorn main:app --reload




@echo off
title Local LLM Studio - Backend Engine
echo 🚀 Bootstrapping Python Virtual Environment...
echo ⚙️ Initializing Uvicorn Gateway on Port 8000...
echo ------------------------------------------------------------

powershell -ExecutionPolicy Bypass -Command "& .\venv\Scripts\Activate.ps1; cd backend; uvicorn main:app --reload"

echo ------------------------------------------------------------
echo ⚠️ Server process stopped or encountered a critical exit.
pause





Now that your FastAPI backend is acting as your unified web server, you have a solid, professional setup that works exactly like a real production domain name.

Before you host the project online, you will use this address as your local domain name:

👉 :http//localhost:8000/
(or [ttp://127.0.0h.1:8000/](http://127.0.0.1:8000/))


Once you see INFO: Application startup complete., navigate back to http://localhost:8000 in your browser!

Terminal 1 → FastAPI Backend

This terminal should be running your backend.

It should look something like this:

(venv) PS C:\Users\USER\Desktop\Laptop-LLM-Project>

INFO: Uvicorn running on http://127.0.0.1:8000

Do not close this terminal.

Terminal 2 → Ollama

This terminal is used to run your AI model.

Run:

ollama run qwen2-math:1.5b

If it starts successfully, you'll see:

>>>

This means the model is loaded and ready.