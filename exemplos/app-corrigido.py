"""Exemplo de laboratório: login corrigido com consulta parametrizada.

A consulta usa marcadores (?) e os valores são passados separados.
Assim, o que o usuário digita é tratado como dado, nunca como
parte do comando SQL, mitigando o SQL Injection.
"""

import sqlite3


def login_corrigido(usuario, senha):
    conexao = sqlite3.connect("laboratorio.db")
    cursor = conexao.cursor()

    consulta = "SELECT id FROM usuarios WHERE usuario = ? AND senha = ?"
    cursor.execute(consulta, (usuario, senha))
    resultado = cursor.fetchone()
    conexao.close()
    return resultado is not None
