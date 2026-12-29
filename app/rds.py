"""Conexão com o RDS. Roda no PC local."""

import subprocess

import win32cred

SERVIDOR = "rds.redetop.com.br"


def salvar_credencial(usuario, senha):
    """Entrega o login ao mstsc pelo Gerenciador de Credenciais do Windows.

    Evita digitar a senha na tela. A credencial é apagada quando você
    encerra a sessão do Windows.
    """
    win32cred.CredWrite(
        {
            "Type": win32cred.CRED_TYPE_GENERIC,
            "TargetName": f"TERMSRV/{SERVIDOR}",
            "UserName": usuario,
            "CredentialBlob": senha,
            "Persist": win32cred.CRED_PERSIST_SESSION,
        },
        0,
    )


def abrir_rds(usuario, senha):
    """Abre a área de trabalho remota em tela cheia, já com o login."""
    salvar_credencial(usuario, senha)
    subprocess.Popen(["mstsc", f"/v:{SERVIDOR}", "/f"])
