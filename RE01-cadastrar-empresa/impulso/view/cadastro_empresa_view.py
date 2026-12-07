from typing import Callable, List, Optional

from ..controller.cadastro_empresa_controller import CadastroEmpresaController
from ..model.dados_empresa import DadosEmpresa
from ..model.dados_estande import DadosEstande
from ..model.dados_representante import DadosRepresentante
from ..model.feira import Feira
from ..model.material import Material
from ..model.vaga import Vaga


class CadastroEmpresaView:
    """«view» CadastroEmpresaView (RE.01). Interface de linha de comando."""

    def __init__(self, controller: CadastroEmpresaController,
                 entrada: Callable[[str], str] = input) -> None:
        self._controller = controller    # - controller : CadastroEmpresaController
        self._entrada = entrada          # permite simular o usuário na demonstração e nos testes
        self._id_feira: Optional[int] = None
        self._dados_empresa: Optional[DadosEmpresa] = None
        self._dados_representante: Optional[DadosRepresentante] = None
        self._dados_estande: Optional[DadosEstande] = None

    # --- ações do representante (mensagens 1 e 2 do diagrama de sequência) ---
    def acessar_cadastro(self) -> None:                                  # 1 acessarCadastro()
        feiras = self._controller.listar_feiras_disponiveis()           # 1.1
        self.exibir_feiras(feiras)                                       # 1.2
        self.exibir_formulario()                                         # 1.3

    def enviar_cadastro(self) -> None:                                   # 2 enviarCadastro()
        erros = self._controller.cadastrar_empresa(                      # 2.1
            self._id_feira, self._dados_empresa,
            self._dados_representante, self._dados_estande)
        if not erros:
            self.exibir_mensagem("Cadastro enviado. Pendente de aprovação")  # 2.2
        else:
            self.exibir_erros(erros)                                     # 2.3

    # --- telas ---
    def exibir_feiras(self, feiras: List[Feira]) -> None:                # 1.2
        print("=== Feiras disponíveis ===")
        if not feiras:
            print("Nenhuma feira disponível no momento.")
        for f in feiras:
            print(f"[{f.id}] {f.nome} - {f.status.value} "
                  f"({f.data_hora_inicio:%d/%m/%Y} a {f.data_hora_termino:%d/%m/%Y})")

    def exibir_formulario(self) -> None:                                 # 1.3
        ler = self._entrada
        print("=== Cadastrar empresa na feira ===")
        self._id_feira = _inteiro(ler("Número da feira: "))

        print("-- Dados da empresa --")
        self._dados_empresa = DadosEmpresa(
            razao_social=ler("Razão social: "),
            nome_fantasia=ler("Nome fantasia: "),
            cnpj=ler("CNPJ: "),
            area_atuacao=ler("Área de atuação: "),
            descricao=ler("Descrição: "),
            email=ler("E-mail da empresa: "),
            telefone=ler("Telefone da empresa: "),
        )

        print("-- Representante responsável --")
        self._dados_representante = DadosRepresentante(
            nome=ler("Nome: "),
            cargo=ler("Cargo: "),
            email=ler("E-mail: "),
            telefone=ler("Telefone: "),
        )

        print("-- Estande virtual --")
        logotipo = ler("Logotipo (arquivo): ")
        video_url = ler("Link do vídeo institucional: ")
        vagas: List[Vaga] = []
        for i in range(_inteiro(ler("Quantas vagas? ")) or 0):
            print(f"  Vaga {i + 1}")
            vagas.append(Vaga(
                titulo=ler("    Título: "),
                descricao=ler("    Descrição: "),
                cursos_interesse=_lista(ler("    Cursos de interesse (separados por vírgula): ")),
                habilidades=_lista(ler("    Habilidades (separadas por vírgula): ")),
                modalidade=ler("    Modalidade (estágio/trainee/efetivo): "),
            ))
        materiais: List[Material] = []
        for i in range(_inteiro(ler("Quantos materiais em PDF? ")) or 0):
            materiais.append(Material(nome=ler(f"  Nome do material {i + 1}: "),
                                      arquivo_pdf=ler("  Arquivo: ")))
        self._dados_estande = DadosEstande(logotipo, video_url, vagas, materiais)

    def exibir_mensagem(self, msg: str) -> None:                         # 2.2
        print(msg)

    def exibir_erros(self, erros: List[str]) -> None:                    # 2.3
        for erro in erros:
            print(f"- {erro}")


def _inteiro(texto: str) -> Optional[int]:
    try:
        return int(texto.strip())
    except (ValueError, AttributeError):
        return None


def _lista(texto: str) -> List[str]:
    return [t.strip() for t in texto.split(",") if t.strip()]
