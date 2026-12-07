"""APOIO — AL.01 simplificada: lista de estandes para o aluno chegar à AL.04 e à AL.06.

Mostra só estandes aprovados e publicados de feiras Em andamento (RN-03 / RN-04 globais).
O endpoint se chama `estandes` porque o template da AL.06 já usa url_for('estandes', idAluno=...).
"""
from flask import render_template

from nucleo.db import consultar
from nucleo.web import status_feira


def listar_estandes(idAluno):
    estandes = []
    for s in consultar("""SELECT s.id_estande, e.id_empresa, e.nome, e.area_atuacao, e.descricao,
                                 f.nome AS feira, f.data_hora_inicio, f.data_hora_termino,
                                 (SELECT COUNT(*) FROM horario h WHERE h.id_estande = s.id_estande
                                   AND h.reservado = 0) AS livres,
                                 (SELECT COUNT(*) FROM curriculo c WHERE c.aluno_id = ?
                                   AND c.empresa_id = e.id_empresa) AS ja_enviou
                          FROM estande s JOIN empresa e ON e.id_empresa = s.id_empresa
                          JOIN feira f ON f.id_feira = s.id_feira
                          WHERE s.publicado = 1 ORDER BY e.nome""", (idAluno,)):
        if status_feira(s["data_hora_inicio"], s["data_hora_termino"]) != "Em andamento":
            continue
        vagas = consultar("SELECT titulo, requisitos, modalidade FROM vaga WHERE id_estande = ?",
                          (s["id_estande"],))
        estandes.append({**dict(s), "vagas": vagas})
    return render_template("al01_estandes.html", idAluno=idAluno, estandes=estandes)


def registrar(app):
    app.add_url_rule("/aluno/<int:idAluno>/", "estandes", listar_estandes)
