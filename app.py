import sqlite3

def conectar():
    return sqlite3.connect("agendamentos.db")

def criar_banco():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS agendamentos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            servico TEXT NOT NULL,
            data TEXT NOT NULL,
            horario TEXT NOT NULL,
            status TEXT DEFAULT 'Confirmado'
        )
    """)

    conexao.commit()
    conexao.close()

if _name_ == "_main_":
    criar_banco()
    print("Sistema de agendamento iniciado.")
