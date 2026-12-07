"""Carrega as classes da AL.04 (pasta ../codigo) sem alterá-las."""
from pathlib import Path

from nucleo.carregador import carregar_us

CODIGO = Path(__file__).resolve().parent.parent / "codigo"

_m = carregar_us(CODIGO, "model.model", "dao.dao", "controller.controller", "view.view")

File = _m.model_model.File
Aluno = _m.model_model.Aluno
EmpresaDAO = _m.dao_dao.EmpresaDAO
CurriculoDAO = _m.dao_dao.CurriculoDAO
CurriculoController = _m.controller_controller.CurriculoController
CurriculoView = _m.view_view.CurriculoView
