"""Exemplo de laboratório: login vulnerável a SQL Injection.

NÃO use este código em sistema real. Ele existe apenas para estudo,
mostrando o erro de montar a consulta SQL juntando o texto digitado
pelo usuário.
"""

import sqlite3


def login_vulneravel(usuario, senha):
    conexao = sqlite3.connect("laboratorio.db")
    cursor = conexao.cursor()

    # ERRO: entrada do usuário entra direto na consulta.
    consulta = (
        "SELECT id FROM usuarios "
        f"WHERE usuario = '{usuario}' AND senha = '{senha}'"
    )
    cursor.execute(consulta)
    resultado = cursor.fetchone()
    conexao.close()
    return resultado is not None
