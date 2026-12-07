from typing import List

from .feira import Feira


class FeiraDAO:
    """«DAO» FeiraDAO. Persistência em memória (substituível por banco de dados)."""

    def __init__(self) -> None:
        self._feiras: List[Feira] = []
        self._proximo_id = 1

    def salvar(self, feira: Feira) -> None:
        if feira.id is None:
            feira.id = self._proximo_id
            self._proximo_id += 1
            self._feiras.append(feira)
        else:
            self._feiras = [feira if f.id == feira.id else f for f in self._feiras]