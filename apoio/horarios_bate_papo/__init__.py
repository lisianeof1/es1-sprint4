"""APOIO — horários de bate-papo do estande (pré-condição PC-5 da AL.06).

O representante cadastra os horários que os alunos podem solicitar. Um horário só pode ser
removido se não estiver reservado nem tiver pedido de bate-papo.
"""
from datetime import datetime

from flask import Blueprint, redirect, render_template, request, url_for

from nucleo.db import consultar, consultar_um, executar

bp = Blueprint("horarios", __name__, url_prefix="/representante/<int:idRepresentante>/horarios")


def _estande(idRepresentante):
    return consultar_um("""SELECT s.id_estande, s.status, e.nome FROM representante r
                           JOIN estande s ON s.id_empresa = r.id_empresa
                           JOIN empresa e ON e.id_empresa = r.id_empresa
                           WHERE r.id_representante = ? ORDER BY s.id_estande DESC LIMIT 1""", (idRepresentante,))


@bp.get("/")
def listar(idRepresentante):
    estande = _estande(idRepresentante)
    horarios = consultar("""SELECT h.*, (SELECT COUNT(*) FROM solicitacao_bate_papo p
                                         WHERE p.id_horario = h.id_horario) AS pedidos
                            FROM horario h WHERE h.id_estande = ? ORDER BY h.data_hora_inicio""",
                         (estande["id_estande"],)) if estande else []
    horarios = [{**dict(h), "inicio": datetime.fromisoformat(h["data_hora_inicio"])} for h in horarios]
    return render_template("horarios.html", idRepresentante=idRepresentante, estande=estande,
                           horarios=horarios, mensagem=request.args.get("msg"))


@bp.post("/")
def adicionar(idRepresentante):
    estande = _estande(idRepresentante)
    if estande is None:
        return redirect(url_for("horarios.listar", idRepresentante=idRepresentante))
    try:
        inicio = datetime.fromisoformat(request.form.get("inicio", ""))
        duracao = int(request.form.get("duracao", "15"))
    except ValueError:
        return redirect(url_for("horarios.listar", idRepresentante=idRepresentante, msg="Data ou duração inválida."))
    if inicio <= datetime.now() or duracao <= 0:
        return redirect(url_for("horarios.listar", idRepresentante=idRepresentante,
                                msg="Escolha um horário no futuro e uma duração positiva."))
    executar("INSERT INTO horario (id_estande, data_hora_inicio, duracao_min, reservado) VALUES (?, ?, ?, 0)",
             (estande["id_estande"], inicio.replace(second=0).isoformat(), duracao))
    return redirect(url_for("horarios.listar", idRepresentante=idRepresentante, msg="Horário adicionado."))


@bp.post("/<int:idHorario>/remover")
def remover(idRepresentante, idHorario):
    estande = _estande(idRepresentante)
    executar("""DELETE FROM horario WHERE id_horario = ? AND id_estande = ? AND reservado = 0
                AND NOT EXISTS (SELECT 1 FROM solicitacao_bate_papo p WHERE p.id_horario = horario.id_horario)""",
             (idHorario, estande["id_estande"]))
    return redirect(url_for("horarios.listar", idRepresentante=idRepresentante))


def registrar(app):
    app.register_blueprint(bp)
