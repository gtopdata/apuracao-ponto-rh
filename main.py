"""Parte local do robô: abre o RDS. Execute no seu PC."""

from app.config import carregar_env
from app.rds import abrir_rds


def main():
    env = carregar_env()
    abrir_rds(env["LOGIN_RDS"], env["SENHA_RDS"])


if __name__ == "__main__":
    main()
