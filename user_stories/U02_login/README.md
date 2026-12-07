# U.02 — Login do usuário (Letícia)

| Camada | Arquivo (em `codigo/`) | Classe |
|---|---|---|
| View | `view/rotas_login.py`, `view/tela_login.py`, `templates/login.html`, `templates/painel.html` | rotas Flask + `TelaLogin` |
| Controller | `controller/login_controller.py` | `LoginController` |
| Model | `model/servico_autenticacao.py`, `model/repositorio_usuario.py`, `model/entidades_login.py` | `ServicoAutenticacao`, `RepositorioUsuario`, `Usuario`, `Sessao`, `TipoPerfil` |

`integracao/__init__.py`: carrega o código e fornece o `model.db` que o `RepositorioUsuario` importa.
Testar: seção U.02 do README principal.
