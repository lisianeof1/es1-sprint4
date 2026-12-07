"""Liga o RE.02 (visualizar currículos e perfis) ao sistema integrado.

O código da US (pasta ../codigo) já é web (Flask): rotas_re02.py + TelaCandidatos +
CandidatosController + ServicoCandidatos + CandidatoDAO. O CandidatoDAO usa o model/db.py
da própria US (variável IMPULSO_DB -> banco único) e lê a tabela `curriculo` que a AL.04
grava: é assim que o currículo enviado pelo aluno chega ao representante (AL.04 RN-3).

Acrescentado aqui (sem mexer na US): a pré-condição PC-3 "o evento deve estar Em andamento".
"""
from pathlib import Path

from flask import request

from nucleo.carregador import carregar_us
from nucleo.db import consultar_um
from nucleo.web import aviso, exigir_feira_em_andamento

CODIGO = Path(__file__).resolve().parent.parent / "codigo"

US = carregar_us(CODIGO, "view.rotas_re02")
bp = US.view_rotas_re02.bp            # rotas: /representante/<idRepresentante>/candidatos/...


@bp.before_request
def _evento_em_andamento():
    estande = consultar_um("""SELECT s.id_estande FROM representante r
                              JOIN estande s ON s.id_empresa = r.id_empresa
                              WHERE r.id_representante = ? ORDER BY s.id_estande DESC LIMIT 1""",
                           (request.view_args["idRepresentante"],))
    if estande is None:
        return aviso("Sem estande", "Sua empresa ainda não tem estande em nenhuma feira (RE.01).", 403)
    return exigir_feira_em_andamento(estande["id_estande"])


def registrar(app):
    app.register_blueprint(bp)
