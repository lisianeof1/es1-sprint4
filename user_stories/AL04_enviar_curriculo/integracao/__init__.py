"""Liga a AL.04 (enviar currículo) ao sistema integrado.

Tudo da US é usado como está: CurriculoView, CurriculoController, Curriculo, EmpresaDAO e
CurriculoDAO. A CurriculoView recebe um destino para as mensagens (`saida`) — em vez do print,
as mensagens vão para uma lista que a página mostra (o protótipo web da própria AL.04,
demo/servidor_web.py, fazia o mesmo).

Os DAOs recebem uma conexão com o banco único; as colunas que eles usam (empresa.id,
empresa.status, empresa.publicada, curriculo.aluno_id...) existem no schema unificado.

Como a confirmação de substituição (RN-4) acontece numa segunda requisição, cada aluno tem a
sua View/Controller guardados entre requisições (igual a AL.06 faz com AgendamentoView).
Rotas: /aluno/<idAluno>/estande/<idEstande>/curriculo/  (GET, POST enviar, POST confirmar)
"""
import uuid
from pathlib import Path

from flask import Blueprint, abort, render_template, request
from werkzeug.utils import secure_filename

from nucleo.db import RAIZ, conectar, consultar_um
from nucleo.web import exigir_feira_em_andamento, usuario_logado

from .us import Aluno, CurriculoController, CurriculoDAO, CurriculoView, EmpresaDAO, File

PASTA_CURRICULOS = RAIZ / "dados" / "uploads" / "curriculos"
MSG_CONFIRMAR = "Você já enviou. Deseja substituir?"

bp = Blueprint("al04", __name__, url_prefix="/aluno/<int:idAluno>/estande/<int:idEstande>/curriculo")


class _SessaoAluno:
    """View + Controller da AL.04 de um aluno, mantidos entre requisições."""

    def __init__(self, usuario):
        self.mensagens = []
        self.conexao = conectar(check_same_thread=False)
        self.curriculo_dao = CurriculoDAO(self.conexao)
        aluno = Aluno(usuario["id_usuario"], usuario["nome"], usuario["email"])
        self.view = CurriculoView(aluno, saida=self.mensagens.append)
        CurriculoController(self.view, self.curriculo_dao, EmpresaDAO(self.conexao))  # liga-se à view
        self.arquivo_pendente = None      # arquivo novo esperando a confirmação de substituição
        self.arquivo_antigo = None        # arquivo que será trocado se o aluno confirmar


_sessoes = {}


def _sessao(id_aluno):
    if id_aluno not in _sessoes:
        _sessoes[id_aluno] = _SessaoAluno(usuario_logado())
    return _sessoes[id_aluno]


def _empresa_do_estande(id_estande):
    e = consultar_um("""SELECT e.id_empresa, e.nome FROM estande s JOIN empresa e ON e.id_empresa = s.id_empresa
                        WHERE s.id_estande = ?""", (id_estande,))
    if e is None:
        abort(404)
    return e


def _apagar(caminho):
    if caminho:
        Path(caminho).unlink(missing_ok=True)


@bp.before_request
def _feira_em_andamento():                       # PC-3: a feira deve estar "Em andamento"
    return exigir_feira_em_andamento(request.view_args["idEstande"])


def _pagina(idAluno, idEstande):
    s = _sessao(idAluno)
    empresa = _empresa_do_estande(idEstande)
    return render_template("al04_enviar_curriculo.html", idAluno=idAluno, idEstande=idEstande,
                           empresa=empresa, mensagens=list(s.mensagens),
                           aguardando_confirmacao=s.arquivo_pendente is not None,
                           atual=s.curriculo_dao.buscar_por_aluno_empresa(idAluno, empresa["id_empresa"]))


@bp.get("/")
def acessar(idAluno, idEstande):                 # aluno clica em "Enviar currículo" no estande
    s = _sessao(idAluno)
    s.mensagens.clear()
    _apagar(s.arquivo_pendente)                  # saiu da tela sem responder: descarta (UC.07 FA-3)
    s.arquivo_pendente = None
    return _pagina(idAluno, idEstande)


@bp.post("/")
def enviar(idAluno, idEstande):                  # aluno seleciona o PDF e clica em "Enviar"
    s = _sessao(idAluno)
    empresa = _empresa_do_estande(idEstande)
    s.mensagens.clear()
    _apagar(s.arquivo_pendente)
    s.arquivo_pendente = None

    enviado = request.files.get("arquivo")
    destino = None
    if enviado is not None and enviado.filename:
        PASTA_CURRICULOS.mkdir(parents=True, exist_ok=True)
        destino = PASTA_CURRICULOS / f"{idAluno}_{uuid.uuid4().hex[:8]}_{secure_filename(enviado.filename) or 'arquivo'}"
        enviado.save(destino)
        arquivo = File(enviado.filename, destino.stat().st_size, str(destino))
    else:
        arquivo = File("", 0)                    # nada selecionado: a validação da US recusa (RN-1)

    anterior = s.curriculo_dao.buscar_por_aluno_empresa(idAluno, empresa["id_empresa"])
    s.view.clicar_enviar(empresa["id_empresa"], arquivo)          # clicarEnviar(idEmpresa, arquivo)

    if MSG_CONFIRMAR in s.mensagens:             # RN-4: já existe currículo -> pede confirmação
        s.arquivo_pendente = destino
        s.arquivo_antigo = anterior.caminho_arquivo if anterior else None
    elif not any("sucesso" in m for m in s.mensagens):
        _apagar(destino)                         # recusado: não guarda o arquivo
    return _pagina(idAluno, idEstande)


@bp.post("/confirmar")
def confirmar(idAluno, idEstande):               # aluno responde "Substituir" / "Manter o anterior"
    s = _sessao(idAluno)
    s.mensagens.clear()
    sim = request.form.get("confirmar") == "sim"
    s.view.responder_confirmacao(sim)            # responderConfirmacao(confirmar)
    _apagar(s.arquivo_antigo if sim else s.arquivo_pendente)
    s.arquivo_pendente = s.arquivo_antigo = None
    return _pagina(idAluno, idEstande)


def registrar(app):
    app.register_blueprint(bp)
