from datetime import datetime

from model.db import consultar, executar


class ContatoDAO:
    """«DAO» ContatoDAO (só o método que a AL.06 usa; o resto é da AL.07)."""

    def registrarRelacao(self, idAluno, idEstande, tipo):
        """AL.06 RN-6 / AL.07 RN-1 e RN-2: a empresa dona do estande entra nos contatos do aluno.
        Se o contato já existe, só acrescenta o tipo de relação, sem duplicar."""
        idEmpresa = consultar("SELECT id_empresa FROM estande WHERE id_estande = ?", (idEstande,))[0]["id_empresa"]
        agora = datetime.now().replace(microsecond=0).isoformat()
        rows = consultar("SELECT * FROM contato WHERE id_aluno = ? AND id_empresa = ?", (idAluno, idEmpresa))
        if rows:
            tipos = [t for t in rows[0]["tipos_relacao"].split(",") if t]
            if tipo.value not in tipos:
                tipos.append(tipo.value)
            executar("UPDATE contato SET tipos_relacao = ?, data_ultima_interacao = ? WHERE id_contato = ?",
                     (",".join(tipos), agora, rows[0]["id_contato"]))
        else:
            executar("""INSERT INTO contato (id_aluno, id_empresa, tipos_relacao, data_registro, data_ultima_interacao)
                        VALUES (?, ?, ?, ?, ?)""", (idAluno, idEmpresa, tipo.value, agora, agora))
