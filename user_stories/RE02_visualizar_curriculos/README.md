# RE.02 — Visualizar currículos e perfis (Lisiane)

| Camada | Arquivo (em `codigo/`) | Classe |
|---|---|---|
| View | `view/rotas_re02.py`, `view/tela_candidatos.py`, `templates/candidatos.html` | rotas Flask + `TelaCandidatos` |
| Controller | `controller/candidatos_controller.py` | `CandidatosController` |
| Model | `model/servico_candidatos.py`, `model/candidato_dao.py`, `model/entidades.py` | `ServicoCandidatos`, `CandidatoDAO`, `Candidato`, `Vaga` |

`integracao/__init__.py`: registra as rotas e verifica a pré-condição "evento Em andamento".
Os currículos vêm da tabela que a AL.04 grava (colunas `id_aluno`, `arquivo`, `data_envio` são apelidos no banco único).
