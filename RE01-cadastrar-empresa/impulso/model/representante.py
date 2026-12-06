from typing import List, Optional

from ._validacao import email_valido, preenchido
from .dados_representante import DadosRepresentante
from .empresa import Empresa


class Representante:
    """«entity» Representante: responsável pela empresa na feira.

    Associação Representante 1..* — 1 Empresa ("representa").
    (No modelo conceitual, Representante herda de Usuario — ver U.02.)
    """

    def __init__(self, dados: DadosRepresentante, empresa: Empresa) -> None:
        # 2.1.5 «create» Representante(dadosRepresentante, empresa)
        self._id: Optional[int] = None                       # - id : Long
        self._nome = dados.nome                              # - nome : String
        self._cargo = dados.cargo                            # - cargo : String
        self._email = (dados.email or "").strip().lower()    # - email : String
        self._telefone = dados.telefone                      # - telefone : String
        self._empresa = empresa                              # extremo da associação "representa"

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
    def email(self) -> str:
        return self._email

    @property
    def empresa(self) -> Empresa:
        return self._empresa

    def validar_campos(self) -> List[str]:                   # 2.1.6 validarCampos()
        """RE.01 RN-1: dados do representante responsável são obrigatórios."""
        erros: List[str] = []
        obrigatorios = [
            ("nome do representante", self._nome),
            ("cargo do representante", self._cargo),
            ("e-mail do representante", self._email),
            ("telefone do representante", self._telefone),
        ]
        for rotulo, valor in obrigatorios:
            if not preenchido(valor):
                erros.append(f"O campo {rotulo} é obrigatório.")
        if preenchido(self._email) and not email_valido(self._email):
            erros.append("O e-mail do representante é inválido.")
        return erros
