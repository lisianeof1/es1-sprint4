"""Acesso ao banco SQLite único do sistema integrado.

O caminho do arquivo vem da variável de ambiente IMPULSO_DB — a MESMA que os módulos
model/db.py da AL.06 e do RE.02 já leem. Assim todas as US gravam e leem no mesmo arquivo.
"""
import os
import sqlite3
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SCHEMA = Path(__file__).resolve().parent / "schema.sql"


def caminho_banco() -> Path:
    return Path(os.environ["IMPULSO_DB"])


def conectar(check_same_thread=True):
    con = sqlite3.connect(caminho_banco(), check_same_thread=check_same_thread)
    con.row_factory = sqlite3.Row
    return con


def consultar(sql, params=()):
    con = conectar()
    try:
        return con.execute(sql, params).fetchall()
    finally:
        con.close()


def consultar_um(sql, params=()):
    linhas = consultar(sql, params)
    return linhas[0] if linhas else None


def executar(sql, params=()):
    """INSERT/UPDATE/DELETE em transação própria; devolve o id da linha inserida."""
    con = conectar()
    try:
        with con:
            return con.execute(sql, params).lastrowid
    finally:
        con.close()


def inicializar(recriar=False):
    """Cria as tabelas e, se o banco estiver vazio, carrega os dados de exemplo."""
    from nucleo.seed import popular

    caminho = caminho_banco()
    caminho.parent.mkdir(parents=True, exist_ok=True)
    if recriar and caminho.exists():
        caminho.unlink()
    con = conectar()
    try:
        con.executescript(SCHEMA.read_text(encoding="utf-8"))
        if con.execute("SELECT COUNT(*) FROM usuario").fetchone()[0] == 0:
            with con:
                popular(con)
    finally:
        con.close()
