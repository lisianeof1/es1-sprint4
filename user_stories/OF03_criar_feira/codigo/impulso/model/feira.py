from datetime import datetime
from typing import List, Optional

from .dados_nova_feira import DadosNovaFeira
from .organizador import Organizador
from .status_feira import StatusFeira


class Feira:
    """«entity» Feira.

    Guarda o organizador (dono da feira): associação Feira 0..* -> 1 Organizador.
    """

    def __init__(self, dados: DadosNovaFeira, organizador: Organizador) -> None:
        self._id: Optional[int] = None                      # - id : Long
        self._nome = dados.nome                             # - nome : String
        self._data_hora_inicio = dados.data_hora_inicio     # - dataHoraInicio : DateTime
        self._data_hora_termino = dados.data_hora_termino   # - dataHoraTermino : DateTime
        self._status: Optional[StatusFeira] = None          # - status : StatusFeira
        self._organizador = organizador                     # - organizador : Organizador

    # --- acesso aos atributos privados (leitura; id também é atribuído pela persistência) ---
    @property
    def id(self) -> Optional[int]:
        return self._id

    @id.setter
    def id(self, valor: int) -> None:
        self._id = valor

    @property
    def nome(self) -> Optional[str]:
        return self._nome

    @property
    def data_hora_inicio(self) -> Optional[datetime]:
        return self._data_hora_inicio

    @property
    def data_hora_termino(self) -> Optional[datetime]:
        return self._data_hora_termino

    @property
    def status(self) -> Optional[StatusFeira]:
        return self._status

    @property
    def organizador(self) -> Organizador:
        return self._organizador

    # --- operações do diagrama ---
    def validar_campos(self) -> List[str]:
        """Retorna a lista de erros de preenchimento (vazia se tudo estiver válido)."""
        erros: List[str] = []
        if not isinstance(self._nome, str) or not self._nome.strip():
            erros.append("O nome da feira é obrigatório.")
        if not isinstance(self._data_hora_inicio, datetime):
            erros.append("A data e hora de início são obrigatórias e devem ser válidas.")
        if not isinstance(self._data_hora_termino, datetime):
            erros.append("A data e hora de término são obrigatórias e devem ser válidas.")
        return erros

    def validar_periodo(self) -> bool:
        """OF.03 RN-1: a data de término deve ser posterior à de início."""
        if not isinstance(self._data_hora_inicio, datetime) or not isinstance(
            self._data_hora_termino, datetime
        ):
            return False
        return self._data_hora_termino > self._data_hora_inicio

    def atualizar_status(self, agora: datetime) -> None:
        """OF.03 RN-2: status conforme o período (Agendada, Em andamento, Encerrada)."""
        if agora < self._data_hora_inicio:
            self._status = StatusFeira.AGENDADA
        elif agora < self._data_hora_termino:
            self._status = StatusFeira.EM_ANDAMENTO
        else:
            self._status = StatusFeira.ENCERRADA