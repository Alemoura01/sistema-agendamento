import sqlite3
from contextlib import contextmanager
from flask import Flask, render_template, request
from datetime import date

app = Flask(_name_)
@contextmanager
def conectar():
    conexao = sqlite3.connect("agendamentos.db")
    try:
        with conexao:
            yield conexao
    finally:
        conexao.close()


def criar_banco():
    with conectar() as conexao:
        conexao.execute("""
            CREATE TABLE IF NOT EXISTS agendamentos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                servico TEXT NOT NULL,
                data TEXT NOT NULL,
                horario TEXT NOT NULL,
                status TEXT DEFAULT 'Confirmado'
            )
        """)

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/agendar", methods=["POST"])
def agendar():
    nome = request.form.get("nome", "").strip()
    servico = request.form.get("servico", "")
    data = request.form.get("data", "")
    horario = request.form.get("horario", "")

    if not all([nome, servico, data, horario]):
        return "Preencha todos os campos.", 400

    try:
        if date.fromisoformat(data) < date.today():
            return "Selecione uma data futura ou atual.", 400
    except ValueError:
        return "Data inválida.", 400

    with conectar() as conexao:
        conexao.execute("""
            INSERT INTO agendamentos
            (nome, servico, data, horario)
            VALUES (?, ?, ?, ?)
        """, (nome, servico, data, horario))

    return """
        <h1>Agendamento confirmado!</h1>
        <a href="/">Novo agendamento</a><br>
        <a href="/agendamentos">Consultar agendamentos</a>
    """

@app.route("/agendamentos")
def consultar():
    with conectar() as conexao:
        registros = conexao.execute(
            "SELECT * FROM agendamentos ORDER BY data, horario"
        ).fetchall()

    return render_template(
        "agendamentos.html", registros=registros
    )

criar_banco()

if _name_ == "_main_":
    app.run()
