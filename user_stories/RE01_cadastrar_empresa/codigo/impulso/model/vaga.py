from typing import List


class Vaga:
    """«entity» Vaga (parte do Estande: composição 1 ◆— 1..*)."""

    def __init__(self, titulo: str, descricao: str, cursos_interesse: List[str],
                 habilidades: List[str], modalidade: str) -> None:
        self._titulo = titulo                      # - titulo : String
        self._descricao = descricao                # - descricao : String
        self._cursos_interesse = cursos_interesse  # - cursosInteresse : List<String>
        self._habilidades = habilidades            # - habilidades : List<String>
        self._modalidade = modalidade              # - modalidade : String

    @property
    def titulo(self) -> str:
        return self._titulo

    @property
    def modalidade(self) -> str:
        return self._modalidade
