from typing import List

from .representante import Representante


class RepresentanteDAO:
    """«DAO» RepresentanteDAO. Persistência em memória (substituível por banco de dados)."""

    def __init__(self) -> None:
        self._representantes: List[Representante] = []
        self._proximo_id = 1

    def existe_email(self, email: str) -> bool:                 # 2.1.7 existeEmail(email)
        """RN-01 global: cada conta é identificada por um e-mail único."""
        email = (email or "").strip().lower()
        return any(r.email == email for r in self._representantes)

    def salvar(self, representante: Representante) -> None:     # 2.1.10 salvar(representante)
        if representante.id is None:
            representante.id = self._proximo_id
            self._proximo_id += 1
            self._representantes.append(representante)
