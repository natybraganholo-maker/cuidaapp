"""
rotas/diario.py
"""
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from datetime import datetime
from banco import consultar, executar, consultar_um
from rotas.auth import login_obrigatorio

diario_bp = Blueprint("diario", __name__)


@diario_bp.route("/", methods=["GET", "POST"])
@login_obrigatorio
def diario():
    uid  = session["usuario_id"]
    hoje = datetime.now().strftime("%Y-%m-%d")

    if request.method == "POST":
        dados = {
            "humor":      int(request.form.get("humor", 3)),
            "apetite":    int(request.form.get("apetite", 3)),
            "mobilidade": int(request.form.get("mobilidade", 3)),
            "sono":       float(request.form.get("sono", 7)),
            "dor":        int(request.form.get("dor", 0)),
            "observacao": request.form.get("observacao", "").strip() or None,
        }
        executar("""
            INSERT INTO diario (usuario_id, data, humor, apetite, mobilidade, sono, dor, observacao)
            VALUES (?,?,?,?,?,?,?,?)
            ON CONFLICT(usuario_id, data)
            DO UPDATE SET
                humor=excluded.humor, apetite=excluded.apetite,
                mobilidade=excluded.mobilidade, sono=excluded.sono,
                dor=excluded.dor, observacao=excluded.observacao
        """, (uid, hoje, dados["humor"], dados["apetite"],
              dados["mobilidade"], dados["sono"], dados["dor"], dados["observacao"]))

        flash("Diário salvo!", "sucesso")
        return redirect(url_for("diario.diario"))

    registro_hoje = consultar_um(
        "SELECT * FROM diario WHERE usuario_id=? AND data=?", (uid, hoje)
    )
    historico = consultar(
        "SELECT * FROM diario WHERE usuario_id=? ORDER BY data DESC LIMIT 14",
        (uid,)
    )

    return render_template("diario.html",
        registro_hoje=registro_hoje,
        historico=historico,
        hoje=datetime.now().strftime("%d/%m/%Y"),
    )
