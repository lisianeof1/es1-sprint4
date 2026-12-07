"""Ponto de entrada (montagem das dependências). Executar com: python -m impulso.main"""
from .controller.criar_feira_controller import CriarFeiraController
from .model.feira_dao import FeiraDAO
from .model.organizador import Organizador
from .model.registro_operacao_dao import RegistroOperacaoDAO
from .view.criar_feira_view import CriarFeiraView


def main() -> None:
    organizador = Organizador(1, "Organizador Demo")  # em produção: usuário autenticado (U.02)
    controller = CriarFeiraController(FeiraDAO(), RegistroOperacaoDAO())
    view = CriarFeiraView(controller, organizador)
    view.exibir_formulario()
    view.enviar_formulario()


if __name__ == "__main__":
    main()