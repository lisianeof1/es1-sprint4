"""APOIO — OF.01 simplificada: a organização aprova ou rejeita os estandes pendentes.

Ao aprovar, o estande é publicado (AL.06 olha estande.publicado) e a empresa fica APROVADO /
publicada (AL.04 olha empresa.status e empresa.publicada). Toda decisão vai para
registro_operacao (RN-5 da OF.01).
"""
from datetime import datetime

from flask import Blueprint, redirect, render_template, request, url_for

from nucleo.db import conectar, consultar
from nucleo.web import usuario_logado

bp = Blueprint("aprovacao", __name__, url_prefix="/organizador/aprovacoes")


@bp.get("/")
def listar():
    pendentes = []
    for s in consultar("""SELECT s.*, e.nome, e.razao_social, e.cnpj, e.area_atuacao, e.descricao, e.email,
                                 e.telefone, f.nome AS feira,
                                 r.nome AS rep_nome, r.cargo AS rep_cargo, r.email AS rep_email
                          FROM estande s JOIN empresa e ON e.id_empresa = s.id_empresa
                          LEFT JOIN feira f ON f.id_feira = s.id_feira
                          LEFT JOIN representante r ON r.id_empresa = e.id_empresa
                          WHERE s.status = 'PENDENTE_APROVACAO' ORDER BY s.data_cadastro"""):
        pendentes.append({**dict(s),
                          "vagas": consultar("SELECT * FROM vaga WHERE id_estande = ?", (s["id_estande"],)),
                          "materiais": consultar("SELECT * FROM material WHERE id_estande = ?", (s["id_estande"],))})
    decididos = consultar("""SELECT s.id_estande, s.status, s.motivo_rejeicao, e.nome FROM estande s
                             JOIN empresa e ON e.id_empresa = s.id_empresa
                             WHERE s.status <> 'PENDENTE_APROVACAO' ORDER BY e.nome""")
    return render_template("of01_aprovacoes.html", pendentes=pendentes, decididos=decididos,
                           mensagem=request.args.get("msg"))


@bp.post("/<int:idEstande>")
def decidir(idEstande):
    aprovar = request.form.get("acao") == "aprovar"
    motivo = (request.form.get("motivo") or "").strip()
    if not aprovar and not motivo:
        return redirect(url_for("aprovacao.listar", msg="Informe o motivo da rejeição."))
    status = "APROVADO" if aprovar else "REJEITADO"
    agora = datetime.now().replace(microsecond=0).isoformat()
    con = conectar()
    try:
        with con:
            id_empresa = con.execute("SELECT id_empresa FROM estande WHERE id_estande = ?",
                                     (idEstande,)).fetchone()["id_empresa"]
            con.execute("UPDATE estande SET status = ?, publicado = ?, motivo_rejeicao = ? WHERE id_estande = ?",
                        (status, int(aprovar), None if aprovar else motivo, idEstande))
            con.execute("UPDATE empresa SET status = ?, publicada = ? WHERE id_empresa = ?",
                        (status, int(aprovar), id_empresa))
            con.execute("INSERT INTO registro_operacao (data_hora, descricao, id_responsavel) VALUES (?, ?, ?)",
                        (agora, f"{'Aprovação' if aprovar else 'Rejeição'} do estande {idEstande}",
                         usuario_logado()["id_usuario"]))
    finally:
        con.close()
    return redirect(url_for("aprovacao.listar",
                            msg="Estande aprovado e publicado." if aprovar else "Cadastro rejeitado."))


def registrar(app):
    app.register_blueprint(bp)
