# OF.03 — Criar feira (Gustavo)

| Camada | Arquivo | Classe |
|---|---|---|
| View | `codigo/impulso/view/criar_feira_view.py` (console) → `integracao/tela_web.py` (web) | `CriarFeiraView` → `CriarFeiraViewWeb` |
| Controller | `codigo/impulso/controller/criar_feira_controller.py` | `CriarFeiraController` |
| Model | `codigo/impulso/model/` | `Feira`, `DadosNovaFeira`, `Organizador`, `RegistroOperacao`, `StatusFeira`, `FeiraDAO`, `RegistroOperacaoDAO` |

`integracao/persistencia_sqlite.py`: `FeiraDAO` e `RegistroOperacaoDAO` gravando no banco (mesma interface).
`integracao/__init__.py`: rotas `GET/POST /organizador/feiras/`.

Correções de empacotamento feitas em `codigo/` (a OF.03 original não rodava):
`status_feira.py` continha o `DadosNovaFeira` em vez do enum `StatusFeira`, e os arquivos
`registro_operação*.py` tinham acento no nome (o import é `registro_operacao`).
Versão de console continua funcionando: `cd codigo && python -m impulso.main`.
