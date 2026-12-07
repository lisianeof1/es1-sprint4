"""Rotas Flask do RE.02 (ligam as requisições HTTP aos métodos da TelaCandidatos)."""
from flask import Blueprint, request

from controller.candidatos_controller import CandidatosController
from view.tela_candidatos import TelaCandidatos

bp = Blueprint("re02", __name__, url_prefix="/representante/<int:idRepresentante>/candidatos")
controller = CandidatosController()


@bp.get("/")
def acessar(idRepresentante):
    return TelaCandidatos(controller, idRepresentante).acessarCandidatos(idRepresentante)


@bp.get("/<int:idAluno>")
def selecionar(idRepresentante, idAluno):
    tela = TelaCandidatos(controller, idRepresentante)
    tela.selecionarCandidato(idAluno)
    ver = request.args.get("ver")
    if ver == "perfil":
        return tela.exibirPerfil(tela.selecionado)
    if ver == "curriculo":
        return tela.exibirCurriculo(tela.selecionado)
    return tela.exibirCandidatos(tela.candidatos)


@bp.post("/<int:idAluno>/interesse")
def interesse(idRepresentante, idAluno):
    tela = TelaCandidatos(controller, idRepresentante)
    tela.selecionarCandidato(idAluno)
    return tela.solicitarInteresse(request.form.get("tipo"))
