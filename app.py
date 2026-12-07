"""Impulso — sistema integrado da Sprint 4 (ES1 / UFSCar, Grupo 3).

Executar:   python app.py      e abrir http://127.0.0.1:5000

Este arquivo só MONTA o sistema: cria o banco único, configura onde ficam os templates e
registra as rotas de cada user story. O código de cada US está em user_stories/<US>/.
"""
import os
import sqlite3
import sys
from pathlib import Path

sys.dont_write_bytecode = True                   # não espalha __pycache__ pelas pastas das US

RAIZ = Path(__file__).resolve().parent
# Precisa ser definido ANTES de carregar as US: os model/db.py da AL.06 e do RE.02 leem esta variável.
os.environ.setdefault("IMPULSO_DB", str(RAIZ / "dados" / "impulso.db"))

if sqlite3.sqlite_version_info < (3, 31, 0):
    sys.exit(f"SQLite {sqlite3.sqlite_version} é antigo demais (precisa de 3.31+). Use Python 3.9 ou mais novo.")

from flask import Flask, redirect, url_for                               # noqa: E402
from jinja2 import ChoiceLoader, FileSystemLoader                        # noqa: E402

from nucleo import db, web                                               # noqa: E402

# --- user stories da Sprint 4 ----------------------------------------------------------------
from user_stories.U02_login import integracao as U02                     # noqa: E402
from user_stories.OF03_criar_feira import integracao as OF03             # noqa: E402
from user_stories.RE01_cadastrar_empresa import integracao as RE01       # noqa: E402
from user_stories.AL04_enviar_curriculo import integracao as AL04        # noqa: E402
from user_stories.AL06_agendar_bate_papo import integracao as AL06       # noqa: E402
from user_stories.RE02_visualizar_curriculos import integracao as RE02   # noqa: E402
# --- apoio (necessários para as US acima funcionarem) ------------------------------------------
from apoio import AL01_ver_estandes, OF01_aprovar_cadastros, horarios_bate_papo   # noqa: E402

MODULOS = [U02, OF03, RE01, AL04, AL06, RE02, AL01_ver_estandes, OF01_aprovar_cadastros, horarios_bate_papo]


def criar_app():
    db.inicializar()

    app = Flask(__name__, static_folder="frontend/static", template_folder="frontend/templates")
    app.secret_key = os.environ.get("IMPULSO_SECRET", "troque-esta-chave-em-producao")
    app.config["MAX_CONTENT_LENGTH"] = 20 * 1024 * 1024   # acima do limite da AL.04 (5 MB) para ela mesma recusar

    # Templates: primeiro os compartilhados (base.html), depois os de cada US e do apoio.
    pastas = [RAIZ / "frontend" / "templates",
              *sorted(RAIZ.glob("user_stories/*/integracao/templates")),
              *sorted(RAIZ.glob("user_stories/*/codigo/templates")),
              *sorted(RAIZ.glob("apoio/*/templates"))]
    app.jinja_loader = ChoiceLoader([FileSystemLoader(str(p)) for p in pastas])

    app.before_request(web.verificar_acesso)
    app.context_processor(web.contexto_templates)
    for modulo in MODULOS:
        modulo.registrar(app)

    @app.get("/")
    def home():
        return redirect(url_for("login.painel" if web.usuario_logado() else "login.acessar"))

    @app.errorhandler(413)
    def arquivo_grande(_erro):
        return web.aviso("Arquivo grande demais", "O arquivo passa de 20 MB.", 413)

    return app


app = criar_app()

if __name__ == "__main__":
    app.run(debug=True)
