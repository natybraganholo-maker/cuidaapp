"""
rotas/dashboard.py — Página principal após login
==================================================
Agrega dados de todos os outros módulos em uma única tela.
"""

from flask import Blueprint, render_template, session
from datetime import datetime, timedelta
from banco import consultar, consultar_um
from rotas.auth import login_obrigatorio

dashboard_bp = Blueprint("dashboard", __name__)

TAREFAS = [
    {"id": "medicacao_manha",  "nome": "Medicação manhã"},
    {"id": "medicacao_noite",  "nome": "Medicação noite"},
    {"id": "alimentacao",      "nome": "Alimentação"},
    {"id": "hidratacao",       "nome": "Hidratação"},
    {"id": "banho",            "nome": "Higiene"},
    {"id": "exercicio",        "nome": "Exercício"},
    {"id": "conversa",         "nome": "Companhia"},
]


@dashboard_bp.route("/")
@login_obrigatorio
def dashboard():
    uid  = session["usuario_id"]
    hoje = datetime.now().strftime("%Y-%m-%d")

    # ── Checklist de hoje ──────────────────────────────────
    feitos_hoje = consultar(
        "SELECT tarefa_id FROM checklist WHERE usuario_id=? AND data=? AND feito=1",
        (uid, hoje)
    )
    ids_feitos = {r["tarefa_id"] for r in feitos_hoje}
    total_tarefas = len(TAREFAS)
    total_feitos  = len(ids_feitos)

    # ── Último diário ──────────────────────────────────────
    ultimo_diario = consultar_um(
        "SELECT * FROM diario WHERE usuario_id=? ORDER BY data DESC LIMIT 1",
        (uid,)
    )

    # ── Último score ───────────────────────────────────────
    ultimo_score = consultar_um(
        "SELECT * FROM scores WHERE usuario_id=? ORDER BY data DESC LIMIT 1",
        (uid,)
    )

    # ── Remédios de hoje ───────────────────────────────────
    remedios = consultar(
        "SELECT * FROM remedios WHERE usuario_id=? AND ativo=1",
        (uid,)
    )

    # ── Humor últimos 7 dias para mini gráfico ─────────────
    sete_dias = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
    humor_semana = consultar(
        "SELECT data, humor FROM diario WHERE usuario_id=? AND data>=? ORDER BY data",
        (uid, sete_dias)
    )

    return render_template("dashboard.html",
        tarefas=TAREFAS,
        ids_feitos=ids_feitos,
        total_tarefas=total_tarefas,
        total_feitos=total_feitos,
        ultimo_diario=ultimo_diario,
        ultimo_score=ultimo_score,
        remedios=remedios,
        humor_semana=humor_semana,
        hoje=hoje,
    )
