from model.servico_candidatos import ServicoCandidatos


class CandidatosController:
    """Recebe as solicitações da View e delega ao serviço."""

    def __init__(self, servico=None):
        self.servico = servico or ServicoCandidatos()

    def carregarCandidatos(self, idRepresentante):
        return self.servico.listarCandidatos(idRepresentante)

    def consultarCandidato(self, idAluno):
        return self.servico.consultarCandidato(idAluno)

    def registrarInteresse(self, idRepresentante, idAluno, tipo):
        self.servico.registrarInteresse(idRepresentante, idAluno, tipo)
