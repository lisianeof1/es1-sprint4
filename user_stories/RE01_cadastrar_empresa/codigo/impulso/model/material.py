class Material:
    """«entity» Material (parte do Estande: composição 1 ◆— 0..*)."""

    def __init__(self, nome: str, arquivo_pdf: str) -> None:
        self._nome = nome                # - nome : String
        self._arquivo_pdf = arquivo_pdf  # - arquivoPdf : String

    @property
    def nome(self) -> str:
        return self._nome
