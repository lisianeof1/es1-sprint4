"""Testes da AL.06 (Agendar bate-papo). Rodar com:  python -m unittest discover -s tests -t ."""
import os
import tempfile
import unittest

os.environ["IMPULSO_DB"] = os.path.join(tempfile.mkdtemp(), "teste_al06.db")   # banco isolado

from app import app                                      # noqa: E402
from model import db                                     # noqa: E402
from model.db import consultar, executar                 # noqa: E402
from view import rotas_al06                              # noqa: E402

URL = "/aluno/{a}/estande/{e}/agendar/"


class TestAL06(unittest.TestCase):
    def setUp(self):
        # cada teste começa com o banco recém-criado (schema + seed) e sem telas abertas
        if os.path.exists(db.DB_PATH):
            os.remove(db.DB_PATH)
        db.inicializar()
        rotas_al06._telas.clear()
        self.client = app.test_client()

    def html(self, resposta):
        return resposta.get_data(as_text=True)

    def test_1_lista_so_horarios_livres(self):
        html = self.html(self.client.get(URL.format(a=1, e=1)))
        self.assertIn("TechNova", html)
        self.assertIn('value="1"', html)
        self.assertIn('value="4"', html)
        self.assertNotIn('value="3"', html)                       # horário 3 já está reservado

    def test_1_sem_horarios(self):
        html = self.html(self.client.get(URL.format(a=1, e=3)))
        self.assertIn("Não há horários disponíveis no momento", html)

    def test_2_solicitar_com_sucesso(self):
        self.client.get(URL.format(a=2, e=2))
        html = self.html(self.client.post(URL.format(a=2, e=2), data={"idHorario": 5}))
        self.assertIn("Solicitação de bate-papo enviada com sucesso", html)
        s = consultar("SELECT * FROM solicitacao_bate_papo")
        self.assertEqual(len(s), 1)
        self.assertEqual((s[0]["id_aluno"], s[0]["id_horario"], s[0]["status"]), (2, 5, "PENDENTE"))
        # o horário NÃO fica reservado: só quando o representante aceita (RN-4)
        self.assertEqual(consultar("SELECT reservado FROM horario WHERE id_horario = 5")[0][0], 0)
        # RN-6: a empresa entrou nos contatos do aluno como BATE_PAPO
        c = consultar("SELECT * FROM contato WHERE id_aluno = 2 AND id_empresa = 2")
        self.assertEqual(c[0]["tipos_relacao"], "BATE_PAPO")

    def test_2_contato_existente_nao_duplica(self):
        # Ana já tem a TechNova como contato (currículo)
        self.client.get(URL.format(a=1, e=1))
        self.client.post(URL.format(a=1, e=1), data={"idHorario": 1})
        c = consultar("SELECT * FROM contato WHERE id_aluno = 1 AND id_empresa = 1")
        self.assertEqual(len(c), 1)
        self.assertEqual(c[0]["tipos_relacao"], "CURRICULO,BATE_PAPO")

    def test_2_horario_deixou_de_estar_disponivel(self):
        self.client.get(URL.format(a=1, e=1))
        executar("UPDATE horario SET reservado = 1 WHERE id_horario = 2")   # outro pedido foi aceito
        html = self.html(self.client.post(URL.format(a=1, e=1), data={"idHorario": 2}))
        self.assertIn("O horário selecionado não está mais disponível", html)
        self.assertEqual(consultar("SELECT COUNT(*) FROM solicitacao_bate_papo")[0][0], 0)

    def test_2_confirmar_sem_ver_horarios_volta_ao_passo_1(self):
        resposta = self.client.post(URL.format(a=1, e=1), data={"idHorario": 1})
        self.assertEqual(resposta.status_code, 302)
        self.assertEqual(consultar("SELECT COUNT(*) FROM solicitacao_bate_papo")[0][0], 0)


if __name__ == "__main__":
    unittest.main()
