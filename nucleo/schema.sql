-- =====================================================================================
-- Banco ÚNICO do Impulso (SQLite), compartilhado por todas as user stories.
--
-- Cada US foi escrita com o seu próprio schema. Este arquivo junta todos eles de forma
-- que as consultas SQL escritas por cada integrante funcionem SEM ALTERAÇÃO:
--   * tabelas iguais em várias US (aluno, empresa...) foram unificadas;
--   * quando duas US chamam a mesma coisa por nomes diferentes (ex.: AL.04 usa
--     curriculo.aluno_id e RE.02 usa curriculo.id_aluno), a coluna "apelido" é uma
--     coluna GERADA (GENERATED ALWAYS AS ...), que só espelha a coluna real.
-- Comentários indicam qual US usa cada tabela/coluna.
-- =====================================================================================

-- U.02 (login) -----------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS usuario (
    id_usuario  INTEGER PRIMARY KEY,
    nome        TEXT NOT NULL,
    email       TEXT NOT NULL UNIQUE,
    cpf         TEXT NOT NULL UNIQUE,              -- só dígitos
    senha_hash  TEXT NOT NULL,                     -- nunca a senha em texto puro
    tipo_perfil TEXT NOT NULL CHECK (tipo_perfil IN
        ('ALUNO','REPRESENTANTE_EMPRESA','ORGANIZADOR_FEIRA','ADMINISTRADOR')));

-- OF.03 (criar feira) / RE.01 (lista feiras disponíveis) -----------------------------
CREATE TABLE IF NOT EXISTS feira (
    id_feira          INTEGER PRIMARY KEY AUTOINCREMENT,
    nome              TEXT NOT NULL,
    data_hora_inicio  TEXT NOT NULL,               -- ISO 8601
    data_hora_termino TEXT NOT NULL,
    status            TEXT,                        -- status no momento da gravação (é recalculado ao ler)
    id_organizador    INTEGER NOT NULL REFERENCES usuario(id_usuario));

-- OF.03 RN-3 / RN-10 global: quem fez o quê e quando
CREATE TABLE IF NOT EXISTS registro_operacao (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    data_hora      TEXT NOT NULL,
    descricao      TEXT NOT NULL,
    id_responsavel INTEGER NOT NULL REFERENCES usuario(id_usuario));

-- Empresa: RE.01 (cadastra), AL.06 / RE.02 (id_empresa, nome), AL.04 (id, nome, status, publicada)
CREATE TABLE IF NOT EXISTS empresa (
    id_empresa   INTEGER PRIMARY KEY AUTOINCREMENT,
    nome         TEXT NOT NULL,                    -- nome fantasia
    razao_social TEXT,
    cnpj         TEXT,
    area_atuacao TEXT,
    descricao    TEXT,
    email        TEXT,
    telefone     TEXT,
    status       TEXT NOT NULL DEFAULT 'PENDENTE_APROVACAO',  -- PENDENTE_APROVACAO | APROVADO | REJEITADO
    publicada    INTEGER NOT NULL DEFAULT 0,                   -- estande publicado (AL.04)
    id           INTEGER GENERATED ALWAYS AS (id_empresa) VIRTUAL);  -- apelido usado pela AL.04

-- Representante: RE.02 (id_representante, nome, id_empresa) + dados do RE.01 + vínculo com o login
CREATE TABLE IF NOT EXISTS representante (
    id_representante INTEGER PRIMARY KEY AUTOINCREMENT,
    nome             TEXT NOT NULL,
    id_empresa       INTEGER NOT NULL REFERENCES empresa(id_empresa),
    cargo            TEXT,
    email            TEXT,
    telefone         TEXT,
    id_usuario       INTEGER REFERENCES usuario(id_usuario));   -- conta usada no login (U.02)

-- Estande: AL.06 (id_estande, id_empresa, publicado) + dados do RE.01 + aprovação (OF.01)
CREATE TABLE IF NOT EXISTS estande (
    id_estande       INTEGER PRIMARY KEY AUTOINCREMENT,
    id_empresa       INTEGER NOT NULL REFERENCES empresa(id_empresa),
    publicado        INTEGER NOT NULL DEFAULT 0,
    id_feira         INTEGER REFERENCES feira(id_feira),
    logotipo         TEXT,
    video_url        TEXT,
    status           TEXT NOT NULL DEFAULT 'PENDENTE_APROVACAO',
    motivo_rejeicao  TEXT,
    data_cadastro    TEXT);

-- Vaga: RE.02 (id_vaga, id_empresa, titulo, requisitos) + dados do RE.01
CREATE TABLE IF NOT EXISTS vaga (
    id_vaga          INTEGER PRIMARY KEY AUTOINCREMENT,
    id_empresa       INTEGER NOT NULL REFERENCES empresa(id_empresa),
    titulo           TEXT NOT NULL,
    requisitos       TEXT NOT NULL,                -- habilidades separadas por vírgula (RE.02 compara com o perfil)
    descricao        TEXT,
    cursos_interesse TEXT,
    modalidade       TEXT,
    id_estande       INTEGER REFERENCES estande(id_estande));

-- Material do estande (RE.01)
CREATE TABLE IF NOT EXISTS material (
    id_material INTEGER PRIMARY KEY AUTOINCREMENT,
    id_estande  INTEGER NOT NULL REFERENCES estande(id_estande),
    nome        TEXT NOT NULL,
    arquivo_pdf TEXT NOT NULL);

-- Aluno: idêntica em AL.06 e RE.02. id_aluno = id_usuario da conta do aluno.
CREATE TABLE IF NOT EXISTS aluno (
    id_aluno INTEGER PRIMARY KEY, nome TEXT NOT NULL, curso TEXT NOT NULL,
    habilidades TEXT, areas_interesse TEXT, badges TEXT, projetos TEXT);  -- listas separadas por vírgula

-- AL.06 (igual ao schema da AL.06) ---------------------------------------------------
CREATE TABLE IF NOT EXISTS horario (
    id_horario       INTEGER PRIMARY KEY AUTOINCREMENT,
    id_estande       INTEGER NOT NULL REFERENCES estande(id_estande),
    data_hora_inicio TEXT NOT NULL,
    duracao_min      INTEGER NOT NULL,
    reservado        INTEGER NOT NULL DEFAULT 0);   -- só vira 1 quando o representante aceita (RE.04)

CREATE TABLE IF NOT EXISTS solicitacao_bate_papo (
    id_solicitacao        INTEGER PRIMARY KEY,
    id_aluno              INTEGER NOT NULL REFERENCES aluno(id_aluno),
    id_horario            INTEGER NOT NULL REFERENCES horario(id_horario),
    data_hora_solicitacao TEXT NOT NULL,
    status                TEXT NOT NULL,          -- PENDENTE, ACEITO, RECUSADO, REAGENDADO
    data_hora_resposta    TEXT);

CREATE TABLE IF NOT EXISTS contato (
    id_contato            INTEGER PRIMARY KEY,
    id_aluno              INTEGER NOT NULL REFERENCES aluno(id_aluno),
    id_empresa            INTEGER NOT NULL REFERENCES empresa(id_empresa),
    tipos_relacao         TEXT NOT NULL,          -- BATE_PAPO e/ou CURRICULO, separados por vírgula
    data_registro         TEXT NOT NULL,
    data_ultima_interacao TEXT NOT NULL,
    anotacao              TEXT NOT NULL DEFAULT '',
    UNIQUE (id_aluno, id_empresa));

-- Currículo: AL.04 grava (aluno_id, empresa_id, nome_arquivo, ...);
--            RE.02 lê (id_aluno, id_empresa, arquivo, data_envio) -> colunas geradas.
CREATE TABLE IF NOT EXISTS curriculo (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    aluno_id        INTEGER NOT NULL REFERENCES aluno(id_aluno),
    empresa_id      INTEGER NOT NULL REFERENCES empresa(id_empresa),
    nome_arquivo    TEXT    NOT NULL,
    caminho_arquivo TEXT    NOT NULL,
    formato         TEXT    NOT NULL,
    tamanho_bytes   INTEGER NOT NULL,
    data_hora_envio TEXT    NOT NULL,
    id_aluno   INTEGER GENERATED ALWAYS AS (aluno_id)        VIRTUAL,   -- apelidos usados pelo RE.02
    id_empresa INTEGER GENERATED ALWAYS AS (empresa_id)      VIRTUAL,
    arquivo    TEXT    GENERATED ALWAYS AS (nome_arquivo)    VIRTUAL,
    data_envio TEXT    GENERATED ALWAYS AS (data_hora_envio) VIRTUAL,
    UNIQUE (aluno_id, empresa_id));               -- no máximo um currículo por aluno/empresa (AL.04 RN-4)

-- RE.02 (igual ao schema do RE.02)
CREATE TABLE IF NOT EXISTS interesse (
    id INTEGER PRIMARY KEY, id_representante INTEGER NOT NULL, id_aluno INTEGER NOT NULL,
    tipo TEXT NOT NULL CHECK (tipo IN ('REUNIAO','CONTATO')), data TEXT NOT NULL,
    UNIQUE (id_representante, id_aluno, tipo));
