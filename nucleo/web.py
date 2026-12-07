"""Peças web compartilhadas: quem está logado, controle de acesso, menu por perfil e
verificação das pré-condições comuns (ex.: "a feira deve estar Em andamento").

Nada aqui implementa regra de user story; é a "cola" que permite navegar entre elas.
"""
from datetime import datetime

from flask import redirect, render_template, request, session, url_for

from nucleo.db import consultar_um

CHAVE_SESSAO = "id_usuario"      # mesma chave usada pela classe Sessao da U.02


# --- quem está logado -------------------------------------------------------------------
def usuario_logado():
    id_usuario = session.get(CHAVE_SESSAO)
    if id_usuario is None:
        return None
    return consultar_um("SELECT id_usuario, nome, email, tipo_perfil FROM usuario WHERE id_usuario = ?",
                        (id_usuario,))


def representante_do_usuario(id_usuario):
    """Linha do representante (e da empresa/estande) ligada à conta, ou None se ainda não cadastrou empresa."""
    return consultar_um(
        """SELECT r.id_representante, r.id_empresa, e.nome AS empresa, s.id_estande, s.status, s.publicado,
                  s.motivo_rejeicao, s.id_feira
           FROM representante r JOIN empresa e ON e.id_empresa = r.id_empresa
           LEFT JOIN estande s ON s.id_empresa = r.id_empresa
           WHERE r.id_usuario = ? ORDER BY s.id_estande DESC LIMIT 1""", (id_usuario,))


# --- feira ------------------------------------------------------------------------------
def status_feira(inicio_iso, termino_iso, agora=None):
    """Mesma regra de Feira.atualizar_status (OF.03 RN-2), para checar pré-condições."""
    agora = agora or datetime.now()
    if agora < datetime.fromisoformat(inicio_iso):
        return "Agendada"
    if agora < datetime.fromisoformat(termino_iso):
        return "Em andamento"
    return "Encerrada"


def feira_do_estande(id_estande):
    f = consultar_um("""SELECT f.* FROM estande s JOIN feira f ON f.id_feira = s.id_feira
                        WHERE s.id_estande = ?""", (id_estande,))
    if f is None:
        return None
    return {**dict(f), "status_atual": status_feira(f["data_hora_inicio"], f["data_hora_termino"])}


def exigir_feira_em_andamento(id_estande):
    """Pré-condição de AL.04, AL.06 e RE.02. Devolve uma página de aviso, ou None se estiver ok."""
    feira = feira_do_estande(id_estande)
    if feira is None:
        return aviso("Estande não encontrado", "Este estande não está vinculado a nenhuma feira.", 404)
    if feira["status_atual"] != "Em andamento":
        inicio = datetime.fromisoformat(feira["data_hora_inicio"]).strftime("%d/%m/%Y %H:%M")
        termino = datetime.fromisoformat(feira["data_hora_termino"]).strftime("%d/%m/%Y %H:%M")
        return aviso("Feira fora do período",
                     f"A feira “{feira['nome']}” está {feira['status_atual']}. Ela acontece de {inicio} a "
                     f"{termino}; esta funcionalidade só fica disponível enquanto ela estiver Em andamento.", 403)
    return None


# --- páginas genéricas ---------------------------------------------------------------------
def aviso(titulo, texto, codigo=200):
    return render_template("aviso.html", titulo=titulo, texto=texto), codigo


# --- controle de acesso (RNF-04) -------------------------------------------------------------
PUBLICOS = {"static", "home", "login.acessar", "login.entrar", "login.sair"}
PERFIL_POR_PREFIXO = {
    "/aluno/": {"ALUNO"},
    "/representante/": {"REPRESENTANTE_EMPRESA"},
    "/organizador/": {"ORGANIZADOR_FEIRA", "ADMINISTRADOR"},
}


def verificar_acesso():
    """before_request: exige login e impede que um perfil use telas de outro (ou de outra pessoa)."""
    if request.endpoint is None or request.endpoint in PUBLICOS:
        return None
    usuario = usuario_logado()
    if usuario is None:
        return redirect(url_for("login.acessar"))

    for prefixo, perfis in PERFIL_POR_PREFIXO.items():
        if request.path.startswith(prefixo) and usuario["tipo_perfil"] not in perfis:
            return aviso("Acesso negado", "Esta tela é de outro perfil de usuário.", 403)

    args = request.view_args or {}
    if request.path.startswith("/aluno/") and args.get("idAluno") != usuario["id_usuario"]:
        return aviso("Acesso negado", "Você só pode acessar as suas próprias telas de aluno.", 403)
    if "idRepresentante" in args:
        rep = representante_do_usuario(usuario["id_usuario"])
        if rep is None or rep["id_representante"] != args["idRepresentante"]:
            return aviso("Acesso negado", "Você só pode acessar as telas da sua empresa.", 403)
    return None


# --- menu e painel por perfil ---------------------------------------------------------------
def _item(codigo, titulo, url, descricao, apoio=False):
    return {"codigo": codigo, "titulo": titulo, "url": url, "descricao": descricao, "apoio": apoio}


def montar_menu(usuario):
    if usuario is None:
        return [], None
    perfil, uid = usuario["tipo_perfil"], usuario["id_usuario"]
    situacao = None
    if perfil == "ALUNO":
        itens = [
            _item("AL.01", "Estandes da feira", url_for("estandes", idAluno=uid),
                  "Veja as empresas aprovadas e escolha uma.", apoio=True),
            _item("AL.04", "Enviar currículo", url_for("estandes", idAluno=uid),
                  "Escolha um estande e clique em “Enviar currículo”."),
            _item("AL.06", "Agendar bate-papo", url_for("estandes", idAluno=uid),
                  "Escolha um estande e clique em “Agendar bate-papo”."),
        ]
    elif perfil == "REPRESENTANTE_EMPRESA":
        rep = representante_do_usuario(uid)
        itens = [_item("RE.01", "Cadastrar empresa", url_for("re01.acessar"),
                       "Cadastre a empresa e o estande virtual em uma feira.")]
        if rep is not None:
            situacao = rep
            itens += [
                _item("RE.02", "Currículos e perfis", url_for("re02.acessar", idRepresentante=rep["id_representante"]),
                      "Candidatos que enviaram currículo, ordenados por compatibilidade."),
                _item("apoio", "Horários de bate-papo",
                      url_for("horarios.listar", idRepresentante=rep["id_representante"]),
                      "Horários que os alunos podem solicitar (pré-condição da AL.06).", apoio=True),
            ]
    elif perfil in ("ORGANIZADOR_FEIRA", "ADMINISTRADOR"):
        itens = [
            _item("OF.03", "Criar feira", url_for("of03.acessar"), "Defina nome, início e término da feira."),
            _item("OF.01", "Aprovar cadastros", url_for("aprovacao.listar"),
                  "Aprove os estandes cadastrados no RE.01 (pré-condição de AL.04/AL.06).", apoio=True),
        ]
    else:
        itens = []
    return itens, situacao


def contexto_templates():
    """context_processor: disponibiliza usuário logado e menu em todos os templates."""
    usuario = usuario_logado()
    menu, situacao = montar_menu(usuario)
    return {"usuario_logado": usuario, "menu": menu, "situacao_representante": situacao}
