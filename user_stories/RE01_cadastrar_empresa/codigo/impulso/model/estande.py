from typing import List, Optional

from .dados_estande import DadosEstande
from .empresa import Empresa
from .feira import Feira
from .material import Material
from .status_cadastro import StatusCadastro
from .vaga import Vaga


class Estande:
    """«entity» Estande: participação da empresa em uma feira.

    Associações: Empresa 1 — 0..* Estande ("possui"); Feira 1 — 0..* Estande ("contém").
    """

    def __init__(self, empresa: Empresa, feira: Feira, dados: DadosEstande) -> None:
        # 2.1.8 «create» Estande(empresa, feira, dadosEstande)
        self._id: Optional[int] = None                       # - id : Long
        self._logotipo = dados.logotipo                      # - logotipo : String
        self._video_url = dados.video_url                    # - videoUrl : String
        self._status = StatusCadastro.PENDENTE_APROVACAO     # - status : StatusCadastro (RN-4)
        self._empresa = empresa
        self._feira = feira
        self._vagas: List[Vaga] = list(dados.vagas)          # composição 1 ◆— 1..* Vaga
        self._materiais: List[Material] = list(dados.materiais)  # composição 1 ◆— 0..* Material

    @property
    def id(self) -> Optional[int]:
        return self._id

    @id.setter
    def id(self, valor: int) -> None:
        self._id = valor

    @property
    def status(self) -> StatusCadastro:
        return self._status

    @property
    def empresa(self) -> Empresa:
        return self._empresa

    @property
    def feira(self) -> Feira:
        return self._feira

    @property
    def vagas(self) -> List[Vaga]:
        return list(self._vagas)
