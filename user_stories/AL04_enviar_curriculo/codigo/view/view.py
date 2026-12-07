"""CurriculoView (boundary): interface com o aluno, aqui via console."""

from __future__ import annotations

from typing import Callable, Optional

from model.model import Aluno, File


class CurriculoView:
    def __init__(self, aluno: Aluno, saida: Callable[[str], None] = print):
        self.__saida = saida                      # destino das mensagens (console por padrão)
        self.__aluno = aluno                      # aluno autenticado que interage com a tela
        self.controller: Optional["CurriculoController"] = None  # "dispara eventos"
        self.__substituindo = False               # distingue "enviado" de "substituído" em exibirSucesso()

    # --- eventos do aluno -> controller ---------------------------------------------
    def clicar_enviar(self, id_empresa: int, arquivo: File) -> None:
        self.controller.enviar_curriculo(self.__aluno.id, id_empresa, arquivo)

    def responder_confirmacao(self, confirmar: bool) -> None:
        self.__substituindo = confirmar
        try:
            self.controller.confirmar_substituicao(confirmar)
        finally:
            self.__substituindo = False

    # --- respostas do controller -> aluno -------------------------------------------
    def exibir_sucesso(self) -> None:
        self.__saida("Currículo substituído com sucesso" if self.__substituindo
                     else "Currículo enviado com sucesso")

    def exibir_erro(self, mensagem: str) -> None:
        self.__saida(mensagem)

    def exibir_confirmacao_substituicao(self) -> None:
        self.__saida("Você já enviou. Deseja substituir?")

    def exibir_envio_cancelado(self) -> None:
        self.__saida("Envio cancelado")