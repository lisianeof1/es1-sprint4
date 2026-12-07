from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class DadosNovaFeira:
    """«DTO» DadosNovaFeira: dados digitados no formulário de criação."""

    nome: Optional[str] = None                      # + nome : String
    data_hora_inicio: Optional[datetime] = None     # + dataHoraInicio : DateTime
    data_hora_termino: Optional[datetime] = None    # + dataHoraTermino : DateTime