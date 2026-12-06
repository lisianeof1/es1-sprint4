from typing import List, Optional

from .feira import Feira
from .status_feira import StatusFeira


class FeiraDAO:
    """«DAO» FeiraDAO. Persistência em memória (substituível por banco de dados).

    salvar() vem da OF.03; buscar_por_status() e buscar_por_id() foram
    acrescentados para a RE.01 (mesma classe, unificada entre as user stories).
    """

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

    def buscar_por_status(self, *status: StatusFeira) -> List[Feira]:
        """+ buscarPorStatus(status : StatusFeira...) : List<Feira>"""
        return [f for f in self._feiras if f.status in status]

    def buscar_por_id(self, id: int) -> Optional[Feira]:
        """+ buscarPorId(id : Long) : Feira"""
        for f in self._feiras:
            if f.id == id:
                return f
        return None
