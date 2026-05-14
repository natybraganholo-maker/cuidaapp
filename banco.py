"""
banco.py — Banco de dados SQLite
==================================
Conceito novo: banco de dados relacional

SQLite é um banco de dados que fica em um único arquivo .db
Não precisa instalar nada — vem com o Python.
Perfeito para projetos pessoais e portfólio.

SQL básico usado aqui:
- CREATE TABLE: cria uma tabela
- INSERT INTO:  adiciona um registro
- SELECT:       busca registros
- UPDATE:       atualiza registro
- DELETE:       remove registro
- WHERE:        filtra resultados
"""

import sqlite3
import os
from flask import g

BANCO_PATH = os.path.join(os.path.dirname(__file__), "dados", "cuidaapp.db")


def init_db(app):
    """
    Cria as tabelas do banco se não existirem.
    Chamado uma vez na inicialização do app.
    """
    os.makedirs(os.path.dirname(BANCO_PATH), exist_ok=True)

    with sqlite3.connect(BANCO_PATH) as conn:
        conn.executescript("""
            -- Tabela de usuários (cuidadores)
            CREATE TABLE IF NOT EXISTS usuarios (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                nome        TEXT NOT NULL,
                email       TEXT UNIQUE NOT NULL,
                senha_hash  TEXT NOT NULL,
                criado_em   TEXT DEFAULT (datetime('now'))
            );

            -- Tabela de checklist diário
            CREATE TABLE IF NOT EXISTS checklist (
                id           INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario_id   INTEGER NOT NULL,
                data         TEXT NOT NULL,
                tarefa_id    TEXT NOT NULL,
                feito        INTEGER NOT NULL DEFAULT 0,
                FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
                UNIQUE(usuario_id, data, tarefa_id)
            );

            -- Tabela de remédios cadastrados
            CREATE TABLE IF NOT EXISTS remedios (
                id           INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario_id   INTEGER NOT NULL,
                nome         TEXT NOT NULL,
                dose         TEXT NOT NULL,
                horarios     TEXT NOT NULL,
                instrucoes   TEXT,
                ativo        INTEGER DEFAULT 1,
                FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
            );

            -- Tabela do diário de saúde
            CREATE TABLE IF NOT EXISTS diario (
                id           INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario_id   INTEGER NOT NULL,
                data         TEXT NOT NULL,
                humor        INTEGER,
                apetite      INTEGER,
                mobilidade   INTEGER,
                sono         REAL,
                dor          INTEGER,
                observacao   TEXT,
                FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
                UNIQUE(usuario_id, data)
            );

            -- Tabela de resultados do CuidaScore
            CREATE TABLE IF NOT EXISTS scores (
                id           INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario_id   INTEGER NOT NULL,
                data         TEXT NOT NULL,
                pontuacao    REAL NOT NULL,
                nivel        TEXT NOT NULL,
                FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
            );
        """)


def get_db():
    """
    Retorna a conexão com o banco para a requisição atual.
    Flask armazena em 'g' — objeto de contexto da requisição.
    """
    if "db" not in g:
        g.db = sqlite3.connect(BANCO_PATH)
        # row_factory permite acessar colunas pelo nome: row["nome"]
        g.db.row_factory = sqlite3.Row
    return g.db


def fechar_db(e=None):
    """Fecha a conexão ao final de cada requisição."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def consultar(sql, params=()):
    """
    Executa uma consulta SELECT e retorna todos os resultados.

    Parâmetros:
        sql:    string SQL com ? para parâmetros
        params: tupla com os valores

    Exemplo:
        consultar("SELECT * FROM usuarios WHERE id = ?", (1,))
    """
    db = get_db()
    return db.execute(sql, params).fetchall()


def consultar_um(sql, params=()):
    """Igual a consultar(), mas retorna apenas o primeiro resultado."""
    db = get_db()
    return db.execute(sql, params).fetchone()


def executar(sql, params=()):
    """
    Executa INSERT, UPDATE ou DELETE e faz commit.

    Retorna o id do último registro inserido (útil para INSERTs).
    """
    db = get_db()
    cursor = db.execute(sql, params)
    db.commit()
    return cursor.lastrowid
