"""Classes de domínio do AL.04: Aluno, Empresa e Curriculo (+ tipo File)."""

from __future__ import annotations

import os
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass(frozen=True)
class File:
    """Tipo `File` usado nas assinaturas do diagrama (arquivo escolhido pelo aluno)."""

    nome: str
    tamanho_bytes: int
    caminho: str = ""

    @classmethod
    def de_caminho(cls, caminho: str) -> "File":
        return cls(os.path.basename(caminho), os.path.getsize(caminho), caminho)


class Aluno:
    def __init__(self, id: int, nome: str, email: str):
        self.__id = id
        self.__nome = nome
        self.__email = email

    @property
    def id(self) -> int:
        return self.__id

    def enviar_curriculo(self) -> None:
        """Ação do ator Aluno. No diagrama de sequência ela corresponde à mensagem
        clicarEnviar(idEmpresa, arquivo) que a interface (CurriculoView) recebe."""


class Empresa:
    def __init__(self, id: int, nome: str, status: str, publicada: bool):
        self.__id = id
        self.__nome = nome
        self.__status = status          # StatusCadastro do modelo conceitual (ex.: "APROVADO")
        self.__publicada = publicada    # estande publicado

    def apta_para_receber_curriculos(self) -> bool:
        """PC-4 do AL.04: cadastro aprovado e estande publicado."""
        return self.__status == "APROVADO" and self.__publicada


class Curriculo:
    TAMANHO_MAXIMO_BYTES = 5 * 1024 * 1024  # RN-1 do AL.04 deixa "X MB" em aberto
    FORMATO_VALIDO = "pdf"

    def __init__(self, arquivo: File, data_hora_envio: datetime):
        self.__id: Optional[int] = None  # gerado na persistência (CurriculoDAO)
        self.__nome_arquivo = arquivo.nome
        self.__caminho_arquivo = arquivo.caminho
        self.__formato = arquivo.nome.rsplit(".", 1)[-1].lower() if "." in arquivo.nome else ""
        self.__tamanho_bytes = arquivo.tamanho_bytes
        self.__data_hora_envio = data_hora_envio
        # Extremos das associações "possui" (Aluno 1 --- 0..* Curriculo) e "recebe"
        # (Empresa 1 --- 0..* Curriculo): preenchidos pelo controller logo após a criação.
        self.id_aluno: Optional[int] = None
        self.id_empresa: Optional[int] = None

    @property
    def id(self) -> Optional[int]:
        return self.__id

    @id.setter
    def id(self, valor: int) -> None:
        self.__id = valor

    @property
    def nome_arquivo(self) -> str:
        return self.__nome_arquivo

    @property
    def caminho_arquivo(self) -> str:
        return self.__caminho_arquivo

    @property
    def formato(self) -> str:
        return self.__formato

    @property
    def tamanho_bytes(self) -> int:
        return self.__tamanho_bytes

    @property
    def data_hora_envio(self) -> datetime:
        return self.__data_hora_envio

    def validar(self) -> bool:
        """RN-1: formato PDF e tamanho dentro do limite."""
        return (self.__formato == Curriculo.FORMATO_VALIDO
                and 0 < self.__tamanho_bytes <= Curriculo.TAMANHO_MAXIMO_BYTES)