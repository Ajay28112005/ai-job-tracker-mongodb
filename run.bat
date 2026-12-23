@echo off
REM One-click run (Windows): double-click this file.
REM It installs requirements if needed, opens the browser, and starts the server.
cd /d "%~dp0"

echo AI Job Tracker with MongoDB
echo Folder: %CD%
echo.

REM Prefer the py launcher, fall back to python
set PY=py
where py >nul 2>nul || set PY=python
where %PY% >nul 2>nul
if errorlevel 1 (
  echo Python not found. Install Python from https://www.python.org/downloads/ ^(tick "Add Python to PATH"^) then double-click run.bat again.
  pause
  exit /b 1
)

REM Install requirements only if the web server package is missing
%PY% -c "import uvicorn, fastapi" >nul 2>nul
if errorlevel 1 (
  echo First run: installing requirements ^(one time^)...
  %PY% -m pip install -r requirements.txt
  echo.
)

echo Starting server... browser will open at http://127.0.0.1:8000
echo Keep this window open while using the app. Press Ctrl+C to stop.
echo.

start "" http://127.0.0.1:8000
%PY% -m uvicorn web_app:app --reload
pause
