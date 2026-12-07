"""Apaga o banco e os arquivos enviados e recria tudo com os dados de exemplo.

Use antes de apresentar:   python resetar_banco.py
"""
import os
import shutil
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
os.environ.setdefault("IMPULSO_DB", str(RAIZ / "dados" / "impulso.db"))

from nucleo import db  # noqa: E402

shutil.rmtree(RAIZ / "dados" / "uploads", ignore_errors=True)
db.inicializar(recriar=True)
print(f"Banco recriado em {db.caminho_banco()}")
