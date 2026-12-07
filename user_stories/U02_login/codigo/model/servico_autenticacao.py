import re

from werkzeug.security import check_password_hash

from model.repositorio_usuario import RepositorioUsuario


class ServicoAutenticacao:
    """Regras do login: achar o usuário, conferir a senha, abrir a sessão."""

    def __init__(self, repositorio=None):
        self.repositorio = repositorio or RepositorioUsuario()

    def autenticar(self, identificador, senha, sessao):
        usuario = self._buscarUsuario(identificador)
        if usuario is None or not self.validarSenha(senha, usuario.senhaHash):
            return False
        sessao.iniciar(usuario)
        return True

    def validarSenha(self, senha, senhaHash):
        return check_password_hash(senhaHash, senha)

    def _buscarUsuario(self, identificador):
        identificador = identificador.strip()
        if "@" in identificador:                              # parece e-mail
            return self.repositorio.buscarEmail(identificador.lower())
        return self.repositorio.buscarCPF(re.sub(r"\D", "", identificador))   # CPF: só dígitos

    def usuarioLogado(self, sessao):
        idUsuario = sessao.idLogado()
        return self.repositorio.buscarId(idUsuario) if idUsuario is not None else None

    def encerrarSessao(self, sessao):
        sessao.encerrar()
