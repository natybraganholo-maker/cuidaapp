"""
rotas/auth.py — Autenticação (login e cadastro)
=================================================
Conceitos novos:
- Blueprint: agrupa rotas relacionadas
- Hashing de senha: nunca salvar senha em texto puro
- session: dicionário que persiste entre requisições
- flash(): mensagens de feedback para o usuário
- redirect() + url_for(): redirecionar para outra rota
"""

from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from banco import consultar_um, executar

# Blueprint agrupa rotas — aqui todas as rotas de autenticação
auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    """
    GET:  exibe o formulário de login
    POST: processa o formulário enviado
    """
    # Se já está logado, vai direto para o dashboard
    if "usuario_id" in session:
        return redirect(url_for("dashboard.dashboard"))

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        senha = request.form.get("senha", "")

        # Busca usuário pelo email
        usuario = consultar_um(
            "SELECT * FROM usuarios WHERE email = ?", (email,)
        )

        # check_password_hash compara a senha com o hash salvo
        if usuario and check_password_hash(usuario["senha_hash"], senha):
            # Salva id e nome na sessão (cookie criptografado)
            session["usuario_id"] = usuario["id"]
            session["usuario_nome"] = usuario["nome"]
            flash(f"Bem-vindo(a), {usuario['nome']}!", "sucesso")
            return redirect(url_for("dashboard.dashboard"))
        else:
            flash("Email ou senha incorretos.", "erro")

    return render_template("login.html")


@auth_bp.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    """Cadastro de novo cuidador."""
    if request.method == "POST":
        nome  = request.form.get("nome", "").strip()
        email = request.form.get("email", "").strip().lower()
        senha = request.form.get("senha", "")
        confirmar = request.form.get("confirmar_senha", "")

        # Validações
        if not all([nome, email, senha]):
            flash("Preencha todos os campos.", "erro")
            return render_template("cadastro.html")

        if senha != confirmar:
            flash("As senhas não coincidem.", "erro")
            return render_template("cadastro.html")

        if len(senha) < 6:
            flash("A senha deve ter pelo menos 6 caracteres.", "erro")
            return render_template("cadastro.html")

        # Verifica se email já existe
        existente = consultar_um(
            "SELECT id FROM usuarios WHERE email = ?", (email,)
        )
        if existente:
            flash("Este email já está cadastrado.", "erro")
            return render_template("cadastro.html")

        # generate_password_hash cria um hash seguro da senha
        # NUNCA salve a senha em texto puro no banco
        senha_hash = generate_password_hash(senha)

        executar(
            "INSERT INTO usuarios (nome, email, senha_hash) VALUES (?, ?, ?)",
            (nome, email, senha_hash)
        )

        flash("Cadastro realizado! Faça login.", "sucesso")
        return redirect(url_for("auth.login"))

    return render_template("cadastro.html")


@auth_bp.route("/logout")
def logout():
    """Remove os dados da sessão e redireciona para login."""
    session.clear()
    flash("Você saiu da sua conta.", "info")
    return redirect(url_for("auth.login"))


def login_obrigatorio(f):
    """
    Decorador que protege rotas — redireciona para login se não autenticado.

    Uso:
        @login_obrigatorio
        def minha_rota():
            ...
    """
    from functools import wraps

    @wraps(f)
    def wrapper(*args, **kwargs):
        if "usuario_id" not in session:
            flash("Faça login para continuar.", "info")
            return redirect(url_for("auth.login"))
        return f(*args, **kwargs)
    return wrapper
