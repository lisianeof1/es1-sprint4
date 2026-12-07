from model.candidato_dao import CandidatoDAO


class ServicoCandidatos:
    TIPOS_INTERESSE = ("REUNIAO", "CONTATO")   # "Marcar reunião" / "Entrar em contato"

    def __init__(self, dao=None):
        self.dao = dao or CandidatoDAO()

    def listarCandidatos(self, idRepresentante):
        candidatos = self.dao.listarCandidatosPorEmpresa(idRepresentante)
        vagas = self.dao.listarVagasPorEmpresa(idRepresentante)
        return self.ordenaPorCompatibilidade(candidatos, vagas)

    def ordenaPorCompatibilidade(self, candidatos, vagas):
        """Compatibilidade = % dos requisitos das vagas cobertos por habilidades,
        áreas de interesse ou curso do candidato. Ordem decrescente (empate: nome)."""
        requisitos = {r.casefold() for v in vagas for r in v.requisitos}
        for c in candidatos:
            perfil = {t.casefold() for t in c.habilidades + c.areasInteresse + [c.curso]}
            c.compatibilidade = round(100 * len(requisitos & perfil) / len(requisitos)) if requisitos else 0
        return sorted(candidatos, key=lambda c: (-c.compatibilidade, c.nome))

    def consultarCandidato(self, idAluno):
        return self.dao.buscarCandidato(idAluno)

    def registrarInteresse(self, idRepresentante, idAluno, tipo):
        if tipo not in self.TIPOS_INTERESSE:
            raise ValueError(f"Tipo de interesse inválido: {tipo}")
        self.dao.salvarInteresse(idRepresentante, idAluno, tipo)
