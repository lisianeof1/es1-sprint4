import contextlib
import io
import sqlite3
import unittest

from controller.controller import CurriculoController
from dao.dao import CurriculoDAO, EmpresaDAO, criar_tabelas
from model.model import Aluno, Curriculo, File
from view.view import CurriculoView


class AL04Test(unittest.TestCase):
    def setUp(self):
        self.con = sqlite3.connect(":memory:")
        criar_tabelas(self.con)
        self.con.executemany("INSERT INTO empresa VALUES (?, ?, ?, ?)", [
            (1, "Ok", "APROVADO", 1), (2, "Pendente", "PENDENTE_APROVACAO", 0),
            (3, "SemEstande", "APROVADO", 0)])
        self.con.commit()
        self.view = CurriculoView(Aluno(10, "Maria", "m@x.br"))
        CurriculoController(self.view, CurriculoDAO(self.con), EmpresaDAO(self.con))

    def rodar(self, f):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            f()
        return buf.getvalue().strip()

    def contar(self):
        return self.con.execute("SELECT COUNT(*) FROM curriculo").fetchone()[0]

    def test_empresa_nao_apta(self):
        for id_empresa in (2, 3, 99):
            saida = self.rodar(lambda: self.view.clicar_enviar(id_empresa, File("a.pdf", 10)))
            self.assertEqual(saida, "Essa empresa não consegue receber currículos")
        self.assertEqual(self.contar(), 0)

    def test_invalidos(self):
        for arq in (File("a.docx", 10), File("a.pdf", 6 * 1024 * 1024), File("a", 10), File("a.pdf", 0)):
            self.assertEqual(self.rodar(lambda: self.view.clicar_enviar(1, arq)), "Envie um PDF válido")
        self.assertEqual(self.contar(), 0)

    def test_primeiro_envio(self):
        self.assertEqual(self.rodar(lambda: self.view.clicar_enviar(1, File("a.pdf", 10))),
                         "Currículo enviado com sucesso")
        self.assertEqual(self.contar(), 1)

    def test_substituir(self):
        self.rodar(lambda: self.view.clicar_enviar(1, File("a.pdf", 10)))
        self.assertEqual(self.rodar(lambda: self.view.clicar_enviar(1, File("b.pdf", 20))),
                         "Você já enviou. Deseja substituir?")
        self.assertEqual(self.rodar(lambda: self.view.responder_confirmacao(True)),
                         "Currículo substituído com sucesso")
        self.assertEqual(self.contar(), 1)
        self.assertEqual(self.con.execute("SELECT nome_arquivo FROM curriculo").fetchone()[0], "b.pdf")

    def test_recusar_mantem_anterior(self):
        self.rodar(lambda: self.view.clicar_enviar(1, File("a.pdf", 10)))
        self.rodar(lambda: self.view.clicar_enviar(1, File("b.pdf", 20)))
        self.assertEqual(self.rodar(lambda: self.view.responder_confirmacao(False)), "Envio cancelado")
        self.assertEqual(self.con.execute("SELECT nome_arquivo FROM curriculo").fetchone()[0], "a.pdf")

    def test_mensagem_de_sucesso_volta_ao_normal(self):
        self.rodar(lambda: self.view.clicar_enviar(1, File("a.pdf", 10)))
        self.rodar(lambda: self.view.clicar_enviar(1, File("b.pdf", 20)))
        self.rodar(lambda: self.view.responder_confirmacao(True))
        self.con.execute("DELETE FROM curriculo")
        self.assertEqual(self.rodar(lambda: self.view.clicar_enviar(1, File("c.pdf", 10))),
                         "Currículo enviado com sucesso")

    def test_confirmacao_sem_pendencia_nao_faz_nada(self):
        self.assertEqual(self.rodar(lambda: self.view.responder_confirmacao(True)), "")
        self.assertEqual(self.contar(), 0)


if __name__ == "__main__":
    unittest.main()