# AL.04 — Enviar currículo (Nathalia)

| Camada | Arquivo (em `codigo/`) | Classe |
|---|---|---|
| View | `view/view.py` | `CurriculoView` (usada como está; as mensagens vão para a página) |
| Controller | `controller/controller.py` | `CurriculoController` |
| Model | `model/model.py`, `dao/dao.py` | `Curriculo`, `Empresa`, `Aluno`, `File`, `CurriculoDAO`, `EmpresaDAO` |

`integracao/__init__.py`: rotas `/aluno/<id>/estande/<id>/curriculo/` (upload do PDF e confirmação de substituição).
Testes originais: `cd codigo && python -m unittest discover -s test -t .`
