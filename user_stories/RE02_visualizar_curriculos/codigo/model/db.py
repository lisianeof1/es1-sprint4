"""Acesso ao SQLite (infraestrutura compartilhada pelos DAOs)."""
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
    con = conectar()
    try:
        with con:
            con.execute(sql, params)
    finally:
        con.close()


def inicializar():
    """Cria as tabelas e, se o banco estiver vazio, carrega os dados de exemplo."""
    con = conectar()
    try:
        con.executescript((BASE / "schema.sql").read_text(encoding="utf-8"))
        if con.execute("SELECT COUNT(*) FROM representante").fetchone()[0] == 0:
            con.executescript((BASE / "seed.sql").read_text(encoding="utf-8"))
    finally:
        con.close()
