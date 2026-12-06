from dataclasses import dataclass
from typing import Optional


@dataclass
class DadosEmpresa:
    """«DTO» DadosEmpresa: dados da empresa digitados no formulário."""

    razao_social: Optional[str] = None     # + razaoSocial : String
    nome_fantasia: Optional[str] = None    # + nomeFantasia : String
    cnpj: Optional[str] = None             # + cnpj : String
    area_atuacao: Optional[str] = None     # + areaAtuacao : String
    descricao: Optional[str] = None        # + descricao : String
    email: Optional[str] = None            # + email : String
    telefone: Optional[str] = None         # + telefone : String
