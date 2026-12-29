"""Ações no sistema Senior. Roda dentro do RDS.

O menu e a tela de login são páginas web que o pywinauto não enxerga, por isso
o login é digitado pelo teclado e o menu é clicado por posição.
"""

import os
import re
import time
from pathlib import Path

import win32gui
from pywinauto import Desktop, mouse
from pywinauto.keyboard import send_keys

PASTA = "Senior"
ATALHO = "Controle de ponto*"

# Posições medidas no print da tela, a partir do canto superior esquerdo da
# área interna da janela (abaixo da barra de título).
ICONE_FAVORITOS = (33, 290)
ITEM_CALCULAR = (113, 212)

ESPERA_PAGINA = 8  # tempo para a página web terminar de desenhar


def localizar_atalho():
    """Procura o atalho na pasta Senior da área de trabalho (do usuário ou pública)."""
    areas = [
        Path(os.environ["USERPROFILE"]) / "Desktop",
        Path(os.environ["PUBLIC"]) / "Desktop",
    ]
    for area in areas:
        encontrados = sorted((area / PASTA).glob(ATALHO))
        if encontrados:
            return encontrados[0]
    raise FileNotFoundError(
        f"Atalho '{ATALHO}' não encontrado na pasta '{PASTA}' em: "
        + ", ".join(str(area) for area in areas)
    )


def abrir_senior():
    """Abre o Controle de Ponto e Refeitório, como um duplo clique no ícone."""
    os.startfile(localizar_atalho())


def _texto_para_teclado(texto):
    """Protege os caracteres que o send_keys trataria como comando."""
    return re.sub(r"([{}()+^%~])", r"{\1}", texto)


def fazer_login(usuario, senha):
    """Digita usuário e senha na tela de autorização. Tenta uma única vez."""
    janela = Desktop(backend="win32").window(
        class_name="TForm", title_re=".*Autoriza.*Usu.*"
    )
    janela.wait("visible", timeout=90)
    time.sleep(ESPERA_PAGINA)
    janela.set_focus()
    # O cursor já começa no campo de usuário.
    send_keys(_texto_para_teclado(usuario), with_spaces=True, pause=0.05)
    send_keys("{TAB}")
    send_keys(_texto_para_teclado(senha), with_spaces=True, pause=0.05)
    send_keys("{ENTER}")
    janela.wait_not("visible", timeout=60)


def janela_principal():
    """Espera a tela principal, maximiza e traz para a frente."""
    janela = Desktop(backend="win32").window(class_name="TFRMENPRI")
    janela.wait("visible", timeout=120)
    janela.maximize()
    janela.set_focus()
    time.sleep(ESPERA_PAGINA)
    return janela


def _posicao_na_tela(janela, ponto):
    return win32gui.ClientToScreen(janela.wrapper_object().handle, ponto)


def abrir_favoritos(janela):
    mouse.click(coords=_posicao_na_tela(janela, ICONE_FAVORITOS))
    time.sleep(3)


def apontar_calcular(janela, clicar=False):
    """Leva o mouse até o item Calcular; só clica se for pedido."""
    posicao = _posicao_na_tela(janela, ITEM_CALCULAR)
    mouse.move(coords=posicao)
    if clicar:
        mouse.click(coords=posicao)
