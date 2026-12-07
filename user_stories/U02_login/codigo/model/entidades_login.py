"""Entidades do login (diagrama de classes: Usuario, Sessao, TipoPerfil)."""
from enum import Enum


class TipoPerfil(Enum):
    ALUNO = "ALUNO"
    REPRESENTANTE_EMPRESA = "REPRESENTANTE_EMPRESA"
    ORGANIZADOR_FEIRA = "ORGANIZADOR_FEIRA"
    ADMINISTRADOR = "ADMINISTRADOR"


class Usuario:
    def __init__(self, id, nome, email, cpf, senhaHash, tipoPerfil):
        self.id = id
        self.nome = nome
        self.email = email
        self.cpf = cpf
        self.senhaHash = senhaHash      # hash da senha, nunca a senha original
        self.tipoPerfil = tipoPerfil    # TipoPerfil

    def obterTipoPerfil(self):
        return self.tipoPerfil


class Sessao:
    """Guarda "quem está logado". `armazenamento` é um dicionário que sobrevive entre
    requisições (no Flask, o objeto `session`, que fica num cookie assinado)."""
    CHAVE = "id_usuario"

    def __init__(self, armazenamento):
        self._armazenamento = armazenamento
        self.usuarioAutenticado = None
        self.ativa = self.CHAVE in armazenamento

    def iniciar(self, usuario):
        self._armazenamento.clear()     # descarta qualquer sessão anterior
        self._armazenamento[self.CHAVE] = usuario.id
        self.usuarioAutenticado = usuario
        self.ativa = True

    def encerrar(self):
        self._armazenamento.clear()
        self.usuarioAutenticado = None
        self.ativa = False

    def idLogado(self):
        return self._armazenamento.get(self.CHAVE)
