"""Carrega as classes da OF.03 (pasta ../codigo/impulso) sem alterá-las."""
from pathlib import Path

from nucleo.carregador import carregar_us

CODIGO = Path(__file__).resolve().parent.parent / "codigo"

_m = carregar_us(CODIGO,
                 "impulso.model.feira", "impulso.model.feira_dao", "impulso.model.dados_nova_feira",
                 "impulso.model.organizador", "impulso.model.registro_operacao_dao",
                 "impulso.controller.criar_feira_controller", "impulso.view.criar_feira_view")

Feira = _m.impulso_model_feira.Feira
FeiraDAO = _m.impulso_model_feira_dao.FeiraDAO
DadosNovaFeira = _m.impulso_model_dados_nova_feira.DadosNovaFeira
Organizador = _m.impulso_model_organizador.Organizador
RegistroOperacaoDAO = _m.impulso_model_registro_operacao_dao.RegistroOperacaoDAO
CriarFeiraController = _m.impulso_controller_criar_feira_controller.CriarFeiraController
CriarFeiraView = _m.impulso_view_criar_feira_view.CriarFeiraView
