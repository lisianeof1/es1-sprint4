from model.db import consultar
from model.entidades_login import TipoPerfil, Usuario


def _usuario(r):
    return Usuario(r["id_usuario"], r["nome"], r["email"], r["cpf"],
                   r["senha_hash"], TipoPerfil(r["tipo_perfil"]))


class RepositorioUsuario:
    """Só busca usuários no banco. Não decide nada (regras ficam no serviço)."""

    def _buscar(self, coluna, valor):
        rows = consultar(f"SELECT * FROM usuario WHERE {coluna} = ?", (valor,))   # coluna é fixa, valor vai por "?"
        return _usuario(rows[0]) if rows else None

    def buscarEmail(self, email):
        return self._buscar("email", email)

    def buscarCPF(self, cpf):
        return self._buscar("cpf", cpf)

    def buscarId(self, idUsuario):
        return self._buscar("id_usuario", idUsuario)
