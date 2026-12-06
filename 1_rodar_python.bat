@echo off
chcp 65001 >nul
cd /d "%~dp0"
call _ambiente.bat
echo [Python] calibrando o cap do HS, rodando os CIU e gerando as figuras (log em logs\1_python.txt)...
if /I not "%~1"=="forcar" if exist resultados_af_ocr.csv if exist fig1_af_ocr.png ( echo [Python] resultados ja existem: pulando. Para refazer: 1_rodar_python.bat forcar & exit /b 0 )
"%PY%" -c "import numpy, scipy, matplotlib" >nul 2>&1 || "%PY%" -m pip install -r requirements.txt
"%PY%" calibra_hs.py  > logs\1_python.txt 2>&1 || goto erro
"%PY%" rodar.py      >> logs\1_python.txt 2>&1 || goto erro
"%PY%" figuras.py    >> logs\1_python.txt 2>&1 || goto erro
echo [Python] ok: resultados_af_ocr.csv e fig1 a fig3.
exit /b 0
:erro
echo [Python] ERRO. Veja logs\1_python.txt
type logs\1_python.txt
exit /b 1
