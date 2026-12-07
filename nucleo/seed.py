"""Dados de exemplo para testar em sala.

As datas são calculadas a partir do momento em que o banco é criado: a feira principal
está sempre "Em andamento" e os horários de bate-papo estão sempre no futuro.
Para voltar ao estado inicial:  python resetar_banco.py

Contas (senha entre parênteses):
  Alunos ............ ana@aluno.com, bruno@aluno.com, carla@aluno.com,
                      diego@aluno.com, eduarda@aluno.com          (aluno123)
  Representantes .... marina@technova.com  -> TechNova (já aprovada)      (empresa123)
                      paulo@mecanica.com   -> Mecânica Brasil (aprovada)
                      rafaela@empresa.com  -> SEM empresa: usar para testar o RE.01
  Organização ....... organizacao@impulso.com                            (feira123)
  Administrador ..... admin@impulso.com                                   (admin123)
"""
from datetime import datetime, timedelta

from werkzeug.security import generate_password_hash

USUARIOS = [
    # id, nome, email, cpf, senha, perfil
    (1, "Ana Souza", "ana@aluno.com", "11111111111", "aluno123", "ALUNO"),
    (2, "Bruno Lima", "bruno@aluno.com", "22222222222", "aluno123", "ALUNO"),
    (3, "Carla Mendes", "carla@aluno.com", "33333333333", "aluno123", "ALUNO"),
    (4, "Diego Rocha", "diego@aluno.com", "44444444444", "aluno123", "ALUNO"),
    (5, "Eduarda Nunes", "eduarda@aluno.com", "55555555555", "aluno123", "ALUNO"),
    (6, "Marina Alves", "marina@technova.com", "66666666666", "empresa123", "REPRESENTANTE_EMPRESA"),
    (7, "Paulo Reis", "paulo@mecanica.com", "77777777777", "empresa123", "REPRESENTANTE_EMPRESA"),
    (8, "Rafaela Dias", "rafaela@empresa.com", "88888888888", "empresa123", "REPRESENTANTE_EMPRESA"),
    (9, "Organização da Feira", "organizacao@impulso.com", "99999999999", "feira123", "ORGANIZADOR_FEIRA"),
    (10, "Administrador", "admin@impulso.com", "10101010101", "admin123", "ADMINISTRADOR"),
]

# id_aluno = id_usuario. Perfis vindos do seed do RE.02.
ALUNOS = [
    (1, "Ana Souza", "Ciência da Computação", "Python,SQL,Flask,Git", "Backend,Dados",
     "Python (hard),Comunicação (soft)", "API de biblioteca,Dashboard de vendas"),
    (2, "Bruno Lima", "Engenharia de Computação", "C,Python,Linux,Git", "Embarcados,Backend",
     "C (hard),Trabalho em equipe (soft)", "Controlador de estufa com Arduino"),
    (3, "Carla Mendes", "Estatística", "Python,Pandas,Estatística,R", "Dados",
     "Pandas (hard),Pensamento crítico (soft)", "Análise de evasão escolar,Previsão de demanda"),
    (4, "Diego Rocha", "Engenharia Mecânica", "SolidWorks,AutoCAD", "Projetos",
     "SolidWorks (hard),Liderança (soft)", "Suspensão para Baja"),
    (5, "Eduarda Nunes", "Sistemas de Informação", "JavaScript,React,SQL", "Frontend",
     "React (hard),Criatividade (soft)", "Portal de eventos"),
]


def _iso(d):
    return d.replace(microsecond=0).isoformat()


def popular(con):
    agora = datetime.now()
    amanha = (agora + timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)

    con.executemany(
        "INSERT INTO usuario (id_usuario, nome, email, cpf, senha_hash, tipo_perfil) VALUES (?,?,?,?,?,?)",
        [(i, n, e, c, generate_password_hash(s), p) for i, n, e, c, s, p in USUARIOS])
    con.executemany("INSERT INTO aluno VALUES (?,?,?,?,?,?,?)", ALUNOS)

    # Feiras (OF.03): uma em andamento e uma agendada
    con.executemany(
        "INSERT INTO feira (id_feira, nome, data_hora_inicio, data_hora_termino, status, id_organizador) "
        "VALUES (?,?,?,?,?,9)",
        [(1, "Feira de Carreiras UFSCar", _iso(agora - timedelta(days=1)),
          _iso(agora + timedelta(days=30)), "Em andamento"),
         (2, "SEMEC", _iso(agora + timedelta(days=60)), _iso(agora + timedelta(days=64)), "Agendada")])
    con.execute("INSERT INTO registro_operacao (data_hora, descricao, id_responsavel) VALUES (?,?,9)",
                (_iso(agora - timedelta(days=2)), "Criação da feira"))

    # Empresas e estandes (RE.01 + OF.01). Mesmos nomes dos seeds da AL.06 e do RE.02.
    empresas = [
        # id, nome, razão social, cnpj, área, descrição, email, telefone, status, publicada
        (1, "TechNova", "TechNova Sistemas Ltda", "11222333000181", "Tecnologia",
         "Desenvolvimento de software e dados.", "rh@technova.com", "16 3351-0001", "APROVADO", 1),
        (2, "Mecânica Brasil", "Mecânica Brasil S.A.", "45723174000110", "Indústria",
         "Projetos e fabricação de peças.", "rh@mecanica.com", "16 3351-0002", "APROVADO", 1),
        (3, "DataLab", "DataLab Análises Ltda", "04252011000110", "Dados",
         "Consultoria em ciência de dados.", "contato@datalab.com", "16 3351-0003", "APROVADO", 1),
        (4, "Verde Energia", "Verde Energia Renovável Ltda", "33000167000101", "Energia",
         "Energia solar para pequenas empresas.", "rh@verde.com", "16 3351-0004", "PENDENTE_APROVACAO", 0),
    ]
    con.executemany(
        "INSERT INTO empresa (id_empresa, nome, razao_social, cnpj, area_atuacao, descricao, email, "
        "telefone, status, publicada) VALUES (?,?,?,?,?,?,?,?,?,?)", empresas)
    con.executemany(
        "INSERT INTO estande (id_estande, id_empresa, publicado, id_feira, logotipo, video_url, status, "
        "data_cadastro) VALUES (?,?,?,1,?,?,?,?)",
        [(e[0], e[0], e[9], f"logo_{e[0]}.png", "", e[8], _iso(agora - timedelta(days=3))) for e in empresas])
    con.executemany(
        "INSERT INTO representante (id_representante, nome, id_empresa, cargo, email, telefone, id_usuario) "
        "VALUES (?,?,?,?,?,?,?)",
        [(1, "Marina Alves", 1, "Recrutadora", "marina@technova.com", "16 99999-0001", 6),
         (2, "Paulo Reis", 2, "Gerente de RH", "paulo@mecanica.com", "16 99999-0002", 7),
         (3, "Lucas Prado", 4, "Sócio", "lucas@verde.com", "16 99999-0004", None)])
    con.executemany(
        "INSERT INTO vaga (id_vaga, id_empresa, titulo, requisitos, descricao, cursos_interesse, modalidade, "
        "id_estande) VALUES (?,?,?,?,?,?,?,?)",
        [(1, 1, "Desenvolvedor(a) Backend", "Python,SQL,Flask,Git", "APIs em Python.", "Ciência da Computação", "estágio", 1),
         (2, 1, "Analista de Dados", "Python,Pandas,Estatística,SQL", "Painéis e análises.", "Estatística", "estágio", 1),
         (3, 2, "Estágio em Projetos Mecânicos", "SolidWorks,AutoCAD", "Projeto de peças.", "Engenharia Mecânica", "estágio", 2),
         (4, 3, "Cientista de Dados Jr.", "Python,R,Estatística", "Modelos preditivos.", "Estatística", "efetivo", 3),
         (5, 4, "Estágio em Engenharia", "AutoCAD,Excel", "Projetos fotovoltaicos.", "Engenharia Elétrica", "estágio", 4)])

    # Horários de bate-papo (AL.06). TechNova: 3 livres + 1 reservado; Mecânica: 2; DataLab: nenhum.
    def h(dias, horas, minutos=0):
        return _iso(amanha + timedelta(days=dias - 1, hours=horas, minutes=minutos))
    con.executemany(
        "INSERT INTO horario (id_horario, id_estande, data_hora_inicio, duracao_min, reservado) VALUES (?,?,?,?,?)",
        [(1, 1, h(1, 10), 15, 0), (2, 1, h(1, 10, 15), 15, 0), (3, 1, h(1, 14), 15, 1), (4, 1, h(2, 9), 15, 0),
         (5, 2, h(1, 11), 20, 0), (6, 2, h(1, 16), 20, 0)])

    # Currículos já recebidos pela TechNova (RE.02). A Ana NÃO enviou: ela é usada para testar a AL.04
    # e, depois do envio, aparece no topo da lista do RE.02.
    curriculos = [(2, "bruno_lima.pdf", -3), (3, "carla_mendes.pdf", -3), (4, "diego_rocha.pdf", -2),
                  (5, "eduarda_nunes.pdf", -2)]
    con.executemany(
        "INSERT INTO curriculo (aluno_id, empresa_id, nome_arquivo, caminho_arquivo, formato, tamanho_bytes, "
        "data_hora_envio) VALUES (?, 1, ?, '', 'pdf', 120000, ?)",
        [(a, nome, _iso(agora + timedelta(days=d))) for a, nome, d in curriculos])
    # Quem enviou currículo já tem a empresa como contato (AL.07 RN-1)
    con.executemany(
        "INSERT INTO contato (id_aluno, id_empresa, tipos_relacao, data_registro, data_ultima_interacao) "
        "VALUES (?, 1, 'CURRICULO', ?, ?)",
        [(a, _iso(agora + timedelta(days=d)), _iso(agora + timedelta(days=d))) for a, _, d in curriculos])
