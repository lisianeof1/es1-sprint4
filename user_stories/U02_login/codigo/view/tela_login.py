from flask import redirect, render_template, session, url_for

from model.entidades_login import Sessao


class TelaLogin:
    """Boundary do login. Uma instância por requisição."""

    def __init__(self, controller):
        self.controller = controller
        self.identificador = ""
        self.mensagem = None            # (nivel, texto)

    def exibirTelaLogin(self):
        return render_template("login.html", tela=self)

    def preencherCredenciais(self, identificador, senha):
        self.identificador = identificador or ""
        ok, erro = self.controller.realizarLogin(self.identificador, senha or "", Sessao(session))
        return self.exibirSucesso() if ok else self.exibirErro(erro)

    def exibirErro(self, mensagem):
        self.mensagem = ("erro", mensagem)
        return self.exibirTelaLogin()   # a senha nunca volta preenchida

    def exibirSucesso(self):
        return redirect(url_for("login.painel"))
