# Impulso — Plataforma da Feira de Carreiras

Plataforma virtual de apoio à Feira de Carreiras, que aproxima estudantes e empresas
(Engenharia de Software 1 — UFSCar, Grupo 3).

## Estado atual

| Funcionalidade | Responsável | Situação |
|---|---|---|
| OF.03 — Criar feira | _(preencher)_ | Implementada |
| Demais funcionalidades | — | A integrar |

## Arquitetura (MVC)

```
impulso/
├── main.py                  # ponto de entrada (monta as dependências)
├── model/                   # entidades, DTOs e DAOs
│   ├── feira.py
│   ├── feira_dao.py
│   ├── organizador.py
│   ├── registro_operacao.py
│   ├── registro_operacao_dao.py
│   ├── dados_nova_feira.py
│   └── status_feira.py
├── controller/
│   └── criar_feira_controller.py
└── view/
    └── criar_feira_view.py
```

Cada funcionalidade adiciona seus arquivos nessas mesmas pastas
(ex.: `controller/login_controller.py`, `view/tela_login.py`).
Os arquivos `__init__.py` são vazios de propósito: apenas marcam as pastas como pacotes.

## Como executar

Requisitos: Python 3.8 ou superior (somente biblioteca padrão, sem dependências externas).

Na pasta raiz do repositório (a que contém `impulso/`):

```bash
python -m impulso.main
```

Exemplo de uso (formato das datas: `dd/mm/aaaa HH:MM`):

```
=== Criar feira ===
Nome da feira: Feira de Carreiras 2026
Data/hora de início: 10/12/2026 09:00
Data/hora de término: 12/12/2026 18:00
Feira criada com sucesso
```

## OF.03 — Criar feira

Regras implementadas:

- A data de término deve ser posterior à de início (RN-1).
- O status inicial depende do período: `AGENDADA`, `EM_ANDAMENTO` ou `ENCERRADA` (RN-2).
- A criação registra timestamp e usuário responsável em `RegistroOperacao` (RN-3).
- A `Feira` guarda o `Organizador` que a criou (dono da feira).
- Se houver qualquer erro de validação, nada é salvo.

## Pendências para a integração

- Unificar `Feira` e `FeiraDAO` com as demais funcionalidades (OF.04, AL.04 etc.).
- `Organizador` deve herdar de `Usuario` (modelo conceitual e login U.02).
- Trocar a persistência em memória por um banco compartilhado (ex.: SQLite).
- Obter o organizador a partir da sessão do login, em vez do usuário fixo de `main.py`.

## Fluxo de trabalho no Git

- Uma branch por funcionalidade (`feature/of03-criar-feira`).
- Pull request para a `main`, com revisão de pelo menos um colega.