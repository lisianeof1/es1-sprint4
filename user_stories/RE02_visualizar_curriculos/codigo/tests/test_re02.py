"""Testes do RE.02. Rodar com:  python -m unittest discover -s tests -t ."""
import os
import tempfile
import unittest

os.environ["IMPULSO_DB"] = os.path.join(tempfile.mkdtemp(), "teste.db")   # banco isolado

from app import app                                    # noqa: E402
from model.candidato_dao import CandidatoDAO           # noqa: E402
from model.servico_candidatos import ServicoCandidatos  # noqa: E402


class TestRE02(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_ordena_por_compatibilidade(self):
        nomes = [c.nome for c in ServicoCandidatos().listarCandidatos(1)]
        self.assertEqual(nomes[:2], ["Ana Souza", "Carla Mendes"])
        self.assertEqual(nomes[-1], "Diego Rocha")

    def test_lista_candidatos(self):
        r = self.client.get("/representante/1/candidatos/")
        self.assertIn("Ana Souza", r.get_data(as_text=True))

    def test_sem_candidatos(self):
        r = self.client.get("/representante/2/candidatos/")
        self.assertIn("Nenhum currículo recebido", r.get_data(as_text=True))

    def test_perfil_e_curriculo(self):
        self.assertIn("Flask", self.client.get("/representante/1/candidatos/1?ver=perfil").get_data(as_text=True))
        self.assertIn("ana_souza.pdf", self.client.get("/representante/1/candidatos/1?ver=curriculo").get_data(as_text=True))

    def test_aluno_de_outra_empresa_404(self):
        self.assertEqual(self.client.get("/representante/2/candidatos/1").status_code, 404)

    def test_demonstrar_interesse(self):
        r = self.client.post("/representante/1/candidatos/1/interesse", data={"tipo": "REUNIAO"})
        self.assertIn("Reunião solicitada", r.get_data(as_text=True))
        r = self.client.post("/representante/1/candidatos/1/interesse", data={"tipo": "xyz"})
        self.assertIn("Escolha uma opção", r.get_data(as_text=True))
        self.assertIsNotNone(CandidatoDAO().buscarCandidato(1))


if __name__ == "__main__":
    unittest.main()
