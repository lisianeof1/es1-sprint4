"""Rotas Flask da AL.06: recebem as ações do aluno (mensagens 1 e 2 do diagrama de sequência)
e fazem a AgendamentoView conversar com o AgendamentoController."""
from flask import Blueprint, abort, redirect, request, url_for

from controller.agendamento_controller import AgendamentoController
from model.db import consultar
from model.entidades import Aluno
from view.tela_agendamento import AgendamentoView

bp = Blueprint("al06", __name__, url_prefix="/aluno/<int:idAluno>/estande/<int:idEstande>/agendar")
_telas = {}   # uma AgendamentoView aberta por aluno


def _tela(idAluno):
    if idAluno not in _telas:
        # login simulado (o login real é a U.02): carrega o aluno escolhido na tela inicial
        rows = consultar("SELECT id_aluno, nome, curso FROM aluno WHERE id_aluno = ?", (idAluno,))
        if not rows:
            abort(404)
        aluno = Aluno(rows[0]["id_aluno"], rows[0]["nome"], rows[0]["curso"])
        _telas[idAluno] = AgendamentoView(AgendamentoController(), aluno)
    return _telas[idAluno]


def _nomeEmpresa(idEstande):
    rows = consultar("""SELECT e.nome FROM estande s JOIN empresa e ON e.id_empresa = s.id_empresa
                        WHERE s.id_estande = ? AND s.publicado = 1""", (idEstande,))
    if not rows:
        abort(404)
    return rows[0]["nome"]


@bp.get("/")
def acessar(idAluno, idEstande):                       # 1: acessa "Agendar bate-papo" no estande
    tela = _tela(idAluno)
    tela.nomeEmpresa, tela.idEstande = _nomeEmpresa(idEstande), idEstande
    horarios = tela.controller.listarHorariosDisponiveis(idEstande)                  # 1.1
    if horarios:                                       # [!horarios.isEmpty()]
        return tela.exibirHorarios(horarios)                                         # 1.2
    tela.horarios = []                                 # [horarios.isEmpty()]
    return tela.exibirMensagem("Não há horários disponíveis no momento")             # 1.3


@bp.post("/")
def confirmar(idAluno, idEstande):                     # 2: seleciona um horário e confirma
    tela = _tela(idAluno)
    idHorario = request.form.get("idHorario", type=int)
    horariosNaTela = {h.id for h in tela.horarios}
    if tela.idEstande != idEstande or idHorario not in horariosNaTela:
        return redirect(url_for("al06.acessar", idAluno=idAluno, idEstande=idEstande))  # volta ao passo 1
    tela.idHorarioSelecionado = idHorario
    return tela.confirmar()                                                          # 2.1
