"""Parte remota do robô. Execute dentro do RDS, com o Senior fechado.

Uso: robo_rds.exe             para com o mouse sobre Calcular
     robo_rds.exe --calcular  clica em Calcular
"""

import sys
import traceback

from app import senior
from app.config import carregar_env


def main():
    env = carregar_env()
    usuario, senha = env["LOGIN_SENIOR"], env["SENHA_SENIOR"]

    print("Abrindo o Senior...")
    senior.abrir_senior()
    print("Fazendo login...")
    senior.fazer_login(usuario, senha)
    janela = senior.janela_principal()
    print("Abrindo os favoritos...")
    senior.abrir_favoritos(janela)
    senior.apontar_calcular(janela, clicar="--calcular" in sys.argv)
    print("Concluído.")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        input("Deu erro. Pressione Enter para fechar.")
        sys.exit(1)
