# RE.01 — Cadastrar empresa (Juliana)

| Camada | Arquivo | Classe |
|---|---|---|
| View | `codigo/impulso/view/cadastro_empresa_view.py` (console) → `integracao/tela_web.py` (web) | `CadastroEmpresaView` → `CadastroEmpresaViewWeb` |
| Controller | `codigo/impulso/controller/cadastro_empresa_controller.py` | `CadastroEmpresaController` |
| Model | `codigo/impulso/model/` | `Empresa`, `Representante`, `Estande`, `Vaga`, `Material`, DTOs, `StatusCadastro`, `StatusFeira`, DAOs |

`integracao/persistencia_sqlite.py`: `FeiraDAO`, `EmpresaDAO`, `RepresentanteDAO` gravando no banco (mesma interface).
`integracao/__init__.py`: rotas `GET/POST /representante/empresa/`.
Versão de console e testes originais: `cd codigo && python -m impulso.main --demo` / `python -m unittest`.
