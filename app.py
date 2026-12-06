from flask import Flask, render_template

from model.db import inicializar
from view.rotas_re02 import bp as bp_re02
# from view.rotas_xxx import bp as bp_xxx     # <- integrantes: importem o blueprint da sua user story

app = Flask(__name__)
app.secret_key = os.environ.get("IMPULSO_SECRET", "troque-esta-chave-em-producao")   # assina o cookie de sessão

app.register_blueprint(bp_login)
app.register_blueprint(bp_re02)
# app.register_blueprint(bp_xxx)              # <- e registrem aqui

inicializar()


@app.get("/")
def home():
    # Login simulado (o login real é a user story U.02): escolha quem está usando o sistema.
    representantes = [(1, "Marina Alves", "TechNova"), (2, "Paulo Reis", "Mecânica Brasil")]
    return render_template("home.html", representantes=representantes)


if __name__ == "__main__":
    app.run(debug=True)
