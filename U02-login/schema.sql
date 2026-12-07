-- Esquema do banco do login (SQLite).
CREATE TABLE IF NOT EXISTS usuario (
    id_usuario INTEGER PRIMARY KEY, nome TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE, cpf TEXT NOT NULL UNIQUE,          -- cpf guardado só com dígitos
    senha_hash TEXT NOT NULL,                                       -- nunca a senha em texto puro
    tipo_perfil TEXT NOT NULL CHECK (tipo_perfil IN
        ('ALUNO','REPRESENTANTE_EMPRESA','ORGANIZADOR_FEIRA','ADMINISTRADOR')));
