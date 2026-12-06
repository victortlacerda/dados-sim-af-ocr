@echo off
chcp 65001 >nul
cd /d "%~dp0"
call _ambiente.bat
echo Instalando numpy, scipy e matplotlib no Python do sistema (%PY%)...
"%PY%" -m pip install -r requirements.txt
pause
