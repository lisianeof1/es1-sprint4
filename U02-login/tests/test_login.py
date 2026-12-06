"""Testes do login. Rodar com:  python -m unittest discover -s tests -t ."""
import os
import tempfile
import unittest

os.environ["IMPULSO_DB"] = os.path.join(tempfile.mkdtemp(), "teste.db")   # banco isolado

from app import app  # noqa: E402


class TestLogin(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def entrar(self, identificador, senha):
        return self.client.post("/login/", data={"identificador": identificador, "senha": senha})

    def test_exibe_tela(self):
        self.assertIn("E-mail ou CPF", self.client.get("/login/").get_data(as_text=True))

    def test_campos_vazios(self):
        self.assertIn("Preencha", self.entrar("", "").get_data(as_text=True))

    def test_usuario_inexistente(self):
        self.assertIn("incorretos", self.entrar("ninguem@x.com", "aluno123").get_data(as_text=True))

    def test_senha_incorreta(self):
        self.assertIn("incorretos", self.entrar("ana@impulso.com", "errada").get_data(as_text=True))

    def test_login_por_email(self):
        r = self.entrar("ANA@impulso.com", "aluno123")
        self.assertEqual(r.status_code, 302)
        self.assertIn("Olá, Ana Souza", self.client.get("/login/painel").get_data(as_text=True))

    def test_login_por_cpf_com_mascara(self):
        r = self.entrar("529.982.247-25", "empresa123")
        self.assertEqual(r.status_code, 302)
        self.assertIn("REPRESENTANTE_EMPRESA", self.client.get("/login/painel").get_data(as_text=True))

    def test_painel_exige_login(self):
        self.assertEqual(self.client.get("/login/painel").status_code, 302)

    def test_sair(self):
        self.entrar("ana@impulso.com", "aluno123")
        self.client.post("/login/sair")
        self.assertEqual(self.client.get("/login/painel").status_code, 302)


if __name__ == "__main__":
    unittest.main()
