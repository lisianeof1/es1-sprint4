from flask import render_template


class AgendamentoView:
    """«view» AgendamentoView (AL.06).
    Uma tela aberta por aluno: guarda o estado exibido (horários, horário escolhido, mensagem)."""

    def __init__(self, controller, alunoLogado):
        self.controller = controller        # -controller: AgendamentoController
        self.alunoLogado = alunoLogado      # -alunoLogado: Aluno
        self.nomeEmpresa = ""               # estado exibido na tela
        self.idEstande = None
        self.horarios = []
        self.idHorarioSelecionado = None
        self.mensagem = None
        self.sucesso = False

    def exibirHorarios(self, horarios):
        self.horarios = horarios
        self.mensagem = None
        self.sucesso = False
        return self._renderizar()

    def confirmar(self):
        ok = self.controller.solicitarBatePapo(self.alunoLogado, self.idHorarioSelecionado)    # 2.2
        self.horarios = []                  # a lista mostrada antes não vale mais
        if ok:                                                                                 # [disponivel]
            self.sucesso = True
            return self.exibirMensagem("Solicitação de bate-papo enviada com sucesso")         # 2.3
        self.sucesso = False                                                                   # [!disponivel]
        return self.exibirMensagem("O horário selecionado não está mais disponível")           # 2.4

    def exibirMensagem(self, msg):
        self.mensagem = msg
        return self._renderizar()

    def _renderizar(self):
        return render_template("agendamento.html", tela=self)
