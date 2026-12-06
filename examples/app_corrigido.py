"""Versão corrigida do exemplo de login do laboratório."""
import sqlite3


def criar_banco():
    banco = sqlite3.connect(":memory:")
    banco.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    banco.execute("INSERT INTO usuarios VALUES ('aluno', 'senha-de-teste')")
    banco.commit()
    return banco


def autenticar(banco, usuario, senha):
    consulta = "SELECT usuario FROM usuarios WHERE usuario = ? AND senha = ?"
    return banco.execute(consulta, (usuario, senha)).fetchone() is not None


if __name__ == "__main__":
    db = criar_banco()
    usuario = input("Usuário de laboratório: ")
    senha = input("Senha de laboratório: ")
    print("Login aceito." if autenticar(db, usuario, senha) else "Login recusado.")
