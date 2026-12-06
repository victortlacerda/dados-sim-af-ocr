# -*- coding: utf-8 -*-
"""Roda a campanha Af × OCR no PLAXIS SoilTest com o soiltest_campanha.py do plaxis3d-automacao (sem mudanças).

Uso (Python do PLAXIS):  python rodar_soiltest.py [piloto|completa|london]
- Pede a senha do servidor do PLAXIS 3D Input UMA vez (vale também para o SoilTest; nunca é gravada).
- Se o Input não responder na porta 10000, abre o PLAXIS 3D Input com o servidor e espera você aceitar a licença.
- Se o Input estiver sem projeto, cria um projeto vazio (não mexe num projeto aberto).
- Saída: plaxis_soiltest/soiltest_saida/campanha_<data>/ (relatório, campanha_resumo.csv e os CSV de cada ensaio).
"""
import getpass
import os
import subprocess
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
PORTA = 10000
PASTAS_EXE = [r"C:\Program Files\Bentley", r"C:\Program Files\Seequent", r"C:\Program Files (x86)\Bentley"]


def achar_exe():
    """Procura o executável do PLAXIS 3D Input nas pastas de instalação usuais."""
    import glob
    for base in PASTAS_EXE:
        for padrao in ("*3D*\\Plaxis3DInput.exe", "*3D*\\Plaxis3DXInput.exe", "**\\Plaxis3D*Input.exe"):
            achados = sorted(glob.glob(os.path.join(base, padrao), recursive=True))
            if achados:
                return achados[-1]
    return None


def servidor_responde(g_i):
    if g_i is None:
        return False
    """new_server não conecta de verdade: só a primeira consulta mostra se há servidor na porta.
    Devolve False se a conexão for recusada; True se o PLAXIS responder (mesmo com erro de projeto)."""
    try:
        g_i.Soils
        return True
    except Exception as e:  # noqa: BLE001
        nome = type(e).__name__ + " " + str(e)[:300]
        if "ConnectionError" in nome or "10061" in nome or "recus" in nome or "refused" in nome.lower():
            return False
        return True


def conectar(senha):
    from plxscripting.easy import new_server
    try:
        return new_server("localhost", PORTA, password=senha)
    except Exception:  # noqa: BLE001 - algumas versões já testam a conexão aqui
        return None, None


def main():
    modo = (sys.argv[1] if len(sys.argv) > 1 else "piloto").lower()
    if modo.startswith("pil"):
        planilha, materiais = "campanha_piloto.csv", "materiais_af_ocr.csv"
    elif modo.startswith("lon"):
        planilha, materiais = "campanha_af_ocr_london.csv", "materiais_af_ocr_london.csv"
    else:
        planilha, materiais = "campanha_af_ocr.csv", "materiais_af_ocr.csv"
    planilha = os.path.join(AQUI, planilha)
    senha = os.environ.get("PLAXIS_PASSWORD") or getpass.getpass("Senha do servidor do PLAXIS 3D Input: ")
    os.environ["PLAXIS_PASSWORD"] = senha            # o soiltest_campanha lê daqui (Input e SoilTest)

    s_i, g_i = conectar(senha)
    if servidor_responde(g_i):
        print("PLAXIS 3D Input respondendo na porta {}.".format(PORTA))
    else:
        exe = achar_exe()
        if exe is None:
            print("Nada respondendo na porta {} e nao achei o executavel do PLAXIS 3D Input.\n"
                  "Abra o PLAXIS 3D Input, ative o servidor (Expert > Configure remote scripting server,\n"
                  "porta {}, com a mesma senha) e rode de novo.".format(PORTA, PORTA))
            return 1
        print("Nada respondendo na porta {}. Abrindo {} com o servidor...".format(PORTA, exe))
        subprocess.Popen([exe, "--AppServerPort={}".format(PORTA), "--AppServerPassword={}".format(senha)])
        input("Quando o PLAXIS abrir, clique em Continue no aviso de licenca e tecle Enter aqui... ")
        for _ in range(36):                              # até 3 min
            s_i, g_i = conectar(senha)
            if servidor_responde(g_i):
                break
            time.sleep(5)
        else:
            print("O PLAXIS 3D Input nao respondeu na porta {} em 3 min.".format(PORTA))
            return 1
        print("PLAXIS 3D Input respondendo na porta {}.".format(PORTA))

    # Input sem projeto: qualquer consulta dá "No active project" -> cria um projeto vazio primeiro
    try:
        list(g_i.Soils)
    except Exception as e:  # noqa: BLE001
        if "No active project" in str(e) or "project" in str(e).lower():
            print("Input sem projeto: criando um projeto vazio.")
            s_i.new()
        else:
            raise
    try:
        eh_soiltest = hasattr(g_i, "Triaxial")
    except Exception:  # noqa: BLE001
        eh_soiltest = False
    if eh_soiltest:
        print("A porta {} e de um SoilTest, nao do Input. Feche o SoilTest e rode de novo.".format(PORTA))
        return 1

    cam = os.path.join(AQUI, "soiltest_campanha.py")
    ns = {"__name__": "campanha", "__file__": cam, "g_i": g_i, "s_i": s_i, "__builtins__": __builtins__}
    with open(cam, "rb") as f:
        exec(compile(f.read(), cam, "exec"), ns, ns)
    ns["PLANILHA_ENSAIOS"] = planilha
    ns["PLANILHA_MATERIAIS"] = os.path.join(AQUI, materiais)
    ns["ATUALIZAR_EXISTENTES"] = True               # reaplica os parâmetros mesmo se o material já existir
    ns["FECHAR_SOILTEST"] = True
    print("Campanha: {}".format(os.path.basename(planilha)))
    return ns["main"]()


if __name__ == "__main__":
    try:
        sys.exit(main() or 0)
    except Exception:
        import traceback
        traceback.print_exc()
        sys.exit(1)
