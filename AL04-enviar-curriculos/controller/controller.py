"""CurriculoController: orquestra o envio de currículo (diagrama de sequência do AL.04)."""

from __future__ import annotations

from datetime import datetime
from typing import Optional

from dao.dao import CurriculoDAO, EmpresaDAO
from model.model import Curriculo, File
from view.view import CurriculoView


class CurriculoController:
    def __init__(self, view: CurriculoView, curriculo_dao: CurriculoDAO, empresa_dao: EmpresaDAO):
        self.__view = view
        self.__curriculo_dao = curriculo_dao
        self.__empresa_dao = empresa_dao
        # Estado interno (não aparece no diagrama): o currículo precisa sobreviver entre
        # enviarCurriculo() e confirmarSubstituicao(), que são chamadas separadas.
        self.__curriculo_pendente: Optional[Curriculo] = None
        view.controller = self

    def enviar_curriculo(self, id_aluno: int, id_empresa: int, arquivo: File) -> None:
        empresa = self.__empresa_dao.buscar_por_id(id_empresa)
        if empresa is None or not empresa.apta_para_receber_curriculos():
            self.__view.exibir_erro("Essa empresa não consegue receber currículos")
            return

        curriculo = Curriculo(arquivo, datetime.now())
        curriculo.id_aluno = id_aluno      # vínculos "possui" e "recebe"
        curriculo.id_empresa = id_empresa
        if not curriculo.validar():  # RN-1
            self.__view.exibir_erro("Envie um PDF válido")
            return

        existente = self.__curriculo_dao.buscar_por_aluno_empresa(id_aluno, id_empresa)
        if existente is None:
            self.__curriculo_dao.salvar(curriculo)
            self.__view.exibir_sucesso()
        else:  # RN-4
            self.__curriculo_pendente = curriculo
            self.__view.exibir_confirmacao_substituicao()

    def confirmar_substituicao(self, confirmar: bool) -> None:
        curriculo, self.__curriculo_pendente = self.__curriculo_pendente, None
        if curriculo is None:
            return
        if confirmar:
            self.__curriculo_dao.substituir(curriculo)
            self.__view.exibir_sucesso()
        else:
            self.__view.exibir_envio_cancelado()