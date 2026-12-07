"""Camada de persistência (SQLite): EmpresaDAO e CurriculoDAO.

A tabela `curriculo` é a mesma que o RE.02 (lista de currículos recebidos) consulta:
é assim que o RN-3 do AL.04 ("disponibilizar o currículo ao representante") é atendido.
A tabela `empresa` pertence ao RE.01/OF.01; aqui ela só é lida.
"""

from __future__ import annotations

import sqlite3
from datetime import datetime
from typing import Optional

from model.model import Curriculo, Empresa, File


def criar_tabelas(conexao: sqlite3.Connection) -> None:
    with conexao:
        conexao.execute("""
            CREATE TABLE IF NOT EXISTS empresa (
                id        INTEGER PRIMARY KEY,
                nome      TEXT    NOT NULL,
                status    TEXT    NOT NULL,   -- PENDENTE_APROVACAO | APROVADO | REJEITADO
                publicada INTEGER NOT NULL    -- estande publicado (0/1)
            )""")
        conexao.execute("""
            CREATE TABLE IF NOT EXISTS curriculo (
                id              INTEGER PRIMARY KEY AUTOINCREMENT,
                aluno_id        INTEGER NOT NULL,
                empresa_id      INTEGER NOT NULL REFERENCES empresa(id),
                nome_arquivo    TEXT    NOT NULL,
                caminho_arquivo TEXT    NOT NULL,
                formato         TEXT    NOT NULL,
                tamanho_bytes   INTEGER NOT NULL,
                data_hora_envio TEXT    NOT NULL,
                UNIQUE (aluno_id, empresa_id)  -- no máximo um currículo por aluno/empresa (RN-4, RN-12)
            )""")


class EmpresaDAO:
    def __init__(self, conexao: sqlite3.Connection):
        self.__conexao = conexao

    def buscar_por_id(self, id_empresa: int) -> Optional[Empresa]:
        linha = self.__conexao.execute(
            "SELECT id, nome, status, publicada FROM empresa WHERE id = ?", (id_empresa,)
        ).fetchone()
        if linha is None:
            return None
        return Empresa(linha[0], linha[1], linha[2], bool(linha[3]))


class CurriculoDAO:
    def __init__(self, conexao: sqlite3.Connection):
        self.__conexao = conexao

    def buscar_por_aluno_empresa(self, id_aluno: int, id_empresa: int) -> Optional[Curriculo]:
        linha = self.__conexao.execute(
            "SELECT id, nome_arquivo, caminho_arquivo, tamanho_bytes, data_hora_envio "
            "FROM curriculo WHERE aluno_id = ? AND empresa_id = ?", (id_aluno, id_empresa)
        ).fetchone()
        if linha is None:
            return None
        curriculo = Curriculo(File(linha[1], linha[3], linha[2]),
                              datetime.fromisoformat(linha[4]))
        curriculo.id = linha[0]
        curriculo.id_aluno = id_aluno
        curriculo.id_empresa = id_empresa
        return curriculo

    def salvar(self, curriculo: Curriculo) -> None:
        with self.__conexao:  # transação: tudo ou nada (RN-12)
            cursor = self.__conexao.execute(
                "INSERT INTO curriculo (aluno_id, empresa_id, nome_arquivo, caminho_arquivo, "
                "formato, tamanho_bytes, data_hora_envio) VALUES (?, ?, ?, ?, ?, ?, ?)",
                self.__valores(curriculo))
            curriculo.id = cursor.lastrowid

    def substituir(self, curriculo: Curriculo) -> None:
        with self.__conexao:
            self.__conexao.execute(
                "UPDATE curriculo SET nome_arquivo = ?, caminho_arquivo = ?, formato = ?, "
                "tamanho_bytes = ?, data_hora_envio = ? WHERE aluno_id = ? AND empresa_id = ?",
                (curriculo.nome_arquivo, curriculo.caminho_arquivo, curriculo.formato,
                 curriculo.tamanho_bytes, curriculo.data_hora_envio.isoformat(),
                 curriculo.id_aluno, curriculo.id_empresa))
            curriculo.id = self.__conexao.execute(
                "SELECT id FROM curriculo WHERE aluno_id = ? AND empresa_id = ?",
                (curriculo.id_aluno, curriculo.id_empresa)).fetchone()[0]

    @staticmethod
    def __valores(c: Curriculo) -> tuple:
        return (c.id_aluno, c.id_empresa, c.nome_arquivo, c.caminho_arquivo, c.formato,
                c.tamanho_bytes, c.data_hora_envio.isoformat())