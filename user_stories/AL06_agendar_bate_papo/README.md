# AL.06 — Agendar bate-papo (Vitória)

| Camada | Arquivo (em `codigo/`) | Classe |
|---|---|---|
| View | `view/rotas_al06.py`, `view/tela_agendamento.py`, `templates/agendamento.html` | rotas Flask + `AgendamentoView` |
| Controller | `controller/agendamento_controller.py` | `AgendamentoController` |
| Model | `model/entidades.py`, `model/*_dao.py` | `Horario`, `SolicitacaoBatePapo`, `Aluno`, enums, `HorarioDAO`, `SolicitacaoDAO`, `ContatoDAO` |

`integracao/__init__.py`: registra as rotas e verifica a pré-condição "feira Em andamento".
Testes originais: `cd codigo && python -m unittest discover -s tests -t .`
