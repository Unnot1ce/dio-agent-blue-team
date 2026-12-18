import sqlite3


def fazer_login(usuario, senha):
    """Autentica sem concatenar dados fornecidos pelo usuário na consulta SQL."""
    conexao = sqlite3.connect("banco_de_dados.db")
    try:
        cursor = conexao.execute(
            "SELECT 1 FROM usuarios WHERE username = ? AND password = ? LIMIT 1",
            (usuario, senha),
        )
        return "Acesso Permitido!" if cursor.fetchone() else "Acesso Negado."
    finally:
        conexao.close()
