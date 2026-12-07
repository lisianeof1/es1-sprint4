from datetime import datetime
from typing import List

from ..model.dados_nova_feira import DadosNovaFeira
from ..model.feira import Feira
from ..model.feira_dao import FeiraDAO
from ..model.organizador import Organizador
from ..model.registro_operacao import RegistroOperacao
from ..model.registro_operacao_dao import RegistroOperacaoDAO


class CriarFeiraController:
    """«controller» CriarFeiraController (OF.03)."""

    def __init__(self, feira_dao: FeiraDAO, registro_operacao_dao: RegistroOperacaoDAO) -> None:
        self._feira_dao = feira_dao                          # - feiraDAO : FeiraDAO
        self._registro_operacao_dao = registro_operacao_dao  # - registroOperacaoDAO : RegistroOperacaoDAO

    def criar_feira(self, dados: DadosNovaFeira, organizador: Organizador) -> List[str]:
        """Retorna a lista de erros; lista vazia significa que a feira foi criada."""
        feira = Feira(dados, organizador)            # 2.1.1 «create» Feira(dados, organizador)
        erros = feira.validar_campos()               # 2.1.2
        periodo_valido = feira.validar_periodo()     # 2.1.3

        if not erros and periodo_valido:
            feira.atualizar_status(datetime.now())   # 2.1.4
            self._feira_dao.salvar(feira)            # 2.1.5
            registro = RegistroOperacao("Criação da feira", organizador)  # 2.1.6
            self._registro_operacao_dao.salvar(registro)                  # 2.1.7
            return []

        if not periodo_valido:
            erros.append("A data de término deve ser posterior à de início")
        return erros