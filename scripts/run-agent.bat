@echo off
setlocal

REM Navigate to the Python project root (..\app relative to this scripts\ folder)
cd /d "%~dp0..\app" || exit /b 1

REM Ensure dependencies are present (safe to re-run; uv is fast when already synced)
uv sync || exit /b 1

REM Run the agent entrypoint
uv run python agent\main.py
