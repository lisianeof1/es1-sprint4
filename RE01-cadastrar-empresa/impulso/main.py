"""Ponto de entrada da RE.01 (montagem das dependências).

Executar com:
    python -m impulso.main          (modo interativo)
    python -m impulso.main --demo   (demonstração com dados prontos)
"""
import sys
from datetime import datetime
from typing import Callable, Iterable

from .controller.cadastro_empresa_controller import CadastroEmpresaController
from .model.dados_nova_feira import DadosNovaFeira
from .model.empresa_dao import EmpresaDAO
from .model.feira import Feira
from .model.feira_dao import FeiraDAO
from .model.organizador import Organizador
from .model.representante_dao import RepresentanteDAO
from .view.cadastro_empresa_view import CadastroEmpresaView


def criar_feiras_de_exemplo(feira_dao: FeiraDAO) -> None:
    """Feiras criadas pela organização (OF.03). Em produção já estariam no banco."""
    organizador = Organizador(1, "Organizador Demo")
    agora = datetime.now()
    for nome, inicio, termino in [
        ("SEMEC 2027", datetime(agora.year + 1, 3, 15, 9), datetime(agora.year + 1, 3, 19, 18)),
        ("Feira de Computação", datetime(agora.year - 1, 1, 1), datetime(agora.year + 2, 1, 1)),
        ("Feira de Carreiras 2020", datetime(2020, 11, 3, 9), datetime(2020, 11, 7, 18)),
    ]:
        feira = Feira(DadosNovaFeira(nome, inicio, termino), organizador)
        feira.atualizar_status(agora)
        feira_dao.salvar(feira)


def montar_sistema():
    feira_dao, empresa_dao, representante_dao = FeiraDAO(), EmpresaDAO(), RepresentanteDAO()
    criar_feiras_de_exemplo(feira_dao)
    controller = CadastroEmpresaController(feira_dao, empresa_dao, representante_dao)
    return controller, empresa_dao


def _simular(respostas: Iterable[str]) -> Callable[[str], str]:
    it = iter(respostas)

    def entrada(pergunta: str) -> str:
        resposta = next(it)
        print(pergunta + resposta)
        return resposta
    return entrada


CENARIOS = {
    "Dados inválidos": [
        "2",
        "", "TechJr", "11.111.111/1111-11", "Tecnologia", "Empresa júnior", "contato@techjr", "16 3351-0000",
        "Ana Souza", "", "ana@techjr.com", "16 99999-0000",
        "logo.png", "https://youtu.be/x", "0", "0",
    ],
    "Cadastro válido": [
        "2",
        "Tech Soluções Ltda", "TechSol", "11.222.333/0001-81", "Tecnologia",
        "Desenvolvimento de software", "contato@techsol.com.br", "16 3351-0000",
        "Ana Souza", "Recrutadora", "ana@techsol.com.br", "16 99999-0000",
        "logo.png", "https://youtu.be/techsol",
        "1", "Estágio em Back-end", "APIs em Python", "Ciência da Computação", "Python, SQL", "estágio",
        "1", "Apresentação institucional", "techsol.pdf",
    ],
    "E-mail do representante repetido": [
        "1",
        "Outra Empresa SA", "Outra", "45.723.174/0001-10", "Indústria", "Fabricação de peças",
        "rh@outra.com", "16 3333-3333",
        "Bruno Lima", "Gerente", "ana@techsol.com.br", "16 98888-8888",
        "logo2.png", "https://youtu.be/outra", "0", "0",
    ],
}


def demonstracao() -> None:
    controller, empresa_dao = montar_sistema()
    for titulo, respostas in CENARIOS.items():
        print(f"\n########## Cenário: {titulo} ##########")
        view = CadastroEmpresaView(controller, _simular(respostas))
        view.acessar_cadastro()
        view.enviar_cadastro()
    print("\n=== Estandes salvos ===")
    for e in empresa_dao.listar_estandes():
        print(f"Estande #{e.id}: {e.empresa.nome_fantasia} na '{e.feira.nome}' - {e.status.value}")


def main() -> None:
    if "--demo" in sys.argv:
        demonstracao()
        return
    controller, _ = montar_sistema()
    view = CadastroEmpresaView(controller)
    view.acessar_cadastro()   # 1: representante acessa "Cadastrar empresa na feira"
    view.enviar_cadastro()    # 2: representante clica em "Enviar cadastro"


if __name__ == "__main__":
    main()
