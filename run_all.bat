@echo off
call venv\Scripts\activate
python scripts\etl.py
python scripts\benchmark.py
python cli.py
pause
