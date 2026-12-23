#!/bin/bash
# One-click run (Mac): double-click this file in Finder.
# It installs requirements if needed, opens the browser, and starts the server.
set -e

# Go to the folder this script is in (works wherever you unzipped it)
cd "$(dirname "$0")"

echo "AI Job Tracker with MongoDB"
echo "Folder: $(pwd)"
echo ""

if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 not found. Install Python from https://www.python.org/downloads/ then double-click run.command again."
  echo "Press Enter to close."
  read -r _
  exit 1
fi

# Install requirements only if the web server package is missing
if ! python3 -c "import uvicorn, fastapi" >/dev/null 2>&1; then
  echo "First run: installing requirements (one time)..."
  python3 -m pip install -r requirements.txt
  echo ""
fi

echo "Starting server... browser will open at http://127.0.0.1:8000"
echo "Keep this window open while using the app. Press Ctrl+C to stop."
echo ""

# Open browser after a short delay, in the background
(sleep 2; open "http://127.0.0.1:8000") &

python3 -m uvicorn web_app:app --reload
