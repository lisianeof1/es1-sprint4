"""Liga a AL.06 (agendar bate-papo) ao sistema integrado.

O código da US (pasta ../codigo) já é web (Flask): rotas_al06.py + AgendamentoView +
AgendamentoController + DAOs. Os DAOs usam o model/db.py da própria US, que lê a variável
IMPULSO_DB -> gravam no banco único. As tabelas horario, solicitacao_bate_papo e contato do
banco único são idênticas às do schema.sql da US.

Acrescentado aqui (sem mexer na US): a pré-condição PC-3 "a feira deve estar Em andamento",
verificada antes de qualquer rota da AL.06.
"""
from pathlib import Path

from flask import request

from nucleo.carregador import carregar_us
from nucleo.web import exigir_feira_em_andamento

CODIGO = Path(__file__).resolve().parent.parent / "codigo"

US = carregar_us(CODIGO, "view.rotas_al06")
rotas = US.view_rotas_al06            # rotas: /aluno/<idAluno>/estande/<idEstande>/agendar/
bp = rotas.bp


@bp.before_request
def _feira_em_andamento():
    return exigir_feira_em_andamento(request.view_args["idEstande"])


def registrar(app):
    app.register_blueprint(bp)
