from typing import List

from .registro_operacao import RegistroOperacao


class RegistroOperacaoDAO:
    """«DAO» RegistroOperacaoDAO. Persistência em memória (substituível por banco de dados)."""

    def __init__(self) -> None:
        self._registros: List[RegistroOperacao] = []
        self._proximo_id = 1

    def salvar(self, registro: RegistroOperacao) -> None:
        if registro.id is None:
            registro.id = self._proximo_id
            self._proximo_id += 1
            self._registros.append(registro)
        else:
            self._registros = [registro if r.id == registro.id else r for r in self._registros]