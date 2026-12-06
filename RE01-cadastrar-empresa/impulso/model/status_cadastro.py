from enum import Enum


class StatusCadastro(Enum):
    """«enumeration» StatusCadastro (OF.01 RN-1)."""

    PENDENTE_APROVACAO = "Pendente de aprovação"
    APROVADO = "Aprovado"
    REJEITADO = "Rejeitado"
