"""«view» CriarFeiraView na web.

A CriarFeiraView original é de linha de comando (print/input). Esta subclasse mantém os
mesmos métodos e a mesma sequência do diagrama; muda apenas de onde vêm os dados
(formulário HTML em vez de input()) e para onde vão as mensagens (página em vez de print()).
"""
from datetime import datetime

from flask import render_template

from .us import CriarFeiraView, DadosNovaFeira


def _ler_data_hora(texto):
    """Campo <input type="datetime-local"> -> datetime. Inválido vira None, e a Feira reporta o erro."""
    try:
        return datetime.fromisoformat((texto or "").strip())
    except ValueError:
        return None


class CriarFeiraViewWeb(CriarFeiraView):

    def __init__(self, controller, organizador, formulario=None):
        super().__init__(controller, organizador)
        self.formulario = formulario or {}
        self.mensagem = None
        self.erros = []
        self.feiras = []

    def exibir_formulario(self):                                  # 1.1 exibirFormulario()
        return render_template("of03_criar_feira.html", tela=self)

    def enviar_formulario(self):                                  # 2 preenche e envia
        f = self.formulario
        dados = DadosNovaFeira(nome=f.get("nome"),
                               data_hora_inicio=_ler_data_hora(f.get("inicio")),
                               data_hora_termino=_ler_data_hora(f.get("termino")))
        erros = self._controller.criar_feira(dados, self._organizador)   # 2.1 criarFeira(dados, organizador)
        if not erros:
            self.exibir_mensagem("Feira criada com sucesso")      # 2.2
            self.formulario = {}
        else:
            self.exibir_erros(erros)                              # 2.3

    def exibir_mensagem(self, msg):
        self.mensagem = msg

    def exibir_erros(self, erros):
        self.erros = list(erros)
