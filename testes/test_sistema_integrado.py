"""Testes do sistema integrado: cada user story pelo navegador (cliente de teste do Flask)
e o fluxo completo entre elas.

Rodar na pasta do projeto:   python -m unittest discover -s testes -v
Usa um banco temporário: não mexe no banco usado na apresentação.
"""
import io
import os
import shutil
import sys
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
os.environ["IMPULSO_DB"] = os.path.join(tempfile.mkdtemp(), "teste.db")   # banco isolado

import app as sistema                                                   # noqa: E402
from nucleo import db                                                   # noqa: E402
from nucleo.db import consultar, consultar_um, executar                 # noqa: E402
from user_stories.AL04_enviar_curriculo import integracao as AL04       # noqa: E402
from user_stories.AL06_agendar_bate_papo import integracao as AL06      # noqa: E402

PDF = b"%PDF-1.4\n% curriculo de teste\n"


class Base(unittest.TestCase):
    def setUp(self):
        db.inicializar(recriar=True)
        AL06.rotas._telas.clear()
        for sessao in AL04._sessoes.values():
            sessao.conexao.close()
        AL04._sessoes.clear()
        self.client = sistema.app.test_client()

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(AL04.PASTA_CURRICULOS, ignore_errors=True)

    def entrar(self, email, senha):
        return self.client.post("/login/", data={"identificador": email, "senha": senha})

    def html(self, resposta):
        return resposta.get_data(as_text=True)

    def enviar_cv(self, id_aluno, id_estande, nome="cv.pdf", conteudo=PDF):
        return self.client.post(f"/aluno/{id_aluno}/estande/{id_estande}/curriculo/",
                                data={"arquivo": (io.BytesIO(conteudo), nome)},
                                content_type="multipart/form-data")


class TestU02Login(Base):
    def test_tela_e_campos_vazios(self):
        self.assertIn("E-mail ou CPF", self.html(self.client.get("/login/")))
        self.assertIn("Preencha", self.html(self.entrar("", "")))

    def test_credenciais_invalidas(self):
        self.assertIn("incorretos", self.html(self.entrar("ana@aluno.com", "errada")))
        self.assertIn("incorretos", self.html(self.entrar("ninguem@x.com", "aluno123")))

    def test_login_email_e_cpf(self):
        self.assertEqual(self.entrar("ANA@aluno.com", "aluno123").status_code, 302)
        self.assertIn("Olá, Ana Souza", self.html(self.client.get("/login/painel")))
        self.client.post("/login/sair")
        self.entrar("666.666.666-66", "empresa123")
        self.assertIn("REPRESENTANTE_EMPRESA", self.html(self.client.get("/login/painel")))

    def test_exige_login_e_respeita_perfil(self):
        self.assertEqual(self.client.get("/aluno/1/").status_code, 302)
        self.entrar("ana@aluno.com", "aluno123")
        self.assertEqual(self.client.get("/aluno/2/").status_code, 403)               # outro aluno
        self.assertEqual(self.client.get("/organizador/feiras/").status_code, 403)    # outro perfil
        self.assertEqual(self.client.get("/representante/1/candidatos/").status_code, 403)


class TestOF03CriarFeira(Base):
    def setUp(self):
        super().setUp()
        self.entrar("organizacao@impulso.com", "feira123")

    def criar(self, nome, inicio, termino):
        return self.html(self.client.post("/organizador/feiras/", data={
            "nome": nome, "inicio": inicio.strftime("%Y-%m-%dT%H:%M"), "termino": termino.strftime("%Y-%m-%dT%H:%M")}))

    def test_cria_com_status_conforme_periodo(self):
        agora = datetime.now()
        self.assertIn("Feira criada com sucesso", self.criar("Feira Nova", agora + timedelta(days=5), agora + timedelta(days=6)))
        f = consultar_um("SELECT * FROM feira WHERE nome = 'Feira Nova'")
        self.assertEqual((f["status"], f["id_organizador"]), ("Agendada", 9))
        self.assertIsNotNone(consultar_um(
            "SELECT 1 FROM registro_operacao WHERE descricao = 'Criação da feira' AND id_responsavel = 9 "
            "AND data_hora > ?", ((agora - timedelta(minutes=1)).isoformat(),)))      # RN-3

    def test_periodo_invalido_e_campos_vazios(self):
        agora = datetime.now()
        html = self.criar("X", agora + timedelta(days=5), agora + timedelta(days=2))
        self.assertIn("A data de término deve ser posterior à de início", html)
        html = self.html(self.client.post("/organizador/feiras/", data={"nome": "", "inicio": "", "termino": ""}))
        self.assertIn("O nome da feira é obrigatório.", html)
        self.assertEqual(consultar("SELECT COUNT(*) FROM feira")[0][0], 2)            # nada salvo


FORM_RE01 = {
    "id_feira": "1", "razao_social": "Solar Tech Ltda", "nome_fantasia": "SolarTech", "cnpj": "12.345.678/0001-95",
    "area_atuacao": "Energia", "descricao": "Painéis solares", "email_empresa": "rh@solartech.com",
    "telefone_empresa": "16 3333-0000", "rep_nome": "Rafaela Dias", "rep_cargo": "RH",
    "rep_email": "rafaela@empresa.com", "rep_telefone": "16 98888-0000", "video_url": "",
    "vaga_titulo": "Estágio Backend", "vaga_descricao": "APIs", "vaga_cursos": "Ciência da Computação",
    "vaga_habilidades": "Python, SQL, Flask, Git", "vaga_modalidade": "estágio",
}


class TestRE01CadastrarEmpresa(Base):
    def setUp(self):
        super().setUp()
        self.entrar("rafaela@empresa.com", "empresa123")

    def test_lista_so_feiras_disponiveis(self):
        html = self.html(self.client.get("/representante/empresa/"))
        self.assertIn("Feira de Carreiras UFSCar", html)
        self.assertIn("SEMEC", html)

    def test_cadastro_valido_fica_pendente(self):
        html = self.html(self.client.post("/representante/empresa/", data=FORM_RE01))
        self.assertIn("Cadastro enviado. Pendente de aprovação", html)
        e = consultar_um("SELECT * FROM empresa WHERE nome = 'SolarTech'")
        s = consultar_um("SELECT * FROM estande WHERE id_empresa = ?", (e["id_empresa"],))
        self.assertEqual((e["cnpj"], s["status"], s["publicado"]), ("12345678000195", "PENDENTE_APROVACAO", 0))
        self.assertEqual(consultar_um("SELECT requisitos FROM vaga WHERE id_estande = ?", (s["id_estande"],))[0],
                         "Python,SQL,Flask,Git")
        self.assertEqual(consultar_um("SELECT id_usuario FROM representante WHERE id_empresa = ?",
                                      (e["id_empresa"],))[0], 8)

    def test_dados_invalidos_nao_salvam(self):
        html = self.html(self.client.post("/representante/empresa/",
                                          data={**FORM_RE01, "cnpj": "11.111.111/1111-11", "razao_social": "", "id_feira": ""}))
        self.assertIn("O CNPJ informado é inválido.", html)
        self.assertIn("O campo razão social é obrigatório.", html)
        self.assertIn("Selecione uma feira disponível.", html)
        self.assertIsNone(consultar_um("SELECT 1 FROM empresa WHERE nome = 'SolarTech'"))

    def test_email_ja_cadastrado(self):
        html = self.html(self.client.post("/representante/empresa/", data={**FORM_RE01, "rep_email": "marina@technova.com"}))
        self.assertIn("O e-mail do representante já está cadastrado.", html)


class TestAL04EnviarCurriculo(Base):
    def setUp(self):
        super().setUp()
        self.entrar("ana@aluno.com", "aluno123")

    def test_primeiro_envio_chega_ao_representante(self):
        self.assertIn("Currículo enviado com sucesso", self.html(self.enviar_cv(1, 1, "ana.pdf")))
        cv = consultar_um("SELECT * FROM curriculo WHERE aluno_id = 1 AND empresa_id = 1")
        self.assertTrue(Path(cv["caminho_arquivo"]).exists())
        self.client.post("/login/sair")
        self.entrar("marina@technova.com", "empresa123")
        html = self.html(self.client.get("/representante/1/candidatos/"))
        self.assertLess(html.index("Ana Souza"), html.index("Carla Mendes"))      # Ana é a mais compatível

    def test_arquivo_invalido(self):
        self.assertIn("Envie um PDF válido", self.html(self.enviar_cv(1, 1, "cv.docx")))
        self.assertIn("Envie um PDF válido", self.html(self.enviar_cv(1, 1, "grande.pdf", b"0" * (6 * 1024 * 1024))))
        self.assertEqual(consultar("SELECT COUNT(*) FROM curriculo WHERE aluno_id = 1")[0][0], 0)

    def test_substituir_e_manter(self):
        self.enviar_cv(1, 1, "v1.pdf")
        self.assertIn("Você já enviou. Deseja substituir?", self.html(self.enviar_cv(1, 1, "v2.pdf")))
        self.assertIn("Envio cancelado", self.html(self.client.post("/aluno/1/estande/1/curriculo/confirmar",
                                                                    data={"confirmar": "nao"})))
        self.assertEqual(consultar_um("SELECT nome_arquivo FROM curriculo WHERE aluno_id = 1")[0], "v1.pdf")
        self.enviar_cv(1, 1, "v3.pdf")
        self.assertIn("Currículo substituído com sucesso",
                      self.html(self.client.post("/aluno/1/estande/1/curriculo/confirmar", data={"confirmar": "sim"})))
        self.assertEqual(consultar_um("SELECT nome_arquivo FROM curriculo WHERE aluno_id = 1")[0], "v3.pdf")
        self.assertEqual(consultar("SELECT COUNT(*) FROM curriculo WHERE aluno_id = 1")[0][0], 1)

    def test_empresa_nao_aprovada(self):                     # estande 4 (Verde Energia) está pendente
        self.assertIn("Essa empresa não consegue receber currículos", self.html(self.enviar_cv(1, 4)))


class TestAL06AgendarBatePapo(Base):
    def setUp(self):
        super().setUp()
        self.entrar("bruno@aluno.com", "aluno123")

    def test_solicitar_registra_pendente_e_contato(self):
        html = self.html(self.client.get("/aluno/2/estande/1/agendar/"))
        self.assertIn('value="1"', html)
        self.assertNotIn('value="3"', html)                  # horário reservado não aparece
        html = self.html(self.client.post("/aluno/2/estande/1/agendar/", data={"idHorario": 1}))
        self.assertIn("Solicitação de bate-papo enviada com sucesso", html)
        s = consultar_um("SELECT * FROM solicitacao_bate_papo")
        self.assertEqual((s["id_aluno"], s["id_horario"], s["status"]), (2, 1, "PENDENTE"))
        self.assertEqual(consultar_um("SELECT reservado FROM horario WHERE id_horario = 1")[0], 0)   # RN-4
        self.assertEqual(consultar_um("SELECT tipos_relacao FROM contato WHERE id_aluno = 2 AND id_empresa = 1")[0],
                         "CURRICULO,BATE_PAPO")              # RN-6 sem duplicar contato

    def test_sem_horarios_e_horario_tomado(self):
        self.assertIn("Não há horários disponíveis no momento", self.html(self.client.get("/aluno/2/estande/3/agendar/")))
        self.client.get("/aluno/2/estande/2/agendar/")
        executar("UPDATE horario SET reservado = 1 WHERE id_horario = 5")
        html = self.html(self.client.post("/aluno/2/estande/2/agendar/", data={"idHorario": 5}))
        self.assertIn("O horário selecionado não está mais disponível", html)


class TestRE02VisualizarCurriculos(Base):
    def test_lista_perfil_curriculo_e_interesse(self):
        self.entrar("marina@technova.com", "empresa123")
        self.assertIn("Carla Mendes", self.html(self.client.get("/representante/1/candidatos/")))
        self.assertIn("Pandas", self.html(self.client.get("/representante/1/candidatos/3?ver=perfil")))
        self.assertIn("carla_mendes.pdf", self.html(self.client.get("/representante/1/candidatos/3?ver=curriculo")))
        r = self.client.post("/representante/1/candidatos/3/interesse", data={"tipo": "REUNIAO"})
        self.assertIn("Reunião solicitada", self.html(r))
        self.assertEqual(self.client.get("/representante/1/candidatos/1").status_code, 404)   # Ana não enviou

    def test_sem_candidatos_e_outra_empresa(self):
        self.entrar("paulo@mecanica.com", "empresa123")
        self.assertIn("Nenhum currículo recebido", self.html(self.client.get("/representante/2/candidatos/")))
        self.assertEqual(self.client.get("/representante/1/candidatos/").status_code, 403)


class TestPreCondicoes(Base):
    def test_feira_fora_do_periodo_bloqueia_aluno_e_representante(self):
        executar("UPDATE feira SET data_hora_inicio = ?, data_hora_termino = ? WHERE id_feira = 1",
                 ((datetime.now() + timedelta(days=3)).isoformat(), (datetime.now() + timedelta(days=4)).isoformat()))
        self.entrar("ana@aluno.com", "aluno123")
        self.assertIn("Feira fora do período", self.html(self.client.get("/aluno/1/estande/1/agendar/")))
        self.assertIn("Feira fora do período", self.html(self.client.get("/aluno/1/estande/1/curriculo/")))
        self.assertNotIn("TechNova", self.html(self.client.get("/aluno/1/")))
        self.client.post("/login/sair")
        self.entrar("marina@technova.com", "empresa123")
        self.assertIn("Feira fora do período", self.html(self.client.get("/representante/1/candidatos/")))


class TestFluxoCompleto(Base):
    """OF.03 -> RE.01 -> (OF.01) -> (horários) -> AL.04 + AL.06 -> RE.02, tudo pela interface."""

    def test_de_ponta_a_ponta(self):
        agora = datetime.now()
        # OF.03: organização cria uma feira em andamento
        self.entrar("organizacao@impulso.com", "feira123")
        self.client.post("/organizador/feiras/", data={
            "nome": "Feira Integrada", "inicio": (agora - timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M"),
            "termino": (agora + timedelta(days=2)).strftime("%Y-%m-%dT%H:%M")})
        id_feira = consultar_um("SELECT id_feira FROM feira WHERE nome = 'Feira Integrada'")[0]
        self.client.post("/login/sair")

        # RE.01: representante cadastra a empresa nessa feira
        self.entrar("rafaela@empresa.com", "empresa123")
        self.client.post("/representante/empresa/", data={**FORM_RE01, "id_feira": str(id_feira)})
        rep = consultar_um("SELECT * FROM representante WHERE id_usuario = 8")
        estande = consultar_um("SELECT * FROM estande WHERE id_empresa = ?", (rep["id_empresa"],))
        self.assertEqual(estande["id_feira"], id_feira)
        self.client.post("/login/sair")

        # aluno ainda não vê o estande (pendente)
        self.entrar("ana@aluno.com", "aluno123")
        self.assertNotIn("SolarTech", self.html(self.client.get("/aluno/1/")))
        self.client.post("/login/sair")

        # OF.01 (apoio): organização aprova
        self.entrar("organizacao@impulso.com", "feira123")
        self.assertIn("SolarTech", self.html(self.client.get("/organizador/aprovacoes/")))
        self.client.post(f"/organizador/aprovacoes/{estande['id_estande']}", data={"acao": "aprovar"})
        self.client.post("/login/sair")

        # horários (apoio): representante abre um horário
        self.entrar("rafaela@empresa.com", "empresa123")
        self.client.post(f"/representante/{rep['id_representante']}/horarios/",
                         data={"inicio": (agora + timedelta(days=1)).strftime("%Y-%m-%dT%H:%M"), "duracao": "20"})
        id_horario = consultar_um("SELECT id_horario FROM horario WHERE id_estande = ?", (estande["id_estande"],))[0]
        self.client.post("/login/sair")

        # AL.04 + AL.06: aluna vê o estande, envia currículo e pede bate-papo
        self.entrar("ana@aluno.com", "aluno123")
        self.assertIn("SolarTech", self.html(self.client.get("/aluno/1/")))
        self.assertIn("Currículo enviado com sucesso", self.html(self.enviar_cv(1, estande["id_estande"], "ana.pdf")))
        self.client.get(f"/aluno/1/estande/{estande['id_estande']}/agendar/")
        html = self.html(self.client.post(f"/aluno/1/estande/{estande['id_estande']}/agendar/", data={"idHorario": id_horario}))
        self.assertIn("Solicitação de bate-papo enviada com sucesso", html)
        self.client.post("/login/sair")

        # RE.02: representante vê a candidata com 100% de compatibilidade
        self.entrar("rafaela@empresa.com", "empresa123")
        html = self.html(self.client.get(f"/representante/{rep['id_representante']}/candidatos/"))
        self.assertIn("Ana Souza", html)
        self.assertIn("100% dos requisitos", html)


if __name__ == "__main__":
    unittest.main()
