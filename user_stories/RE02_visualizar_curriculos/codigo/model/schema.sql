-- Esquema do banco (SQLite). Cada integrante adiciona as tabelas da sua user story aqui.
CREATE TABLE IF NOT EXISTS empresa (id_empresa INTEGER PRIMARY KEY, nome TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS representante (
    id_representante INTEGER PRIMARY KEY, nome TEXT NOT NULL,
    id_empresa INTEGER NOT NULL REFERENCES empresa(id_empresa));
CREATE TABLE IF NOT EXISTS vaga (
    id_vaga INTEGER PRIMARY KEY, id_empresa INTEGER NOT NULL REFERENCES empresa(id_empresa),
    titulo TEXT NOT NULL, requisitos TEXT NOT NULL);            -- requisitos separados por vírgula
CREATE TABLE IF NOT EXISTS aluno (
    id_aluno INTEGER PRIMARY KEY, nome TEXT NOT NULL, curso TEXT NOT NULL,
    habilidades TEXT, areas_interesse TEXT, badges TEXT, projetos TEXT);  -- listas separadas por vírgula
CREATE TABLE IF NOT EXISTS curriculo (
    id INTEGER PRIMARY KEY, id_aluno INTEGER NOT NULL REFERENCES aluno(id_aluno),
    id_empresa INTEGER NOT NULL REFERENCES empresa(id_empresa),
    arquivo TEXT NOT NULL, data_envio TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS interesse (
    id INTEGER PRIMARY KEY, id_representante INTEGER NOT NULL, id_aluno INTEGER NOT NULL,
    tipo TEXT NOT NULL CHECK (tipo IN ('REUNIAO','CONTATO')), data TEXT NOT NULL,
    UNIQUE (id_representante, id_aluno, tipo));
