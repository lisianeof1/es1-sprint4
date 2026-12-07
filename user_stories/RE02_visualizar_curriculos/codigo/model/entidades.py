"""Entidades do diagrama de classes de projeto (RE.02)."""


class Vaga:
    def __init__(self, idVaga, titulo, requisitos):
        self.idVaga = idVaga
        self.titulo = titulo
        self.requisitos = requisitos          # List<String>


class Candidato:
    def __init__(self, idAluno, nome, curso, habilidades, areasInteresse,
                 badges, projetos, arquivoCurriculo, dataEnvio):
        self.idAluno = idAluno
        self.nome = nome
        self.curso = curso
        self.habilidades = habilidades        # List<String>
        self.areasInteresse = areasInteresse  # List<String>
        self.badges = badges                  # List<String>
        self.projetos = projetos              # List<String>
        self.arquivoCurriculo = arquivoCurriculo
        self.dataEnvio = dataEnvio            # datetime
        self.compatibilidade = 0              # 0-100, calculado por ServicoCandidatos (não persistido)
