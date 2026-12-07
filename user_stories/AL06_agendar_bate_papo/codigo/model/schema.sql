-- AL.06 (Agendar bate-papo).
-- aluno e empresa: idênticas às do schema.sql da pasta RE02 (para juntar depois sem conflito).
CREATE TABLE IF NOT EXISTS empresa (id_empresa INTEGER PRIMARY KEY, nome TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS aluno (
    id_aluno INTEGER PRIMARY KEY, nome TEXT NOT NULL, curso TEXT NOT NULL,
    habilidades TEXT, areas_interesse TEXT, badges TEXT, projetos TEXT);  -- listas separadas por vírgula

-- Tabelas novas da AL.06 (na hora de juntar, é só acrescentar estas):

-- Estande da empresa na feira (cadastro: RE.01; aprovação: OF.01)
CREATE TABLE IF NOT EXISTS estande (
    id_estande INTEGER PRIMARY KEY,
    id_empresa INTEGER NOT NULL REFERENCES empresa(id_empresa),
    publicado  INTEGER NOT NULL DEFAULT 1);

-- Horários de bate-papo que o representante cadastra no estande (RE.01, RN-5)
CREATE TABLE IF NOT EXISTS horario (
    id_horario       INTEGER PRIMARY KEY,
    id_estande       INTEGER NOT NULL REFERENCES estande(id_estande),
    data_hora_inicio TEXT NOT NULL,
    duracao_min      INTEGER NOT NULL,
    reservado        INTEGER NOT NULL DEFAULT 0);   -- só vira 1 quando o representante aceita (RE.04)

-- Pedidos de bate-papo (AL.06, RN-2: nascem com status PENDENTE)
CREATE TABLE IF NOT EXISTS solicitacao_bate_papo (
    id_solicitacao        INTEGER PRIMARY KEY,
    id_aluno              INTEGER NOT NULL REFERENCES aluno(id_aluno),
    id_horario            INTEGER NOT NULL REFERENCES horario(id_horario),
    data_hora_solicitacao TEXT NOT NULL,
    status                TEXT NOT NULL,          -- PENDENTE, ACEITO, RECUSADO, REAGENDADO
    data_hora_resposta    TEXT);

-- Contatos do aluno (AL.07): a AL.06 registra a relação BATE_PAPO (RN-6)
CREATE TABLE IF NOT EXISTS contato (
    id_contato            INTEGER PRIMARY KEY,
    id_aluno              INTEGER NOT NULL REFERENCES aluno(id_aluno),
    id_empresa            INTEGER NOT NULL REFERENCES empresa(id_empresa),
    tipos_relacao         TEXT NOT NULL,          -- BATE_PAPO e/ou CURRICULO, separados por vírgula
    data_registro         TEXT NOT NULL,
    data_ultima_interacao TEXT NOT NULL,
    anotacao              TEXT NOT NULL DEFAULT '',
    UNIQUE (id_aluno, id_empresa));
