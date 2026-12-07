"""Carrega o código de cada user story SEM ALTERÁ-LO.

Problema: cada integrante escreveu a sua US como um projeto separado, e várias usam os
mesmos nomes de pacote no topo (`model`, `controller`, `view`, `dao`, `impulso`) com
imports absolutos como `from model.db import consultar`. Num único programa esses nomes
colidiriam (o `model` da AL.06 não é o `model` do RE.02).

Solução: importar cada US isoladamente. Para cada uma:
  1. a pasta `codigo/` da US entra temporariamente no sys.path;
  2. os módulos pedidos são importados (os imports internos da US resolvem normalmente);
  3. a pasta sai do sys.path e os nomes genéricos são retirados do sys.modules,
     liberando-os para a próxima US. Os objetos importados continuam vivos e funcionando.
"""
import importlib
import sys
from types import SimpleNamespace

NOMES_GENERICOS = ("impulso", "model", "controller", "view", "dao")


def _liberar_nomes():
    for nome in list(sys.modules):
        if nome.split(".")[0] in NOMES_GENERICOS:
            del sys.modules[nome]


def carregar_us(pasta_codigo, *modulos, injetar=None):
    """Importa `modulos` (ex.: "controller.login_controller") da pasta da US.

    `injetar` permite fornecer um módulo que a US espera mas não trouxe
    (a U.02 importa `model.db`, que ficava em outra pasta do repositório).
    Devolve um objeto em que `ns.controller_login_controller` é o módulo importado.
    """
    _liberar_nomes()
    sys.path.insert(0, str(pasta_codigo))
    try:
        for nome, modulo in (injetar or {}).items():
            sys.modules[nome] = modulo
        return SimpleNamespace(**{m.replace(".", "_"): importlib.import_module(m) for m in modulos})
    finally:
        sys.path.remove(str(pasta_codigo))
        _liberar_nomes()
