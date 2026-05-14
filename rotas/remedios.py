"""
rotas/remedios.py
"""
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from banco import consultar, executar, consultar_um
from rotas.auth import login_obrigatorio
import json

remedios_bp = Blueprint("remedios", __name__)


@remedios_bp.route("/", methods=["GET"])
@login_obrigatorio
def remedios():
    uid = session["usuario_id"]
    lista = consultar(
        "SELECT * FROM remedios WHERE usuario_id=? AND ativo=1 ORDER BY nome",
        (uid,)
    )
    return render_template("remedios.html", remedios=lista)


@remedios_bp.route("/adicionar", methods=["POST"])
@login_obrigatorio
def adicionar():
    uid = session["usuario_id"]
    nome       = request.form.get("nome", "").strip()
    dose       = request.form.get("dose", "").strip()
    horarios   = request.form.get("horarios", "").strip()
    instrucoes = request.form.get("instrucoes", "").strip()

    if not all([nome, dose, horarios]):
        flash("Preencha nome, dose e horários.", "erro")
        return redirect(url_for("remedios.remedios"))

    executar(
        "INSERT INTO remedios (usuario_id, nome, dose, horarios, instrucoes) VALUES (?,?,?,?,?)",
        (uid, nome, dose, horarios, instrucoes or None)
    )
    flash(f"'{nome}' cadastrado!", "sucesso")
    return redirect(url_for("remedios.remedios"))


@remedios_bp.route("/remover/<int:remedio_id>", methods=["POST"])
@login_obrigatorio
def remover(remedio_id):
    uid = session["usuario_id"]
    executar(
        "UPDATE remedios SET ativo=0 WHERE id=? AND usuario_id=?",
        (remedio_id, uid)
    )
    flash("Remédio removido.", "sucesso")
    return redirect(url_for("remedios.remedios"))
