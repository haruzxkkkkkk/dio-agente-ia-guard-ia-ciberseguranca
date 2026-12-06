"""Exemplo local e intencionalmente vulnerável para estudo de AppSec.

Use somente com o banco temporário criado por este arquivo. O objetivo é
permitir que o agente identifique a concatenação insegura da consulta.
"""
import sqlite3


def criar_banco():
    banco = sqlite3.connect(":memory:")
    banco.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    banco.execute("INSERT INTO usuarios VALUES ('aluno', 'senha-de-teste')")
    banco.commit()
    return banco


def autenticar(banco, usuario, senha):
    consulta = (
        "SELECT usuario FROM usuarios "
        f"WHERE usuario = '{usuario}' AND senha = '{senha}'"
    )
    return banco.execute(consulta).fetchone() is not None


if __name__ == "__main__":
    db = criar_banco()
    usuario = input("Usuário de laboratório: ")
    senha = input("Senha de laboratório: ")
    print("Login aceito." if autenticar(db, usuario, senha) else "Login recusado.")
