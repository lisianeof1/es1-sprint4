"""Liga a OF.03 (criar feira) ao sistema integrado.

  us.py ................... carrega as classes da US (../codigo) sem alterá-las
  persistencia_sqlite.py .. FeiraDAO e RegistroOperacaoDAO gravando no banco único
  tela_web.py ............. CriarFeiraView em versão web (formulário HTML)
  templates/ .............. página da tela
Rotas: GET/POST /organizador/feiras/
"""
from flask import Blueprint, request

from nucleo.web import usuario_logado

from .persistencia_sqlite import FeiraDAOSQLite, RegistroOperacaoDAOSQLite
from .tela_web import CriarFeiraViewWeb
from .us import CriarFeiraController, Organizador

bp = Blueprint("of03", __name__, url_prefix="/organizador/feiras")


def _tela(formulario=None):
    usuario = usuario_logado()
    organizador = Organizador(usuario["id_usuario"], usuario["nome"])     # organizador autenticado (U.02)
    controller = CriarFeiraController(FeiraDAOSQLite(), RegistroOperacaoDAOSQLite())
    return CriarFeiraViewWeb(controller, organizador, formulario)


@bp.get("/")
def acessar():                                   # 1: acessa "Criar feira"
    tela = _tela()
    tela.feiras = FeiraDAOSQLite().listar()
    return tela.exibir_formulario()              # 1.1


@bp.post("/")
def enviar():                                    # 2: preenche nome, início e término e envia
    tela = _tela(request.form)
    tela.enviar_formulario()                     # 2.1 -> 2.2 / 2.3
    tela.feiras = FeiraDAOSQLite().listar()
    return tela.exibir_formulario()


def registrar(app):
    app.register_blueprint(bp)
