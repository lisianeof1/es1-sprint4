"""Entidades e enumerações do diagrama de classes de projeto da AL.06 (Agendar bate-papo)."""
from datetime import datetime
from enum import Enum


class StatusSolicitacao(Enum):
    """«enumeration» StatusSolicitacao"""
    PENDENTE = "PENDENTE"
    ACEITO = "ACEITO"
    RECUSADO = "RECUSADO"
    REAGENDADO = "REAGENDADO"


class TipoRelacao(Enum):
    """«enumeration» TipoRelacao"""
    BATE_PAPO = "BATE_PAPO"
    CURRICULO = "CURRICULO"


class Aluno:
    """«entity» Aluno"""

    def __init__(self, id, nome, curso):
        self.id = id
        self.nome = nome
        self.curso = curso


class Horario:
    """«entity» Horario"""

    def __init__(self, id, dataHoraInicio, duracaoMin, reservado):
        self.id = id
        self.dataHoraInicio = dataHoraInicio    # DateTime
        self.duracaoMin = duracaoMin            # int
        self.reservado = reservado              # boolean

    def estaDisponivel(self):
        """O horário só fica reservado quando o representante aceita um pedido (RE.04)."""
        return not self.reservado


class SolicitacaoBatePapo:
    """«entity» SolicitacaoBatePapo. As associações "solicitante" (Aluno) e Horario viram atributos."""

    def __init__(self, aluno, horario):
        self.id = None
        self.dataHoraSolicitacao = datetime.now().replace(microsecond=0)
        self.status = StatusSolicitacao.PENDENTE      # RN-2: o pedido nasce "Pendente"
        self.dataHoraResposta = None
        self.aluno = aluno                            # solicitante: Aluno
        self.horario = horario                        # Horario
