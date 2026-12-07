"""Carrega as classes do RE.01 (pasta ../codigo/impulso) sem alterá-las."""
from pathlib import Path

from nucleo.carregador import carregar_us

CODIGO = Path(__file__).resolve().parent.parent / "codigo"

_m = carregar_us(CODIGO,
                 "impulso.model.feira", "impulso.model.feira_dao", "impulso.model.dados_nova_feira",
                 "impulso.model.organizador", "impulso.model.empresa_dao", "impulso.model.representante_dao",
                 "impulso.model.dados_empresa", "impulso.model.dados_representante",
                 "impulso.model.dados_estande", "impulso.model.vaga", "impulso.model.material",
                 "impulso.controller.cadastro_empresa_controller", "impulso.view.cadastro_empresa_view")

Feira = _m.impulso_model_feira.Feira
FeiraDAO = _m.impulso_model_feira_dao.FeiraDAO
DadosNovaFeira = _m.impulso_model_dados_nova_feira.DadosNovaFeira
Organizador = _m.impulso_model_organizador.Organizador
EmpresaDAO = _m.impulso_model_empresa_dao.EmpresaDAO
RepresentanteDAO = _m.impulso_model_representante_dao.RepresentanteDAO
DadosEmpresa = _m.impulso_model_dados_empresa.DadosEmpresa
DadosRepresentante = _m.impulso_model_dados_representante.DadosRepresentante
DadosEstande = _m.impulso_model_dados_estande.DadosEstande
Vaga = _m.impulso_model_vaga.Vaga
Material = _m.impulso_model_material.Material
CadastroEmpresaController = _m.impulso_controller_cadastro_empresa_controller.CadastroEmpresaController
CadastroEmpresaView = _m.impulso_view_cadastro_empresa_view.CadastroEmpresaView
inteiro = _m.impulso_view_cadastro_empresa_view._inteiro     # auxiliares da própria view da US
lista = _m.impulso_view_cadastro_empresa_view._lista
