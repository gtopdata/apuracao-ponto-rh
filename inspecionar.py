"""Salva os controles da janela em primeiro plano, incluindo o conteúdo web.

Uso: python inspecionar.py <nome-da-tela>
Depois de executar, clique na janela do Senior e aguarde.
"""

import sys
import time

import win32gui
from pywinauto import Desktop

from app.config import PASTA_SAIDA

ESPERA_SEGUNDOS = 8
WM_GETOBJECT = 0x003D
# Pedidos que um leitor de tela faz; o Chromium só expõe a página depois deles.
PEDIDOS_ACESSIBILIDADE = (1, -4, -25)


def ativar_acessibilidade(handle):
    """Avisa as páginas web da janela que há um leitor de tela."""
    paginas = []

    def guardar(filho, _):
        if win32gui.GetClassName(filho) == "Chrome_RenderWidgetHostHWND":
            paginas.append(filho)

    win32gui.EnumChildWindows(handle, guardar, None)
    for pagina in paginas:
        for pedido in PEDIDOS_ACESSIBILIDADE:
            try:
                win32gui.SendMessageTimeout(pagina, WM_GETOBJECT, 0, pedido, 0, 1000)
            except win32gui.error:
                pass
    return paginas


def listar_elementos(paginas):
    """Lista os elementos de cada página web (tipo, nome, id e posição)."""
    linhas = []
    for pagina in paginas:
        try:
            raiz = Desktop(backend="uia").window(handle=pagina).wrapper_object()
            elementos = raiz.descendants()
        except Exception as erro:
            linhas.append(f"# página {pagina}: falha {erro}")
            continue
        linhas.append(f"# página {pagina} {raiz.rectangle()}: {len(elementos)} elementos")
        for elemento in elementos:
            info = elemento.element_info
            linhas.append(
                f"{info.control_type} | {info.name!r} | id={info.automation_id!r} "
                f"| {info.rectangle}"
            )
    return linhas


def main():
    nome = sys.argv[1] if len(sys.argv) > 1 else "tela"
    PASTA_SAIDA.mkdir(parents=True, exist_ok=True)

    print(f"Clique na janela do Senior. Capturando em {ESPERA_SEGUNDOS} segundos...")
    time.sleep(ESPERA_SEGUNDOS)

    handle = win32gui.GetForegroundWindow()
    print(f"Janela: {win32gui.GetWindowText(handle)!r}")

    paginas = ativar_acessibilidade(handle)
    time.sleep(3)  # tempo para o Chromium montar a árvore

    arquivo = PASTA_SAIDA / f"{nome}_web.txt"
    linhas = listar_elementos(paginas)
    arquivo.write_text("\n".join(linhas), encoding="utf-8")
    print(f"Salvo: {arquivo} ({len(paginas)} páginas, {len(linhas)} linhas)")


if __name__ == "__main__":
    main()
