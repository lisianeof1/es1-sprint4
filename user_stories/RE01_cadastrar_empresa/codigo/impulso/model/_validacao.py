"""Funções auxiliares de validação usadas pelas entidades (não aparecem no diagrama)."""
import re
from typing import Optional


def preenchido(valor: Optional[str]) -> bool:
    return isinstance(valor, str) and bool(valor.strip())


def email_valido(email: Optional[str]) -> bool:
    return isinstance(email, str) and re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email.strip()) is not None
