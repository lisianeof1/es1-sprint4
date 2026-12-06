from dataclasses import dataclass
from typing import Optional


@dataclass
class DadosRepresentante:
    """«DTO» DadosRepresentante: dados do representante responsável."""

    nome: Optional[str] = None        # + nome : String
    cargo: Optional[str] = None       # + cargo : String
    email: Optional[str] = None       # + email : String
    telefone: Optional[str] = None    # + telefone : String
