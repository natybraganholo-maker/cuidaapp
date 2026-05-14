"""
rotas/checklist.py
"""
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from datetime import datetime
from banco import consultar, executar
from rotas.auth import login_obrigatorio

checklist_bp = Blueprint("checklist", __name__)

TAREFAS = [
    {"id": "medicacao_manha",   "nome": "Medicação da manhã",     "categoria": "Saúde"},
    {"id": "medicacao_noite",   "nome": "Medicação da noite",      "categoria": "Saúde"},
    {"id": "alimentacao",       "nome": "Alimentação completa",    "categoria": "Alimentação"},
    {"id": "hidratacao",        "nome": "Hidratação / água",       "categoria": "Saúde"},
    {"id": "banho",             "nome": "Banho / higiene",         "categoria": "Higiene"},
    {"id": "exercicio",         "nome": "Exercício / caminhada",   "categoria": "Bem-estar"},
    {"id": "conversa",          "nome": "Conversa / companhia",    "categoria": "Bem-estar"},
    {"id": "consulta_pendente", "nome": "Consulta ou exame",       "categoria": "Saúde"},
]


@checklist_bp.route("/", methods=["GET", "POST"])
@login_obrigatorio
def checklist():
    uid  = session["usuario_id"]
    hoje = datetime.now().strftime("%Y-%m-%d")

    if request.method == "POST":
        # Salva cada tarefa marcada
        for tarefa in TAREFAS:
            feito = 1 if tarefa["id"] in request.form else 0
            executar("""
                INSERT INTO checklist (usuario_id, data, tarefa_id, feito)
                VALUES (?, ?, ?, ?)
                ON CONFLICT(usuario_id, data, tarefa_id)
                DO UPDATE SET feito=excluded.feito
            """, (uid, hoje, tarefa["id"], feito))

        flash("Checklist salvo!", "sucesso")
        return redirect(url_for("checklist.checklist"))

    # Busca estado atual do checklist de hoje
    feitos = consultar(
        "SELECT tarefa_id FROM checklist WHERE usuario_id=? AND data=? AND feito=1",
        (uid, hoje)
    )
    ids_feitos = {r["tarefa_id"] for r in feitos}

    return render_template("checklist.html",
        tarefas=TAREFAS,
        ids_feitos=ids_feitos,
        hoje=datetime.now().strftime("%d/%m/%Y"),
    )
