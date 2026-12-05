from flask import abort, render_template


class TelaCandidatos:
    """Boundary do RE.02. Uma instância por requisição; guarda o estado exibido no template."""

    def __init__(self, controller, idRepresentante=None):
        self.controller = controller
        self.idRepresentante = idRepresentante
        self.candidatos = []
        self.selecionado = None
        self.modo = None            # None | "perfil" | "curriculo"
        self.mensagem = None        # (nivel, texto)

    def _renderizar(self):
        return render_template("candidatos.html", tela=self)

    def acessarCandidatos(self, idRepresentante):
        self.idRepresentante = idRepresentante
        candidatos = self.controller.carregarCandidatos(idRepresentante)
        return self.exibirCandidatos(candidatos) if candidatos else self.exibirSemCandidatos()

    def exibirCandidatos(self, candidatos):
        self.candidatos = candidatos
        return self._renderizar()

    def exibirSemCandidatos(self):
        self.candidatos = []
        return self._renderizar()

    def selecionarCandidato(self, idAluno):
        self.candidatos = self.controller.carregarCandidatos(self.idRepresentante)
        if idAluno not in [c.idAluno for c in self.candidatos]:
            abort(404)              # aluno não enviou currículo para esta empresa
        self.selecionado = self.controller.consultarCandidato(idAluno)

    def exibirPerfil(self, candidato):
        self.selecionado, self.modo = candidato, "perfil"
        return self._renderizar()

    def exibirCurriculo(self, candidato):
        self.selecionado, self.modo = candidato, "curriculo"
        return self._renderizar()

    def solicitarInteresse(self, tipo):
        try:
            self.controller.registrarInteresse(self.idRepresentante, self.selecionado.idAluno, tipo)
        except ValueError:
            self.mensagem = ("erro", "Escolha uma opção: marcar reunião ou entrar em contato.")
            return self._renderizar()
        return self.exibirConfirmacao(tipo)

    def exibirConfirmacao(self, tipo="REUNIAO"):
        acao = "Reunião solicitada" if tipo == "REUNIAO" else "Pedido de contato registrado"
        self.mensagem = ("ok", f"{acao} para {self.selecionado.nome}.")
        return self._renderizar()
