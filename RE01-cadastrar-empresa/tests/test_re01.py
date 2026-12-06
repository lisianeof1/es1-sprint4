"""Testes da RE.01 - Cadastrar empresa. Executar com: python -m unittest -v"""
import unittest

from impulso.main import montar_sistema
from impulso.model.dados_empresa import DadosEmpresa
from impulso.model.dados_estande import DadosEstande
from impulso.model.dados_representante import DadosRepresentante
from impulso.model.empresa import Empresa
from impulso.model.status_cadastro import StatusCadastro
from impulso.model.vaga import Vaga

FEIRA_AGENDADA, FEIRA_EM_ANDAMENTO, FEIRA_ENCERRADA = 1, 2, 3


def empresa_valida(**alteracoes):
    dados = dict(razao_social="Tech Soluções Ltda", nome_fantasia="TechSol",
                 cnpj="11.222.333/0001-81", area_atuacao="Tecnologia",
                 descricao="Software", email="contato@techsol.com.br", telefone="16 3351-0000")
    dados.update(alteracoes)
    return DadosEmpresa(**dados)


def representante_valido(**alteracoes):
    dados = dict(nome="Ana Souza", cargo="Recrutadora", email="ana@techsol.com.br",
                 telefone="16 99999-0000")
    dados.update(alteracoes)
    return DadosRepresentante(**dados)


def estande():
    return DadosEstande("logo.png", "https://youtu.be/x",
                        [Vaga("Estágio", "APIs", ["BCC"], ["Python"], "estágio")], [])


class TestCadastrarEmpresa(unittest.TestCase):
    def setUp(self):
        self.controller, self.empresa_dao = montar_sistema()

    def test_lista_apenas_feiras_agendadas_ou_em_andamento(self):        # RN-2
        nomes = [f.nome for f in self.controller.listar_feiras_disponiveis()]
        self.assertEqual(len(nomes), 2)
        self.assertNotIn("Feira de Carreiras 2020", nomes)

    def test_cadastro_valido_fica_pendente_de_aprovacao(self):            # RN-4
        erros = self.controller.cadastrar_empresa(
            FEIRA_EM_ANDAMENTO, empresa_valida(), representante_valido(), estande())
        self.assertEqual(erros, [])
        estandes = self.empresa_dao.listar_estandes()
        self.assertEqual(len(estandes), 1)
        self.assertEqual(estandes[0].status, StatusCadastro.PENDENTE_APROVACAO)

    def test_campos_obrigatorios_da_empresa_e_do_representante(self):     # RN-1
        erros = self.controller.cadastrar_empresa(
            FEIRA_AGENDADA, empresa_valida(razao_social=""), representante_valido(cargo=" "), estande())
        self.assertIn("O campo razão social é obrigatório.", erros)
        self.assertIn("O campo cargo do representante é obrigatório.", erros)
        self.assertEqual(self.empresa_dao.listar_estandes(), [])          # nada é salvo

    def test_cnpj_invalido(self):                                         # RN-4
        self.assertFalse(Empresa(empresa_valida(cnpj="11.111.111/1111-11")).validar_cnpj())
        self.assertFalse(Empresa(empresa_valida(cnpj="123")).validar_cnpj())
        self.assertTrue(Empresa(empresa_valida()).validar_cnpj())

    def test_email_do_representante_deve_ser_unico(self):                 # RN-01 global
        self.controller.cadastrar_empresa(
            FEIRA_EM_ANDAMENTO, empresa_valida(), representante_valido(), estande())
        erros = self.controller.cadastrar_empresa(
            FEIRA_AGENDADA, empresa_valida(cnpj="45.723.174/0001-10"),
            representante_valido(email="ANA@techsol.com.br"), estande())
        self.assertEqual(erros, ["O e-mail do representante já está cadastrado."])

    def test_nao_aceita_feira_encerrada_ou_inexistente(self):             # RN-2
        for id_feira in (FEIRA_ENCERRADA, 99, None):
            erros = self.controller.cadastrar_empresa(
                id_feira, empresa_valida(), representante_valido(), estande())
            self.assertIn("Selecione uma feira disponível.", erros)


if __name__ == "__main__":
    unittest.main()
