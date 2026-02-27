@echo off
setlocal

REM Navigate to the Python project root (..\app relative to this scripts\ folder)
cd /d "%~dp0..\app" || exit /b 1

uv sync
