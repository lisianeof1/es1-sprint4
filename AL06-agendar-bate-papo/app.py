from flask import Flask, abort, render_template

from model.db import consultar, inicializar
from view.rotas_al06 import bp as bp_al06

app = Flask(__name__)
app.register_blueprint(bp_al06)

inicializar()


@app.get("/")
def home():
    # Login simulado (o login real é a user story U.02): escolha quem está usando o sistema.
    alunos = consultar("SELECT id_aluno, nome, curso FROM aluno ORDER BY id_aluno")
    return render_template("home.html", alunos=alunos)


@app.get("/aluno/<int:idAluno>/")
def estandes(idAluno):
    # Lista simples dos estandes publicados, só para chegar à AL.06 (ver estandes é a AL.01).
    aluno = consultar("SELECT id_aluno, nome FROM aluno WHERE id_aluno = ?", (idAluno,))
    if not aluno:
        abort(404)
    lista = consultar("""SELECT s.id_estande, e.nome,
                                (SELECT COUNT(*) FROM horario h WHERE h.id_estande = s.id_estande AND h.reservado = 0) AS livres
                         FROM estande s JOIN empresa e ON e.id_empresa = s.id_empresa
                         WHERE s.publicado = 1 ORDER BY e.nome""")
    return render_template("estandes.html", aluno=aluno[0], estandes=lista)


if __name__ == "__main__":
    app.run(debug=True)
