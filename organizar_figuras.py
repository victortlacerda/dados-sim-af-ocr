"""Copia as figuras geradas pelos scripts para figuras/ com a numeração do artigo."""
import os, shutil

AQUI = os.path.dirname(os.path.abspath(__file__))
MAPA = [
    ('fig8_af_ocr_final.png', 'Fig01_af_ocr_final.png'),
    ('fig2_trajetorias.png', 'Fig02_trajetorias.png'),
    ('fig6_plaxis_x_henkel.png', 'Fig03_plaxis_x_henkel.png'),
    ('fig7_su_shansep.png', 'Fig04_su_shansep.png'),
    ('fig5_plaxis_af_ocr.png', 'Fig05_af_ocr_plaxis.png'),
    ('fig1_af_ocr.png', 'Fig06_af_ocr_python.png'),
    ('fig3_faixa_mcc.png', 'Fig07_faixa_mcc.png'),
]

for src, nome in MAPA:
    s = os.path.join(AQUI, *src.split('/'))
    if os.path.exists(s):
        shutil.copy2(s, os.path.join(AQUI, 'figuras', nome))
        print('ok ', nome)
    else:
        print('falta', src)
