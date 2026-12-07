class Organizador:
    """«entity» Organizador."""

    def __init__(self, id: int, nome: str) -> None:
        self._id = id        # - id : Long
        self._nome = nome    # - nome : String

    @property
    def id(self) -> int:
        return self._id

    @property
    def nome(self) -> str:
        return self._nome