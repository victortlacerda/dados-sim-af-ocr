@echo off
chcp 65001 >nul
cd /d "%~dp0"
call _ambiente.bat
echo [SoilTest] PILOTO: 6 ensaios (MC, MCC, HS e HSsmall; OCR 1 e 4).
echo Precisa do PLAXIS 3D Input. Se ele nao estiver aberto com o servidor, o script abre e pede para aceitar a licenca.
"%PY_PLAXIS%" plaxis_soiltest\rodar_soiltest.py piloto
exit /b %errorlevel%
