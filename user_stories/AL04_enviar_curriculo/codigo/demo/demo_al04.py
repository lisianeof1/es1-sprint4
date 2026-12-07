"""Demo do AL.04 integrada a um banco SQLite em memória.

Rodar:  python -m demo.demo_al04
"""

import sqlite3

from controller.controller import CurriculoController
from dao.dao import CurriculoDAO, EmpresaDAO, criar_tabelas
from model.model import Aluno, File
from view.view import CurriculoView


def main() -> None:
    conexao = sqlite3.connect(":memory:")
    criar_tabelas(conexao)
    # Dados que, no projeto completo, vêm do RE.01 / OF.01 (cadastro e aprovação de empresas)
    conexao.executemany("INSERT INTO empresa VALUES (?, ?, ?, ?)", [
        (1, "TechCorp", "APROVADO", 1),
        (2, "Pendente Ltda", "PENDENTE_APROVACAO", 0),
        (3, "SemEstande S/A", "APROVADO", 0),
    ])
    conexao.commit()

    aluna = Aluno(10, "Maria", "maria@estudante.ufscar.br")  # vem do login (U.02)
    view = CurriculoView(aluna)
    CurriculoController(view, CurriculoDAO(conexao), EmpresaDAO(conexao))

    def passo(titulo: str) -> None:
        print(f"\n--- {titulo} ---")

    passo("Empresa com cadastro pendente")
    view.clicar_enviar(2, File("cv.pdf", 200_000))
    passo("Empresa aprovada, mas sem estande publicado")
    view.clicar_enviar(3, File("cv.pdf", 200_000))
    passo("Arquivo que não é PDF")
    view.clicar_enviar(1, File("cv.docx", 200_000))
    passo("PDF grande demais")
    view.clicar_enviar(1, File("cv.pdf", 8 * 1024 * 1024))
    passo("Primeiro envio válido")
    view.clicar_enviar(1, File("cv_v1.pdf", 300_000))
    passo("Novo envio -> pede confirmação -> aluna recusa")
    view.clicar_enviar(1, File("cv_v2.pdf", 310_000))
    view.responder_confirmacao(False)
    passo("Novo envio -> pede confirmação -> aluna confirma")
    view.clicar_enviar(1, File("cv_v3.pdf", 320_000))
    view.responder_confirmacao(True)

    print("\n=== Visão do RE.02: currículos recebidos pela empresa 1 ===")
    for linha in conexao.execute(
            "SELECT aluno_id, nome_arquivo, data_hora_envio FROM curriculo WHERE empresa_id = 1"):
        print(linha)


if __name__ == "__main__":
    main()