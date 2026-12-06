@echo off
chcp 65001 >nul
cd /d "%~dp0"
call _ambiente.bat
echo [Comparacao] Af do SoilTest x Python (campanha mais recente)...
"%PY%" plaxis_soiltest\extrair_af.py %* > logs\4_comparar.txt 2>&1
type logs\4_comparar.txt
for /f "delims=" %%D in ('dir /b /ad /o-n plaxis_soiltest\soiltest_saida\campanha_* 2^>nul') do ( if exist "plaxis_soiltest\soiltest_saida\%%D\fig4_plaxis_x_python.png" start "" "plaxis_soiltest\soiltest_saida\%%D\fig4_plaxis_x_python.png" & goto fim )
:fim
exit /b 0
