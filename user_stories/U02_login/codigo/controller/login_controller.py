from model.servico_autenticacao import ServicoAutenticacao


class LoginController:
    """Recebe o pedido da tela, valida os campos e delega ao serviço."""

    def __init__(self, servico=None):
        self.servico = servico or ServicoAutenticacao()

    def validarCampos(self, identificador, senha):
        return bool(identificador and identificador.strip() and senha)

    def realizarLogin(self, identificador, senha, sessao):
        """Devolve (deu_certo, mensagem_de_erro)."""
        if not self.validarCampos(identificador, senha):
            return False, "Preencha o e-mail ou CPF e a senha."
        if not self.servico.autenticar(identificador, senha, sessao):
            # Mesma mensagem para "usuário não existe" e "senha errada": não revela quais e-mails/CPFs existem.
            return False, "E-mail/CPF ou senha incorretos."
        return True, None

    def obterUsuarioLogado(self, sessao):
        return self.servico.usuarioLogado(sessao)

    def encerrarSessao(self, sessao):
        self.servico.encerrarSessao(sessao)
