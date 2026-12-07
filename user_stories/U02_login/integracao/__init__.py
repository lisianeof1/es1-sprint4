"""Liga a U.02 (login) ao sistema integrado.

O código da US (pasta ../codigo) já é web (Flask): rotas_login.py + TelaLogin + LoginController
+ ServicoAutenticacao + RepositorioUsuario. Aqui só:
  * carregamos o código sem alterá-lo;
  * entregamos o `model.db` que o RepositorioUsuario importa (no repositório original ele
    ficava em outra pasta) — é o banco único do sistema (nucleo/db.py);
  * registramos o blueprint. A tabela `usuario` do banco único é idêntica à do schema.sql da US.
"""
from pathlib import Path

from nucleo import db as banco_unico
from nucleo.carregador import carregar_us

CODIGO = Path(__file__).resolve().parent.parent / "codigo"

US = carregar_us(CODIGO, "view.rotas_login", injetar={"model.db": banco_unico})
bp = US.view_rotas_login.bp          # rotas: /login/ (GET e POST), /login/painel, /login/sair


def registrar(app):
    app.register_blueprint(bp)
