@echo off
rem Caminhos usados por todos os .bat desta pasta
set "PY_PLAXIS=C:\ProgramData\Seequent\PLAXIS Python Distribution V3\python\python.exe"
if not exist "%PY_PLAXIS%" for /d %%D in ("C:\ProgramData\Seequent\PLAXIS Python Distribution V*") do if exist "%%D\python\python.exe" set "PY_PLAXIS=%%D\python\python.exe"
set "PY=C:\Users\User\AppData\Local\Programs\Python\Python312\python.exe"
if not exist "%PY%" set "PY=python"
set PYTHONIOENCODING=utf-8
if not exist logs mkdir logs
