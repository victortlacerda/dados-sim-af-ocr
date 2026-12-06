@echo off
chcp 65001 >nul
cd /d "%~dp0"
call _ambiente.bat
title SoilTest - campanha Af x OCR (nao feche)
echo [SoilTest] campanha completa: 63 ensaios CIU (MC 3; MCC, HS, HSsmall e HS psi 4 com 15 OCR cada).
"%PY_PLAXIS%" plaxis_soiltest\rodar_soiltest.py completa
exit /b %errorlevel%
