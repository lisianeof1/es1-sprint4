"""Liga o RE.01 (cadastrar empresa) ao sistema integrado.

  us.py ................... carrega as classes da US (../codigo) sem alterá-las
  persistencia_sqlite.py .. FeiraDAO, EmpresaDAO e RepresentanteDAO gravando no banco único
  tela_web.py ............. CadastroEmpresaView em versão web
  templates/ .............. página da tela
Rotas: GET/POST /representante/empresa/
"""
from flask import Blueprint, render_template, request

from nucleo.db import consultar
from nucleo.web import representante_do_usuario, usuario_logado

from .persistencia_sqlite import EmpresaDAOSQLite, FeiraDAOSQLite, RepresentanteDAOSQLite
from .tela_web import CadastroEmpresaViewWeb
from .us import CadastroEmpresaController

bp = Blueprint("re01", __name__, url_prefix="/representante/empresa")


def _tela(usuario, formulario=None, arquivos=None):
    controller = CadastroEmpresaController(FeiraDAOSQLite(), EmpresaDAOSQLite(),
                                           RepresentanteDAOSQLite(usuario["id_usuario"]))
    return CadastroEmpresaViewWeb(controller, formulario, arquivos,
                                  {"nome": usuario["nome"], "email": usuario["email"]})


def _situacao(rep, mensagem=None):
    """Depois de cadastrada, a página mostra a situação do estande (uma empresa por representante)."""
    vagas = consultar("SELECT titulo, modalidade FROM vaga WHERE id_estande = ?", (rep["id_estande"],))
    feira = consultar("SELECT nome FROM feira WHERE id_feira = ?", (rep["id_feira"],))
    return render_template("re01_situacao.html", rep=rep, vagas=vagas, mensagem=mensagem,
                           feira=feira[0]["nome"] if feira else "—")


@bp.get("/")
def acessar():                                   # 1: acessa "Cadastrar empresa na feira"
    usuario = usuario_logado()
    rep = representante_do_usuario(usuario["id_usuario"])
    if rep is not None:
        return _situacao(rep)
    tela = _tela(usuario)
    tela.acessar_cadastro()                      # 1.1 listarFeirasDisponiveis -> 1.2 exibirFeiras -> 1.3
    return tela.renderizar()


@bp.post("/")
def enviar():                                    # 2: preenche o formulário e envia
    usuario = usuario_logado()
    if representante_do_usuario(usuario["id_usuario"]) is not None:
        return acessar()
    tela = _tela(usuario, request.form, request.files)
    tela.acessar_cadastro()                      # lista as feiras e lê o formulário (1.1 a 1.3)
    tela.enviar_cadastro()                       # 2.1 cadastrarEmpresa(...) -> 2.2 / 2.3
    if tela.erros:
        return tela.renderizar()
    tela.gravar_arquivos()
    return _situacao(representante_do_usuario(usuario["id_usuario"]), tela.mensagem)


def registrar(app):
    app.register_blueprint(bp)
