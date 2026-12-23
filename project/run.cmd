@echo off
cd /d "%~dp0"
setlocal
set "MPLCONFIGDIR=%CD%\.mplconfig"
set "PYTHON=python"
if exist ".tools\python\tools\python.exe" set "PYTHON=.tools\python\tools\python.exe"
if exist ".venv\Scripts\python.exe" set "PYTHON=.venv\Scripts\python.exe"
"%PYTHON%" -X utf8 src\analysis.py && "%PYTHON%" -X utf8 src\charts.py
pause
