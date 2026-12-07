# Impulso — Feira de carreiras virtual (sistema integrado)

Protótipo da **Sprint 4** de Engenharia de Software 1 (UFSCar, Prof. André Takeshi Endo) — **Grupo 3**.
As seis user stories da sprint rodam juntas num único sistema web, com banco compartilhado e login,
para serem testadas em sala.

| Integrante | RA | User story | Pasta |
|---|---|---|---|
| Letícia Viggiani Moura | 846977 | U.02 — Login | `user_stories/U02_login/` |
| Gustavo Bortoleto da Silva | 845575 | OF.03 — Criar feira | `user_stories/OF03_criar_feira/` |
| Juliana Andrade Buono | 845309 | RE.01 — Cadastrar empresa | `user_stories/RE01_cadastrar_empresa/` |
| Nathalia Cristina Cadeu | 831427 | AL.04 — Enviar currículo | `user_stories/AL04_enviar_curriculo/` |
| Vitória da Silva Costa | 846735 | AL.06 — Agendar bate-papo | `user_stories/AL06_agendar_bate_papo/` |
| Lisiane de Oliveira Ferreira | 846974 | RE.02 — Visualizar currículos e perfis | `user_stories/RE02_visualizar_curriculos/` |

## Como rodar

Requisitos: Python 3.9 ou mais novo.

```bash
pip install -r requirements.txt
python resetar_banco.py      # cria o banco com os dados de exemplo (use antes de apresentar)
python app.py                # abra http://127.0.0.1:5000
```

Front-end em HTML, CSS e JavaScript puro; back-end em Python (Flask) com SQLite.

## Estrutura

```
app.py                      monta o sistema (banco, templates, rotas de cada US)
resetar_banco.py            volta o banco ao estado inicial
nucleo/                     infraestrutura compartilhada (não é US)
  schema.sql                banco único, compatível com o SQL de todas as US
  seed.py                   dados de exemplo (feira sempre "Em andamento", horários sempre no futuro)
  carregador.py             importa o código de cada US sem alterá-lo
  web.py                    usuário logado, controle de acesso, menu por perfil, pré-condições
frontend/                   base.html, CSS e JS compartilhados
user_stories/<US>/
  README.md                 mapa das classes (View / Controller / Model) daquela US
  codigo/                   código da US como foi entregue (igual ao repositório)
  integracao/               o que liga a US ao sistema: rotas, View web, DAOs em SQLite, templates
apoio/                      versões mínimas de AL.01, OF.01 e horários, necessárias para testar as US
testes/                     testes automáticos do sistema integrado
```

**Para achar uma US:** abra `user_stories/<US>/README.md`. O código que segue os diagramas está em
`codigo/`; em `integracao/` fica só a ligação com a web e o banco.

### Como o código das US foi preservado

- Nenhum arquivo de `codigo/` foi alterado, exceto dois defeitos de empacotamento da OF.03 (abaixo).
- **U.02, AL.06 e RE.02** já eram web: as rotas, Views, Controllers e templates delas são usados como estão.
- **OF.03 e RE.01** tinham View de console: `integracao/tela_web.py` é uma subclasse da View original com
  os mesmos métodos do diagrama, trocando `input()`/`print()` por formulário e página. Os DAOs em memória
  foram substituídos por subclasses com a **mesma interface** gravando no SQLite (as duas US já marcavam
  isso como pendência).
- **AL.04**: `CurriculoView`, `CurriculoController` e os DAOs são usados como estão (a View já aceitava
  um destino para as mensagens).
- Cada US usava nomes iguais de pacote (`model`, `controller`...). O `nucleo/carregador.py` importa cada
  uma isoladamente, então nenhum import precisou mudar.
- O `nucleo/schema.sql` junta os schemas. Onde duas US chamam a mesma coluna por nomes diferentes
  (AL.04 grava `curriculo.aluno_id`, RE.02 lê `curriculo.id_aluno`), a segunda é uma coluna gerada que
  espelha a primeira. Por isso o SQL de cada US funciona sem mudança.

**Correções na OF.03** (ela não rodava como foi entregue): `model/status_feira.py` continha a classe
`DadosNovaFeira` em vez do enum `StatusFeira` (substituído pela versão correta que já estava no RE.01);
e `registro_operação.py` / `registro_operação_dao.py` tinham acento no nome do arquivo, enquanto o import
é `registro_operacao` (renomeados).

## Contas de teste

Na tela de login há botões que preenchem estas contas.

| Perfil | E-mail | Senha | Observação |
|---|---|---|---|
| Aluna | ana@aluno.com (CPF 111.111.111-11) | aluno123 | ainda não enviou currículo para ninguém |
| Aluno | bruno@aluno.com | aluno123 | já enviou currículo para a TechNova |
| Representante | marina@technova.com | empresa123 | TechNova (aprovada, 4 currículos recebidos) |
| Representante | paulo@mecanica.com | empresa123 | Mecânica Brasil (aprovada, nenhum currículo) |
| Representante | rafaela@empresa.com | empresa123 | **sem empresa**: use para o RE.01 |
| Organização | organizacao@impulso.com | feira123 | |

Também existem: Carla, Diego e Eduarda (alunos, `@aluno.com`, aluno123); DataLab (aprovada, sem
horários); Verde Energia (cadastro **pendente**).

## Roteiro de teste em sala

Rode `python resetar_banco.py` antes. Cada bloco pode ser feito separadamente; o último junta tudo.

### U.02 — Login
1. Entre com `ana@aluno.com` / `aluno123` → painel “Olá, Ana Souza”, perfil ALUNO, menu do aluno.
2. Saia e entre com o CPF `666.666.666-66` / `empresa123` → login da Marina (aceita CPF com máscara).
3. Senha errada → “E-mail/CPF ou senha incorretos.” (mesma mensagem para usuário inexistente).
4. Campos vazios → “Preencha o e-mail ou CPF e a senha.”
5. Logado como aluno, abra `/organizador/feiras/` → “Acesso negado” (cada perfil só vê as suas telas).

### OF.03 — Criar feira (organizacao@impulso.com)
1. Menu **OF.03 Criar feira**. Os botões “Preencher período” ajudam a montar os casos.
2. “em andamento” + nome → “Feira criada com sucesso”; aparece na tabela com status **Em andamento**.
3. Repita com “agendada” e “encerrada” → status **Agendada** / **Encerrada** (RN-2).
4. “término antes do início” → “A data de término deve ser posterior à de início” (RN-1); nada é salvo.
5. Nome vazio → “O nome da feira é obrigatório.”

### RE.01 — Cadastrar empresa (rafaela@empresa.com)
1. Menu **RE.01**. O seletor só lista feiras **Agendada** ou **Em andamento** (RN-2).
2. Envie com campos vazios e CNPJ `11.111.111/1111-11` → lista de erros, nada salvo.
3. E-mail do representante `marina@technova.com` → “O e-mail do representante já está cadastrado.”
4. Preencha tudo com CNPJ **`12.345.678/0001-95`**, feira “Feira de Carreiras UFSCar” e uma vaga com
   habilidades `Python, SQL, Flask, Git` → “Cadastro enviado. Pendente de aprovação”.

### Apoio — aprovar o estande (organizacao@impulso.com)
Menu **OF.01 Aprovar cadastros** → aprove a empresa do passo anterior. A Verde Energia pode ser
rejeitada para mostrar o motivo obrigatório.

### AL.04 — Enviar currículo (ana@aluno.com)
1. Menu **Estandes da feira** → TechNova → **Enviar currículo**.
2. Envie um `.docx` ou um PDF maior que 5 MB → “Envie um PDF válido” (RN-1).
3. Envie um PDF → “Currículo enviado com sucesso”; abaixo aparece o arquivo e a data (RN-2).
4. Envie outro PDF → “Você já enviou. Deseja substituir?” → **Manter o anterior** → “Envio cancelado”.
   Envie de novo → **Substituir** → “Currículo substituído com sucesso” (RN-4).
5. Abra `/aluno/1/estande/4/curriculo/` (Verde Energia, pendente) e envie → “Essa empresa não consegue
   receber currículos” (PC-4).

### AL.06 — Agendar bate-papo (bruno@aluno.com)
1. **Estandes da feira** → TechNova → **Agendar bate-papo**: aparecem só os horários livres
   (o das 14h já está reservado).
2. Escolha um horário e confirme → “Solicitação de bate-papo enviada com sucesso”, status Pendente
   (RN-2). A TechNova já era contato do Bruno (currículo) e não é duplicada (RN-6).
3. DataLab → “Não há horários disponíveis no momento”.

### RE.02 — Currículos e perfis (marina@technova.com)
1. Menu **RE.02**: candidatos ordenados por compatibilidade com as vagas (RN-3). Se a Ana enviou
   currículo na AL.04, ela aparece no topo.
2. Clique num candidato → **Ver perfil** (habilidades, interesses, badges, projetos) e **Ver currículo**.
3. **Demonstrar interesse** → “Reunião solicitada para …” (RN-4).
4. Entre como `paulo@mecanica.com` → “Nenhum currículo recebido”.

### Fluxo completo (todas juntas)
OF.03 cria uma feira em andamento → Rafaela cadastra a empresa nela (RE.01) → organização aprova →
Rafaela abre um horário em **Horários de bate-papo** → Ana vê o estande, envia currículo (AL.04) e pede
bate-papo (AL.06) → Rafaela vê a Ana em **RE.02** com 100% de compatibilidade.

### Pré-condição “feira em andamento”
Crie na OF.03 uma feira “agendada”, cadastre uma empresa nela pelo RE.01 e aprove: os alunos não a veem
nos estandes, e AL.04, AL.06 e RE.02 mostram “Feira fora do período”.

## Testes automáticos

```bash
python -m unittest discover -s testes -v
```
20 testes cobrem as seis US pela interface web, as pré-condições e o fluxo completo (usam um banco
temporário). Os testes originais de RE.01, AL.04 e AL.06 continuam passando dentro de cada `codigo/`
(comandos nos README de cada US). Os de RE.02 e U.02 já não rodavam no repositório: importam um `app.py`
que não existe nas pastas deles, e os da U.02 usam contas que não estão no seed dela.

## Limites do protótipo

- AL.01, OF.01 e os horários de bate-papo são versões mínimas, só para viabilizar o teste (`apoio/README.md`).
- Responder pedidos (RE.04) não faz parte da sprint: os pedidos da AL.06 ficam “Pendente”.
- Notificações por e-mail não são enviadas.
- Os arquivos enviados ficam em `dados/uploads/`; o banco em `dados/impulso.db`.
