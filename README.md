# Impulso — Feira de carreiras virtual

Protótipo da **Sprint 4** de Engenharia de Software 1 (UFSCar, Prof. André Takeshi Endo) — **Grupo 3**.

O Impulso é um ambiente virtual que conecta alunos e recrutadores durante uma semana de feira de carreiras, substituindo a troca de currículos físicos por um "match" digital:

- **Estandes virtuais** com vídeo institucional, materiais e vagas em aberto.
- **Matchmaking com agenda**: o aluno recebe sugestões de empresas e solicita bate-papos; o recrutador aceita, recusa ou reagenda.
- **Perfil inteligente do aluno**: além do currículo, badges de habilidades e projetos de destaque.
- **Feedback e analytics**: relatórios de engajamento para o organizador.

Públicos: **alunos**, **representantes de empresas (recrutadores)** e **organizador** da feira.

## Links

| Item | Link |
|---|---|
| Diagramas (Google Docs) | [Link público](https://docs.google.com/document/d/1F_XolFTo7tTZMTzsLYPbFUIZTOg6bLwwxOvYo0J1aHU/edit?usp=sharing) |

## Equipe e user stories

Cada integrante implementou **uma** user story (definida na Sprint 3), numa pasta própria dentro de `stories/`.

| User story | Responsável | RA | Pasta | 
|---|---|---|---|
| **OF.03** — Criar a feira | Gustavo Bortoleto da Silva | 845575 | `stories/of03_criar_feira/` | 
| **RE.01** — Cadastrar empresa | Juliana Andrade Buono | 845309 | `stories/re01_cadastrar_empresa/` | 
| **AL.04** — Enviar currículo | Nathalia Cristina Cadeu | 831427 | `stories/al04_enviar_curriculo/` | 
| **AL.06** — Agendar bate-papo | Vitória da Silva Costa | 846735 | `stories/al06_agendar_bate_papo/` | 
| **U.02** — Login do usuário | Letícia Viggiani Moura | 846977 | `stories/u02_login/` | 
| **RE.02** — Visualizar currículos e perfis | Lisiane de Oliveira Ferreira | 846974 | `stories/re02_visualizar_curriculos/` | 

## Stack

| Camada | Tecnologia |
|---|---|
| Linguagem | Python 3.10+ |
| Web | Flask 3 (templates Jinja2, HTML/CSS) |
| Persistência | SQLite (módulo `sqlite3` da biblioteca padrão, sem ORM) |
| Testes | `unittest` (biblioteca padrão) |
| Arquitetura | MVC, com DAOs e serviços no Model |

Todas as user stories usam **a mesma stack**, o mesmo banco e a mesma identidade visual.

## Como instalar e executar

Pré-requisitos: [Python 3.10+](https://www.python.org/downloads/) e [Git](https://git-scm.com/downloads).

```bash
# 1. Clonar o repositório
git clone <URL_DO_REPOSITORIO>
cd <PASTA_DO_REPOSITORIO>

# 2. Criar e ativar o ambiente virtual
python -m venv .venv
source .venv/bin/activate          # Mac/Linux
.venv\Scripts\Activate.ps1         # Windows (PowerShell)

# 3. Instalar as dependências
pip install -r requirements.txt

# 4. Executar
python app.py
```

Abra **http://127.0.0.1:5000** no navegador. Para parar o servidor, use `Ctrl+C`.

- O banco `impulso.db` é criado **automaticamente** na primeira execução, com as tabelas e os dados de exemplo de todas as user stories.
- Para **recriar o banco do zero** (por exemplo, depois de mudar um `schema.sql` ou `seed.sql`), pare o servidor, apague o arquivo `impulso.db` e rode `python app.py` de novo.
- No Windows, se o PowerShell bloquear a ativação do ambiente virtual, rode uma vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.

### Testes automatizados

Na raiz do repositório, com o ambiente virtual ativo:

```bash
python -m unittest discover -s stories -p "test_*.py" -t .
```

Cada user story tem seus testes em `stories/<story>/tests/`. Os testes usam um banco temporário e não alteram o `impulso.db`.

## Estrutura do repositório

```
raiz/
├── app.py                        # GERAL: cria o Flask, registra os blueprints de todas as stories
├── requirements.txt              # GERAL: dependências
├── core/
│   └── db.py                     # GERAL: acesso ao SQLite e criação do banco
├── templates/
│   └── base.html                 # GERAL: topo/rodapé de todas as páginas
├── static/
│   └── style.css                 # GERAL: visual compartilhado
└── stories/
    ├── of03_criar_feira/
    ├── re01_cadastrar_empresa/
    ├── al04_enviar_curriculo/
    ├── al06_agendar_bate_papo/
    ├── u02_login/
    └── re02_visualizar_curriculos/
        ├── model/                # entidades, DAOs e serviços
        ├── controller/           # controllers
        ├── view/                 # classes boundary (telas) e rotas Flask
        ├── templates/            # páginas HTML desta story
        ├── tests/                # testes desta story
        ├── schema.sql            # tabelas usadas por esta story
        └── seed.sql              # dados de exemplo desta story
```

### Arquitetura MVC

O fluxo de uma requisição é sempre:

```
Navegador → rota Flask → View (boundary) → Controller → Serviço / DAO (Model) → SQLite
                              ▲                                   │
                              └──────────── dados exibidos ◄──────┘
```

| Camada | Pasta | Responsabilidade |
|---|---|---|
| **View** | `view/` + `templates/` | Mostra os dados e recebe as ações do usuário. Não acessa o banco. |
| **Controller** | `controller/` | Recebe as solicitações da View e delega ao Model. |
| **Model** | `model/` | Regras de negócio (serviços/entidades) e acesso ao banco (DAOs). |

### Convenções do grupo

- **Os nomes de classes seguem os diagramas de classe de projeto** de cada story. Métodos e atributos também; se algum nome for adaptado ao Python (ex.: `snake_case`), o equivalente do diagrama fica em comentário.
- **Cada story só mexe na própria pasta.** Os arquivos `GERAL` (`app.py`, `core/db.py`, `templates/base.html`, `static/style.css`, `requirements.txt`) são compartilhados: avise o grupo antes de alterá-los.
- **Importações** usam o caminho completo a partir da raiz, por exemplo `from core.db import consultar` e `from stories.re02_visualizar_curriculos.model.candidato_dao import CandidatoDAO`.
- **Toda pasta com código Python** (`stories/`, cada story, `model/`, `controller/`, `view/`, `tests/`) precisa de um arquivo `__init__.py` (pode ficar vazio).
- **Templates**: o nome do arquivo começa com o ID da story (ex.: `re02_candidatos.html`), para não haver conflito entre stories. Todos estendem `base.html`.
- **O `app.py` precisa ter a rota `home`** (função `home`), porque `base.html` e as telas usam `url_for('home')`.
- **Cada story registra o seu blueprint no `app.py`**, com o `url_prefix` indicado na tabela de rotas abaixo.

## Banco de dados (SQLite)

- `core/db.py` oferece `conectar()`, `consultar(sql, params)` e `executar(sql, params)`; os DAOs usam essas funções.
- Ao iniciar, o sistema executa o `schema.sql` de **cada** story e, se o banco for novo, o `seed.sql` de cada uma.
- **Regras para evitar conflito entre stories:**
  - tabelas usadas por mais de uma story (`empresa`, `aluno`, ...) devem ter **exatamente a mesma definição** em todos os `schema.sql`;
  - todo `schema.sql` usa `CREATE TABLE IF NOT EXISTS`;
  - todo `seed.sql` usa `INSERT OR IGNORE INTO`, e os dados compartilhados (mesmos IDs e nomes de empresas e alunos) devem ser iguais entre as stories.
- O arquivo `impulso.db` **não vai para o Git** (está no `.gitignore`).

## Rotas por user story

| Story | Rota | O que faz |
|---|---|---|
| RE.02 | `/representante/<idRepresentante>/candidatos/` | Lista de candidatos ordenada por compatibilidade |
| RE.02 | `/representante/<idRepresentante>/candidatos/<idAluno>` | Seleciona um candidato (`?ver=perfil` ou `?ver=curriculo`) |
| RE.02 | `POST /representante/<idRepresentante>/candidatos/<idAluno>/interesse` | Registra o interesse (reunião ou contato) |
| U.02 | `/login/` | Tela de login |
| U.02 | `/login/painel` | Painel do usuário autenticado |
| AL.06 | `/aluno/<idAluno>/estande/<idEstande>/agendar/` | Horários de bate-papo do estande |
| OF.03 | _TODO_ | _TODO_ |
| RE.01 | _TODO_ | _TODO_ |
| AL.04 | _TODO_ | _TODO_ |

---

## Detalhe de cada user story

### RE.02 — Visualizar currículos e perfis

> "Como representante, quero visualizar os currículos recebidos e os perfis sugeridos, para identificar candidatos compatíveis com as vagas oferecidas"

**Responsável:** Lisiane de Oliveira Ferreira · **Pasta:** `stories/re02_visualizar_curriculos/`

**Como testar a demo**

1. Com o sistema rodando, abra **http://127.0.0.1:5000/representante/1/candidatos/** (representante **Marina Alves**, da empresa **TechNova**). A lista aparece ordenada pela compatibilidade com as vagas da empresa:

   | Candidato | Compatibilidade |
   |---|---|
   | Ana Souza | 67% |
   | Carla Mendes | 50% |
   | Bruno Lima | 33% |
   | Eduarda Nunes | 17% |
   | Diego Rocha | 0% |

2. Clique em um candidato e depois em **Ver perfil** (habilidades, áreas de interesse, badges e projetos) ou **Ver currículo** (arquivo e data de envio). **Voltar à lista** retorna à lista completa.
3. Em **Demonstrar interesse**, escolha **Marcar reunião** ou **Entrar em contato** e clique em **Enviar interesse**. Aparece a confirmação e o interesse é gravado na tabela `interesse`.
4. Abra **http://127.0.0.1:5000/representante/2/candidatos/** (representante **Paulo Reis**, da **Mecânica Brasil**, que não recebeu currículos): aparece "Nenhum currículo recebido".

Esses quatro passos cobrem todos os caminhos do diagrama de sequência: lista, escolha entre perfil e currículo, interesse opcional e lista vazia.

**Mapeamento diagrama → código**

| Diagrama de classes | Código |
|---|---|
| `TelaCandidatos` «boundary» | `view/tela_candidatos.py` (rotas em `view/rotas_re02.py`; página em `templates/re02_candidatos.html`) |
| `CandidatosController` «controller» | `controller/candidatos_controller.py` |
| `ServicoCandidatos` «service» | `model/servico_candidatos.py` |
| `CandidatoDAO` «DAO» | `model/candidato_dao.py` |
| `Candidato`, `Vaga` «entity» | `model/entidades.py` |

| Diagrama de sequência | Código |
|---|---|
| `acessarCandidatos(idRepresentante)` | `TelaCandidatos.acessarCandidatos` → `CandidatosController.carregarCandidatos` → `ServicoCandidatos.listarCandidatos` |
| `listarCandidatosPorEmpresa`, `listarVagasPorEmpresa` | `CandidatoDAO` (consultas SQL) |
| `ordenaPorCompatibilidade(candidatos, vagas)` | `ServicoCandidatos.ordenaPorCompatibilidade` |
| `alt [Existem candidatos / Não existem candidatos]` | `TelaCandidatos.exibirCandidatos` / `exibirSemCandidatos` |
| `selecionarCandidato(idAluno)` → `consultarCandidato` → `buscarCandidato` | `TelaCandidatos.selecionarCandidato` → `Controller.consultarCandidato` → `Servico.consultarCandidato` → `CandidatoDAO.buscarCandidato` |
| `alt [Ver perfil / Ver currículo]` | `TelaCandidatos.exibirPerfil` / `exibirCurriculo` |
| `opt [Demonstrar interesse]` | `TelaCandidatos.solicitarInteresse` → `Controller.registrarInteresse` → `Servico.registrarInteresse` → `CandidatoDAO.salvarInteresse` → `exibirConfirmacao` |

**Decisões de implementação**

- **Compatibilidade:** percentual dos requisitos das vagas da empresa que aparecem nas habilidades, nas áreas de interesse ou no curso do candidato (sem diferenciar maiúsculas de minúsculas). Fica no atributo derivado `Candidato.compatibilidade`, que não é gravado no banco. Empates são ordenados pelo nome.
- **Tipos de interesse:** `REUNIAO` ("Marcar reunião") e `CONTATO` ("Entrar em contato"), conforme o DSS.
- **Candidatos de uma empresa:** são os alunos que têm currículo enviado para a empresa do representante. Um representante não acessa candidatos de outra empresa (retorna 404).
- **Currículo:** o arquivo PDF é simulado (nome e data de envio); o envio real é a AL.04.
- **Interesse repetido:** o mesmo tipo de interesse para o mesmo aluno não é gravado duas vezes.

**Testes:** `stories/re02_visualizar_curriculos/tests/test_re02.py` (ordenação, lista, lista vazia, perfil, currículo, acesso indevido e registro de interesse).

---

### OF.03 — Criar a feira

> "Como organizador, quero criar a feira definindo suas datas e horários de início e término, para estabelecer o evento no sistema"

**Responsável:** Gustavo Bortoleto da Silva · **Pasta:** `stories/of03_criar_feira/`

_TODO (Gustavo): preencher "Como testar a demo", "Mapeamento diagrama → código" e "Decisões de implementação", usando como modelo o bloco da RE.02._

---

### RE.01 — Cadastrar empresa

> "Como representante, quero cadastrar minha empresa em um estande virtual, para participar da feira"

**Responsável:** Juliana Andrade Buono · **Pasta:** `stories/re01_cadastrar_empresa/`

_TODO (Juliana): preencher "Como testar a demo", "Mapeamento diagrama → código" e "Decisões de implementação", usando como modelo o bloco da RE.02._

---

### AL.04 — Enviar currículo

> "Como aluno, quero enviar meu currículo, para que o recrutador o receba sem cópia física"

**Responsável:** Nathalia Cristina Cadeu · **Pasta:** `stories/al04_enviar_curriculo/`

_TODO (Nathalia): preencher "Como testar a demo", "Mapeamento diagrama → código" e "Decisões de implementação", usando como modelo o bloco da RE.02._

---

### AL.06 — Agendar bate-papo

> "Como aluno, quero agendar um bate-papo com uma empresa, para evitar filas"

**Responsável:** Vitória da Silva Costa · **Pasta:** `stories/al06_agendar_bate_papo/`

_TODO (Vitória): preencher "Como testar a demo", "Mapeamento diagrama → código" e "Decisões de implementação", usando como modelo o bloco da RE.02._

---

### U.02 — Login do usuário

> "Como usuário, quero fazer login para acessar a plataforma com segurança"

**Responsável:** Letícia Viggiani Moura · **Pasta:** `stories/u02_login/`

_TODO (Letícia): preencher "Como testar a demo" (inclua os e-mails e senhas de teste do `seed.sql`), "Mapeamento diagrama → código" e "Decisões de implementação", usando como modelo o bloco da RE.02._

---

## Fluxo de trabalho no Git

A contribuição de cada integrante é avaliada pelo histórico do GitHub, então:

1. **Configure seu nome e e-mail no Git com o mesmo e-mail da sua conta do GitHub.** Sem isso, os commits não aparecem como seus:
   ```bash
   git config --global user.name "Seu Nome"
   git config --global user.email "email-da-sua-conta-github@exemplo.com"
   ```
   Para conferir: `git log -3 --format="%an <%ae>"`.
2. **Antes de começar a mexer**, atualize sua cópia: `git pull --rebase origin main`.
3. **Faça commits pequenos e frequentes**, com mensagem que começa pelo ID da story:
   ```bash
   git add stories/re02_visualizar_curriculos
   git commit -m "RE.02: ordena candidatos por compatibilidade"
   git push origin main
   ```
4. **Cada pessoa commita a própria parte** (código, testes, `schema.sql`/`seed.sql` e o bloco da sua story neste README).
5. Se o `git push` for rejeitado, alguém enviou algo antes: rode `git pull --rebase origin main` e envie de novo.
6. **Não envie** `.venv/`, `impulso.db`, `__pycache__/` nem arquivos de configuração do editor (já estão no `.gitignore`).
7. Em caso de conflito de merge, resolva com calma (o VS Code mostra *Accept Current / Incoming / Both*) e confirme com o dono do arquivo. Nunca use `git push --force` na `main`.

## Limitações do protótipo

- Nesta Sprint, os fluxos entre stories usam **dados de exemplo e login simulado** (por exemplo, a RE.02 escolhe o representante pela URL); a integração completa com a U.02 (sessão) fica para a próxima etapa.
- Os arquivos de currículo (PDF) são simulados.
- O sistema roda apenas localmente (servidor de desenvolvimento do Flask); não há implantação em produção.
