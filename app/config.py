"""Configurações do robô, lidas do arquivo .env na raiz do projeto."""

import sys
from pathlib import Path

# No .exe (PyInstaller), o .env e a pasta data ficam ao lado do executável.
if getattr(sys, "frozen", False):
    RAIZ = Path(sys.executable).parent
else:
    RAIZ = Path(__file__).resolve().parent.parent

PASTA_SAIDA = RAIZ / "data" / "output"


def carregar_env():
    """Devolve as variáveis do .env como dicionário."""
    valores = {}
    for linha in (RAIZ / ".env").read_text(encoding="utf-8-sig").splitlines():
        linha = linha.strip()
        if not linha or linha.startswith("#") or "=" not in linha:
            continue
        chave, valor = linha.split("=", 1)
        valor = valor.strip()
        if len(valor) >= 2 and valor[0] == valor[-1] and valor[0] in "\"'":
            valor = valor[1:-1]
        valores[chave.strip()] = valor
    return valores
