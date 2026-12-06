@echo off
chcp 65001 >nul
cd /d "%~dp0"
call _ambiente.bat
title SoilTest - London Clay (nao feche)
echo [SoilTest] London Clay: 60 ensaios CIU (MCC, HS psi 0, HSsmall psi 0, HS psi 4; 15 OCR cada).
echo Precisa do PLAXIS 3D Input aberto com o servidor na porta 10000 (PLAXIS 2D fechado).
"%PY_PLAXIS%" plaxis_soiltest\rodar_soiltest.py london
if errorlevel 1 ( echo Erro: me mande o log.txt da campanha mais recente em plaxis_soiltest\soiltest_saida. & pause & exit /b 1 )
call 4_comparar.bat
pause
