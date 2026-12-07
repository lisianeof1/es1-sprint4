"""DAOs da OF.03 gravando no banco único.

Os DAOs originais guardam em listas na memória ("substituível por banco de dados", diz o
próprio código, e o README da OF.03 lista "trocar a persistência em memória por um banco
compartilhado" como pendência). Estas subclasses têm a MESMA interface (salvar(...)), então
o CriarFeiraController recebe-as no construtor e funciona sem nenhuma alteração.
"""
from datetime import datetime

from nucleo.db import consultar, executar

from .us import DadosNovaFeira, Feira, FeiraDAO, Organizador, RegistroOperacaoDAO


class FeiraDAOSQLite(FeiraDAO):
    def salvar(self, feira):                                      # + salvar(feira : Feira) : void
        valores = (feira.nome, feira.data_hora_inicio.isoformat(), feira.data_hora_termino.isoformat(),
                   feira.status.value if feira.status else None, feira.organizador.id)
        if feira.id is None:
            feira.id = executar("""INSERT INTO feira (nome, data_hora_inicio, data_hora_termino, status,
                                   id_organizador) VALUES (?, ?, ?, ?, ?)""", valores)
        else:
            executar("""UPDATE feira SET nome = ?, data_hora_inicio = ?, data_hora_termino = ?, status = ?,
                        id_organizador = ? WHERE id_feira = ?""", valores + (feira.id,))

    def listar(self):
        """Só para a tela mostrar as feiras já criadas (não faz parte do diagrama)."""
        feiras = []
        for r in consultar("""SELECT f.*, u.nome AS organizador FROM feira f
                              JOIN usuario u ON u.id_usuario = f.id_organizador
                              ORDER BY f.data_hora_inicio"""):
            feira = Feira(DadosNovaFeira(r["nome"], datetime.fromisoformat(r["data_hora_inicio"]),
                                         datetime.fromisoformat(r["data_hora_termino"])),
                          Organizador(r["id_organizador"], r["organizador"]))
            feira.id = r["id_feira"]
            feira.atualizar_status(datetime.now())                # status sempre conforme o período (RN-2)
            feiras.append(feira)
        return feiras


class RegistroOperacaoDAOSQLite(RegistroOperacaoDAO):
    def salvar(self, registro):                                   # + salvar(registro : RegistroOperacao) : void
        registro.id = executar(
            "INSERT INTO registro_operacao (data_hora, descricao, id_responsavel) VALUES (?, ?, ?)",
            (registro.data_hora.replace(microsecond=0).isoformat(), registro.descricao, registro.responsavel.id))
