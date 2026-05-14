"""
app.py — Aplicação principal Flask
=====================================
Projeto 5 do portfólio: CuidaApp

Conceitos NOVOS neste projeto:
- Flask: framework web para Python
- Rotas HTTP: @app.route() mapeia URLs para funções
- Templates HTML: Jinja2 para gerar páginas dinâmicas
- SQLite: banco de dados relacional embutido no Python
- Sessões: manter usuário logado entre requisições
- Formulários HTML → Python via request.form
- Deploy: publicar o app online gratuitamente
"""

from flask import Flask, render_template, request, redirect, url_for, session, flash
from datetime import datetime
import os

from banco import init_db
from rotas.checklist import checklist_bp
from rotas.remedios import remedios_bp
from rotas.diario import diario_bp
from rotas.dashboard import dashboard_bp
from rotas.auth import auth_bp


def criar_app():
    """
    Factory function — cria e configura a aplicação Flask.
    Padrão profissional: facilita testes e múltiplos ambientes.
    """
    app = Flask(__name__)

    # Chave secreta para assinar as sessões (cookies)
    # Em produção, use uma chave longa e aleatória guardada em variável de ambiente
    app.secret_key = os.environ.get("SECRET_KEY", "cuidaapp-dev-key-2024")

    # Inicializa o banco de dados (cria tabelas se não existirem)
    init_db(app)

    # Registra os blueprints (módulos de rotas)
    # Blueprint = grupo de rotas relacionadas em arquivo separado
    app.register_blueprint(auth_bp)
    app.register_blueprint(checklist_bp, url_prefix="/checklist")
    app.register_blueprint(remedios_bp, url_prefix="/remedios")
    app.register_blueprint(diario_bp,   url_prefix="/diario")
    app.register_blueprint(dashboard_bp, url_prefix="/dashboard")

    # Rota raiz — redireciona para dashboard ou login
    @app.route("/")
    def index():
        if "usuario_id" in session:
            return redirect(url_for("dashboard.dashboard"))
        return redirect(url_for("auth.login"))

    # Injeta data atual em todos os templates automaticamente
    @app.context_processor
    def injetar_data():
        return {"data_hoje": datetime.now().strftime("%d/%m/%Y")}

    return app


# Ponto de entrada
if __name__ == "__main__":
    app = criar_app()
    # debug=True: reinicia automaticamente ao salvar arquivos
    # NÃO use debug=True em produção
    app.run(debug=True, port=5000)
