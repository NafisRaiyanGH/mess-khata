@echo off
if exist .venv\Scripts\python.exe (
    .venv\Scripts\python.exe -m pytest tests -v
) else (
    python -m pytest tests -v
)
pause
