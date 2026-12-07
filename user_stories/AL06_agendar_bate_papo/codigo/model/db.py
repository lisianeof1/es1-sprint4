"""Acesso ao SQLite (mesmo padrão da pasta RE02, para juntar depois)."""
import os
import sqlite3
from pathlib import Path

BASE = Path(__file__).resolve().parent
DB_PATH = Path(os.environ.get("IMPULSO_DB", BASE.parent / "impulso.db"))


def conectar():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con


def consultar(sql, params=()):
    con = conectar()
    try:
        return con.execute(sql, params).fetchall()
    finally:
        con.close()


def executar(sql, params=()):
    """Executa um INSERT/UPDATE/DELETE e devolve o id da linha inserida (quando houver)."""
    con = conectar()
    try:
        with con:
            return con.execute(sql, params).lastrowid
    finally:
        con.close()


def inicializar():
    """Cria as tabelas e, se o banco estiver vazio, carrega os dados de exemplo."""
    con = conectar()
    try:
        con.executescript((BASE / "schema.sql").read_text(encoding="utf-8"))
        if con.execute("SELECT COUNT(*) FROM aluno").fetchone()[0] == 0:
            con.executescript((BASE / "seed.sql").read_text(encoding="utf-8"))
    finally:
        con.close()
