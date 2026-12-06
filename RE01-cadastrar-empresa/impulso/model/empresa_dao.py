from typing import List

from .empresa import Empresa
from .estande import Estande


class EmpresaDAO:
    """«DAO» EmpresaDAO. Persistência em memória (substituível por banco de dados)."""

    def __init__(self) -> None:
        self._empresas: List[Empresa] = []
        self._estandes: List[Estande] = []
        self._proximo_id = 1

    def salvar(self, empresa: Empresa, estande: Estande) -> None:   # 2.1.9 salvar(empresa, estande)
        if empresa.id is None:
            empresa.id = self._novo_id()
            self._empresas.append(empresa)
        estande.id = self._novo_id()
        self._estandes.append(estande)

    def listar_estandes(self) -> List[Estande]:
        """Auxiliar para a demonstração/testes (não faz parte do fluxo da RE.01)."""
        return list(self._estandes)

    def _novo_id(self) -> int:
        i = self._proximo_id
        self._proximo_id += 1
        return i
