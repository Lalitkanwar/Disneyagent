@echo off
title Disney Chatbot Platform Launcher
echo ==============================================
echo  Disney AI Character Chatbot Platform Launcher
echo ==============================================
echo.

echo [1/3] Starting FastAPI Backend on port 8000...
start "FastAPI Backend" cmd /k "cd /d c:\Users\HP\OneDrive\Desktop\newagent\backend && python main.py"

echo [2/3] Starting React Frontend on port 5173...
start "React Frontend" cmd /k "cd /d c:\Users\HP\OneDrive\Desktop\newagent\client && npm run dev"

echo [3/3] Waiting for servers to initialize...
timeout /t 4 /nobreak >nul

echo Launching your browser to the Vault of Legends...
start http://localhost:5173/

echo.
echo ==============================================
echo  Both servers started successfully!
echo  You can close this launcher window now.
echo ==============================================
exit
