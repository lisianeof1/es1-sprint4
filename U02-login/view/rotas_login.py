"""Rotas Flask do login (U.02)."""
from flask import Blueprint, redirect, render_template, request, session, url_for

from controller.login_controller import LoginController
from model.entidades_login import Sessao
from view.tela_login import TelaLogin

bp = Blueprint("login", __name__, url_prefix="/login")
controller = LoginController()


@bp.get("/")
def acessar():
    return TelaLogin(controller).exibirTelaLogin()


@bp.post("/")
def entrar():
    return TelaLogin(controller).preencherCredenciais(
        request.form.get("identificador"), request.form.get("senha"))


@bp.get("/painel")
def painel():
    usuario = controller.obterUsuarioLogado(Sessao(session))
    if usuario is None:
        return redirect(url_for("login.acessar"))
    return render_template("painel.html", usuario=usuario)


@bp.post("/sair")
def sair():
    controller.encerrarSessao(Sessao(session))
    return redirect(url_for("login.acessar"))
