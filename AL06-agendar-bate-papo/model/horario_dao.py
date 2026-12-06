from datetime import datetime

from model.db import consultar
from model.entidades import Horario


def _horario(r):
    return Horario(r["id_horario"], datetime.fromisoformat(r["data_hora_inicio"]),
                   r["duracao_min"], bool(r["reservado"]))


class HorarioDAO:
    """«DAO» HorarioDAO"""

    def buscarDisponiveis(self, idEstande):
        """Horários livres do estande, do mais cedo para o mais tarde."""
        rows = consultar("""SELECT * FROM horario WHERE id_estande = ? AND reservado = 0
                            ORDER BY data_hora_inicio""", (idEstande,))
        return [_horario(r) for r in rows]

    def buscarPorId(self, id):
        rows = consultar("SELECT * FROM horario WHERE id_horario = ?", (id,))
        return _horario(rows[0]) if rows else None
