from typing import List

from ..model.dados_empresa import DadosEmpresa
from ..model.dados_estande import DadosEstande
from ..model.dados_representante import DadosRepresentante
from ..model.empresa import Empresa
from ..model.empresa_dao import EmpresaDAO
from ..model.estande import Estande
from ..model.feira import Feira
from ..model.feira_dao import FeiraDAO
from ..model.representante import Representante
from ..model.representante_dao import RepresentanteDAO
from ..model.status_feira import StatusFeira


class CadastroEmpresaController:
    """«controller» CadastroEmpresaController (RE.01)."""

    def __init__(self, feira_dao: FeiraDAO, empresa_dao: EmpresaDAO,
                 representante_dao: RepresentanteDAO) -> None:
        self._feira_dao = feira_dao                    # - feiraDAO : FeiraDAO
        self._empresa_dao = empresa_dao                # - empresaDAO : EmpresaDAO
        self._representante_dao = representante_dao    # - representanteDAO : RepresentanteDAO

    def listar_feiras_disponiveis(self) -> List[Feira]:                      # 1.1
        """RE.01 RN-2: só feiras "Agendada" ou "Em andamento"."""
        return self._feira_dao.buscar_por_status(                             # 1.1.1
            StatusFeira.AGENDADA, StatusFeira.EM_ANDAMENTO)

    def cadastrar_empresa(self, id_feira: int, dados_empresa: DadosEmpresa,
                          dados_representante: DadosRepresentante,
                          dados_estande: DadosEstande) -> List[str]:         # 2.1
        """Retorna a lista de erros; lista vazia significa que o cadastro foi enviado."""
        feira = self._feira_dao.buscar_por_id(id_feira)                       # 2.1.1

        empresa = Empresa(dados_empresa)                                      # 2.1.2 «create»
        erros = empresa.validar_campos()                                      # 2.1.3
        if feira is None or feira.status not in (StatusFeira.AGENDADA, StatusFeira.EM_ANDAMENTO):
            erros.insert(0, "Selecione uma feira disponível.")
        if not empresa.validar_cnpj():                                        # 2.1.4
            erros.append("O CNPJ informado é inválido.")

        representante = Representante(dados_representante, empresa)          # 2.1.5 «create»
        erros += representante.validar_campos()                               # 2.1.6
        if self._representante_dao.existe_email(representante.email):         # 2.1.7
            erros.append("O e-mail do representante já está cadastrado.")

        if not erros:                                                         # alt [erros.isEmpty()]
            estande = Estande(empresa, feira, dados_estande)                  # 2.1.8 «create»
            self._empresa_dao.salvar(empresa, estande)                        # 2.1.9
            self._representante_dao.salvar(representante)                     # 2.1.10
        return erros
