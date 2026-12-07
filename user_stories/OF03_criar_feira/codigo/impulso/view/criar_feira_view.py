from datetime import datetime
from typing import List, Optional

from ..controller.criar_feira_controller import CriarFeiraController
from ..model.dados_nova_feira import DadosNovaFeira
from ..model.organizador import Organizador


class CriarFeiraView:
    """«view» CriarFeiraView (OF.03). Interface de linha de comando."""

    def __init__(self, controller: CriarFeiraController, organizador: Organizador) -> None:
        self._controller = controller      # - controller : CriarFeiraController
        self._organizador = organizador    # organizador autenticado (ator da operação)

    def exibir_formulario(self) -> None:
        print("=== Criar feira ===")
        print("Informe o nome e as datas/horas de início e de término.")
        print("Formato das datas: dd/mm/aaaa HH:MM")

    def enviar_formulario(self) -> None:
        def ler_data_hora(rotulo: str) -> Optional[datetime]:
            try:
                return datetime.strptime(input(rotulo).strip(), "%d/%m/%Y %H:%M")
            except ValueError:
                return None  # formato inválido: a validação da Feira reporta o erro

        dados = DadosNovaFeira(
            nome=input("Nome da feira: "),
            data_hora_inicio=ler_data_hora("Data/hora de início: "),
            data_hora_termino=ler_data_hora("Data/hora de término: "),
        )
        erros = self._controller.criar_feira(dados, self._organizador)
        if not erros:
            self.exibir_mensagem("Feira criada com sucesso")
        else:
            self.exibir_erros(erros)

    def exibir_mensagem(self, msg: str) -> None:
        print(msg)

    def exibir_erros(self, erros: List[str]) -> None:
        for erro in erros:
            print(f"- {erro}")