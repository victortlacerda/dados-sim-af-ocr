@echo off
chcp 65001 >nul
cd /d "%~dp0"
call _ambiente.bat
title Af x OCR - RODAR TUDO
echo ============================================================
echo  Af x OCR: Python + PLAXIS SoilTest + comparacao
echo ============================================================
call 1_rodar_python.bat || goto fim
echo.
call 2_soiltest_piloto.bat
if errorlevel 1 ( echo Piloto com erro: me mande o log.txt da pasta plaxis_soiltest\soiltest_saida mais recente. & goto fim )
call 4_comparar.bat
choice /C SN /M "Piloto conferido. Rodar a campanha completa agora"
if errorlevel 2 goto fim
call 3_soiltest_completo.bat
call 4_comparar.bat
echo.
echo Pronto: resultados_plaxis.csv, validacao_plaxis.md e fig4 na pasta da campanha.
:fim
pause
