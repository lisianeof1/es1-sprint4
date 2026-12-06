from model.db import executar


class SolicitacaoDAO:
    """«DAO» SolicitacaoDAO"""

    def salvar(self, s):
        s.id = executar(
            """INSERT INTO solicitacao_bate_papo (id_aluno, id_horario, data_hora_solicitacao, status, data_hora_resposta)
               VALUES (?, ?, ?, ?, ?)""",
            (s.aluno.id, s.horario.id, s.dataHoraSolicitacao.isoformat(), s.status.value,
             s.dataHoraResposta.isoformat() if s.dataHoraResposta else None))
