from datetime import datetime
from typing import Optional

from .organizador import Organizador


class RegistroOperacao:
    """«entity» RegistroOperacao (RN-10 global / OF.03 RN-3).

    Associação RegistroOperacao 0..* -> 1 Organizador ("é responsável por").
    """

    def __init__(self, descricao: str, responsavel: Organizador) -> None:
        self._id: Optional[int] = None          # - id : Long
        self._data_hora = datetime.now()        # - dataHora : DateTime (timestamp da operação)
        self._descricao = descricao             # - descricao : String
        self._responsavel = responsavel         # extremo da associação "é responsável por"

    @property
    def id(self) -> Optional[int]:
        return self._id

    @id.setter
    def id(self, valor: int) -> None:
        self._id = valor

    @property
    def data_hora(self) -> datetime:
        return self._data_hora

    @property
    def descricao(self) -> str:
        return self._descricao

    @property
    def responsavel(self) -> Organizador:
        return self._responsavel