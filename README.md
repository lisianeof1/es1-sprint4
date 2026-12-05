# Impulso — Feira de carreiras virtual

Protótipo da **Sprint 4** de Engenharia de Software 1 (UFSCar, Prof. André Takeshi Endo) — **Grupo 3**.
O Impulso conecta alunos e recrutadores durante uma feira de carreiras, substituindo a troca de currículos físicos por um "match" digital.

## Links

| Item | Link |
|---|---|
| Diagramas (Google Docs) | _TODO: colar link público_ |
| Apresentação dos diagramas | _TODO: colar link público_ |

## Equipe

| Integrante | RA | User stories |
|---|---|---|
| Gustavo Bortoleto da Silva | 845575 | OF.03, OF.06 _(TODO)_ |
| Nathalia Cristina Cadeu | 831427 | AL.01, AL.04 _(TODO)_ |
| Juliana Andrade Buono | 845309 | RE.01, OF.04 _(TODO)_ |
| Vitória da Silva Costa | 846735 | AL.06, AL.07 _(TODO)_ |
| Letícia Viggiani Moura | 846977 | U.02, U.04 _(TODO)_ |
| Lisiane de Oliveira Ferreira | 846974 | AL.02, **RE.02** |

> Cada integrante implementa **uma** user story na Sprint 4. Apague a(s) que não foram escolhidas.

## Stack

Python 3.10+ · Flask · SQLite (módulo `sqlite3`, sem ORM) · HTML/CSS com Jinja2. Arquitetura **MVC**.

## Instalação e execução

```bash
git clone <URL_DO_REPOSITORIO>
cd impulso

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python app.py                    # ou: flask --app app run
```

Abra <http://127.0.0.1:5000>. O banco `impulso.db` é criado e populado com dados de exemplo na primeira execução
(para recriar, apague o arquivo `impulso.db`).

### Testes

```bash
python -m unittest discover -s tests -t .
```

## Estrutura (MVC)

```
app.py                      # cria o Flask e registra os blueprints de cada user story
model/                      # MODEL: entidades, DAOs, serviços e acesso ao SQLite
  db.py  schema.sql  seed.sql
  entidades.py  candidato_dao.py  servico_candidatos.py     # RE.02
controller/                 # CONTROLLER
  candidatos_controller.py                                  # RE.02
view/                       # VIEW: classes boundary + rotas Flask
  tela_candidatos.py  rotas_re02.py                         # RE.02
templates/  static/         # HTML (Jinja2) e CSS
tests/                      # testes automatizados
```

Convenção: os nomes de classes, métodos e parâmetros seguem **exatamente** os diagramas de classe de projeto
(por isso `camelCase` em Python). O fluxo é sempre `View → Controller → Service → DAO → SQLite`.

## User stories implementadas

| ID | Descrição | Responsável | Status |
|---|---|---|---|
| RE.02 | Visualizar currículos e perfis | Lisiane | ✅ Pronta |
| _TODO_ | _TODO_ | _TODO_ | ⏳ |

---

### RE.02 — Visualizar currículos e perfis

> "Como representante, quero visualizar os currículos recebidos e os perfis sugeridos, para identificar candidatos compatíveis com as vagas oferecidas"

**Como testar a demo**

1. Em `/`, escolha **Marina Alves · TechNova**: a lista aparece ordenada por compatibilidade com as vagas da empresa.
2. Clique em um candidato → **Ver perfil** ou **Ver currículo** → **Voltar à lista**.
3. Marque **Marcar reunião** ou **Entrar em contato** e envie: aparece a confirmação (o interesse é gravado na tabela `interesse`).
4. Volte e escolha **Paulo Reis · Mecânica Brasil**: nenhum currículo recebido, então aparece a mensagem de lista vazia.

**Mapeamento diagrama → código**

| Diagrama | Código |
|---|---|
| `TelaCandidatos` «boundary» | `view/tela_candidatos.py` (+ `templates/candidatos.html`; rotas em `view/rotas_re02.py`) |
| `CandidatosController` «controller» | `controller/candidatos_controller.py` |
| `ServicoCandidatos` «service» | `model/servico_candidatos.py` |
| `CandidatoDAO` «DAO» | `model/candidato_dao.py` |
| `Candidato`, `Vaga` «entity» | `model/entidades.py` |

**Decisões de implementação**

- *Compatibilidade*: percentual dos requisitos das vagas da empresa que aparecem nas habilidades, áreas de interesse ou curso do candidato. Fica no atributo derivado `Candidato.compatibilidade` (não persistido).
- *Tipos de interesse*: `REUNIAO` ("Marcar reunião") e `CONTATO` ("Entrar em contato"), conforme o DSS.
- *Login simulado*: a tela inicial escolhe o representante; o login real é a U.02.
- *Currículo*: o arquivo PDF é simulado (nome e data de envio); o upload real é a AL.04.

---

## Como adicionar a sua user story (para os integrantes)

1. **Banco**: adicione suas tabelas em `model/schema.sql` (`CREATE TABLE IF NOT EXISTS`) e dados de exemplo em `model/seed.sql`.
   Reaproveite as tabelas que já existem (`empresa`, `representante`, `aluno`, `vaga`, `curriculo`) e use `model/db.py` (`consultar`/`executar`) nos seus DAOs.
2. **Model**: crie suas entidades, DAO e serviço em `model/` com os nomes do **seu** diagrama de classes.
3. **Controller**: crie `controller/<nome>_controller.py`.
4. **View**: crie a classe boundary em `view/tela_<nome>.py`, o template em `templates/` (estenda `base.html`) e um *blueprint* em `view/rotas_<id>.py` (use `view/rotas_re02.py` como modelo).
5. **Registre** o blueprint em `app.py` (há comentários indicando onde).
6. **Teste**: crie `tests/test_<id>.py`. Todos os testes devem continuar passando.
7. **Documente**: copie o bloco "RE.02" acima, preencha com a sua user story e atualize a tabela de status.

Se precisar mudar algo em arquivo compartilhado (`app.py`, `db.py`, `base.html`, `style.css`), avise o grupo para evitar conflitos no Git.

### Modelo para copiar

```markdown
### <ID> — <título>
> "<user story>"

**Como testar a demo** — passos numerados
**Mapeamento diagrama → código** — tabela
**Decisões de implementação** — lista
```
