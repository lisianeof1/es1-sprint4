import re
from typing import List, Optional

from ._validacao import email_valido, preenchido
from .dados_empresa import DadosEmpresa


class Empresa:
    """«entity» Empresa.

    Associação Representante 1..* — 1 Empresa ("representa").
    """

    def __init__(self, dados: DadosEmpresa) -> None:   # 2.1.2 «create» Empresa(dadosEmpresa)
        self._id: Optional[int] = None                  # - id : Long
        self._razao_social = dados.razao_social         # - razaoSocial : String
        self._nome_fantasia = dados.nome_fantasia       # - nomeFantasia : String
        self._cnpj = re.sub(r"\D", "", dados.cnpj or "")  # - cnpj : String (só dígitos)
        self._area_atuacao = dados.area_atuacao         # - areaAtuacao : String
        self._descricao = dados.descricao               # - descricao : String
        self._email = dados.email                       # - email : String
        self._telefone = dados.telefone                 # - telefone : String

    # --- acesso aos atributos privados ---
    @property
    def id(self) -> Optional[int]:
        return self._id

    @id.setter
    def id(self, valor: int) -> None:
        self._id = valor

    @property
    def nome_fantasia(self) -> Optional[str]:
        return self._nome_fantasia

    @property
    def cnpj(self) -> str:
        return self._cnpj

    # --- operações do diagrama ---
    def validar_campos(self) -> List[str]:              # 2.1.3 validarCampos()
        """RE.01 RN-1: todos os dados da empresa são obrigatórios."""
        erros: List[str] = []
        obrigatorios = [
            ("razão social", self._razao_social),
            ("nome fantasia", self._nome_fantasia),
            ("CNPJ", self._cnpj),
            ("área de atuação", self._area_atuacao),
            ("descrição", self._descricao),
            ("e-mail da empresa", self._email),
            ("telefone da empresa", self._telefone),
        ]
        for rotulo, valor in obrigatorios:
            if not preenchido(valor):
                erros.append(f"O campo {rotulo} é obrigatório.")
        if preenchido(self._email) and not email_valido(self._email):
            erros.append("O e-mail da empresa é inválido.")
        return erros

    def validar_cnpj(self) -> bool:                     # 2.1.4 validarCNPJ()
        """RE.01 RN-4: confere os dois dígitos verificadores do CNPJ."""
        c = self._cnpj
        if len(c) != 14 or c == c[0] * 14:
            return False

        def digito(base: str) -> int:
            pesos = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2][-len(base):]
            resto = sum(int(n) * p for n, p in zip(base, pesos)) % 11
            return 0 if resto < 2 else 11 - resto

        return digito(c[:12]) == int(c[12]) and digito(c[:13]) == int(c[13])
