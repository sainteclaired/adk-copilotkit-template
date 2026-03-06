@echo off
setlocal

REM Navigate to the Python project root (..\app relative to this scripts\ folder)
cd /d "%~dp0..\app" || exit /b 1

REM Ensure dependencies are present
echo 📦 Syncing Python dependencies...
uv sync || exit /b 1

REM Run the agent entrypoint
uv run python main.py
