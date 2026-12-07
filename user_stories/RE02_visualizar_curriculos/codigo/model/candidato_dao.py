from datetime import datetime

from model.db import consultar, executar
from model.entidades import Candidato, Vaga

_SELECT = """SELECT a.*, c.arquivo, c.data_envio
             FROM aluno a JOIN curriculo c ON c.id_aluno = a.id_aluno"""


def _lista(texto):
    return [t.strip() for t in texto.split(",")] if texto else []


def _candidato(r):
    return Candidato(r["id_aluno"], r["nome"], r["curso"], _lista(r["habilidades"]),
                     _lista(r["areas_interesse"]), _lista(r["badges"]), _lista(r["projetos"]),
                     r["arquivo"], datetime.fromisoformat(r["data_envio"]))


class CandidatoDAO:
    def listarCandidatosPorEmpresa(self, idRepresentante):
        """Alunos que enviaram currículo para a empresa do representante."""
        rows = consultar(_SELECT + """ JOIN representante r ON r.id_empresa = c.id_empresa
                          WHERE r.id_representante = ?""", (idRepresentante,))
        return [_candidato(r) for r in rows]

    def listarVagasPorEmpresa(self, idRepresentante):
        rows = consultar("""SELECT v.* FROM vaga v JOIN representante r ON r.id_empresa = v.id_empresa
                            WHERE r.id_representante = ?""", (idRepresentante,))
        return [Vaga(r["id_vaga"], r["titulo"], _lista(r["requisitos"])) for r in rows]

    def buscarCandidato(self, idAluno):
        """Aluno com o currículo enviado mais recente (ou None)."""
        rows = consultar(_SELECT + " WHERE a.id_aluno = ? ORDER BY c.data_envio DESC LIMIT 1", (idAluno,))
        return _candidato(rows[0]) if rows else None

    def salvarInteresse(self, idRepresentante, idAluno, tipo):
        executar("""INSERT OR IGNORE INTO interesse (id_representante, id_aluno, tipo, data)
                    VALUES (?, ?, ?, ?)""",
                 (idRepresentante, idAluno, tipo, datetime.now().isoformat(timespec="seconds")))
