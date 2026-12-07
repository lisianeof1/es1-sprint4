"""DAOs do RE.01 gravando no banco único.

Os DAOs originais guardam em listas na memória. Estas subclasses têm a MESMA interface usada
pelo CadastroEmpresaController (buscar_por_status, buscar_por_id, salvar, existe_email), então
o controller recebe-as no construtor e funciona sem nenhuma alteração.

As entidades da US guardam os dados em atributos "privados" (_razao_social...) sem getters;
o DAO lê esses atributos diretamente, como faria um mapeamento objeto-relacional.
"""
from datetime import datetime

from nucleo.db import conectar, consultar, consultar_um

from .us import DadosNovaFeira, EmpresaDAO, Feira, FeiraDAO, Organizador, RepresentanteDAO


def _feira(r):
    feira = Feira(DadosNovaFeira(r["nome"], datetime.fromisoformat(r["data_hora_inicio"]),
                                 datetime.fromisoformat(r["data_hora_termino"])),
                  Organizador(r["id_organizador"], ""))
    feira.id = r["id_feira"]
    feira.atualizar_status(datetime.now())        # status conforme o período (OF.03 RN-2)
    return feira


class FeiraDAOSQLite(FeiraDAO):
    def buscar_por_status(self, *status):          # 1.1.1 buscarPorStatus(AGENDADA, EM_ANDAMENTO)
        feiras = [_feira(r) for r in consultar("SELECT * FROM feira ORDER BY data_hora_inicio")]
        return [f for f in feiras if f.status in status]

    def buscar_por_id(self, id):                   # 2.1.1 buscarPorId(idFeira)
        r = consultar_um("SELECT * FROM feira WHERE id_feira = ?", (id,)) if id is not None else None
        return _feira(r) if r else None


def _csv(itens):
    return ",".join(itens or [])


class EmpresaDAOSQLite(EmpresaDAO):
    def salvar(self, empresa, estande):            # 2.1.9 salvar(empresa, estande)
        con = conectar()
        try:
            with con:                              # tudo ou nada (RN-12 global)
                empresa.id = con.execute(
                    """INSERT INTO empresa (nome, razao_social, cnpj, area_atuacao, descricao, email, telefone,
                       status, publicada) VALUES (?, ?, ?, ?, ?, ?, ?, ?, 0)""",
                    (empresa.nome_fantasia, empresa._razao_social, empresa.cnpj, empresa._area_atuacao,
                     empresa._descricao, empresa._email, empresa._telefone, estande.status.name)).lastrowid
                estande.id = con.execute(
                    """INSERT INTO estande (id_empresa, publicado, id_feira, logotipo, video_url, status,
                       data_cadastro) VALUES (?, 0, ?, ?, ?, ?, ?)""",
                    (empresa.id, estande.feira.id, estande._logotipo, estande._video_url, estande.status.name,
                     datetime.now().replace(microsecond=0).isoformat())).lastrowid
                for v in estande._vagas:
                    con.execute(
                        """INSERT INTO vaga (id_empresa, titulo, requisitos, descricao, cursos_interesse,
                           modalidade, id_estande) VALUES (?, ?, ?, ?, ?, ?, ?)""",
                        (empresa.id, v.titulo, _csv(v._habilidades), v._descricao, _csv(v._cursos_interesse),
                         v.modalidade, estande.id))
                for m in estande._materiais:
                    con.execute("INSERT INTO material (id_estande, nome, arquivo_pdf) VALUES (?, ?, ?)",
                                (estande.id, m.nome, m._arquivo_pdf))
        finally:
            con.close()


class RepresentanteDAOSQLite(RepresentanteDAO):
    """O representante cadastrado fica ligado à conta logada (id_usuario), para o login (U.02)
    levá-lo às telas da sua empresa (RE.02)."""

    def __init__(self, id_usuario_logado):
        super().__init__()
        self._id_usuario = id_usuario_logado

    def existe_email(self, email):                 # 2.1.7 existeEmail(email) — RN-01 global
        email = (email or "").strip().lower()
        return bool(consultar("SELECT 1 FROM representante WHERE lower(email) = ?", (email,))
                    or consultar("SELECT 1 FROM usuario WHERE lower(email) = ? AND id_usuario <> ?",
                                 (email, self._id_usuario)))

    def salvar(self, representante):               # 2.1.10 salvar(representante)
        con = conectar()
        try:
            with con:
                representante.id = con.execute(
                    """INSERT INTO representante (nome, id_empresa, cargo, email, telefone, id_usuario)
                       VALUES (?, ?, ?, ?, ?, ?)""",
                    (representante.nome, representante.empresa.id, representante._cargo, representante.email,
                     representante._telefone, self._id_usuario)).lastrowid
        finally:
            con.close()
