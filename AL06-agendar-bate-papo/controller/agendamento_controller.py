from model.contato_dao import ContatoDAO
from model.entidades import SolicitacaoBatePapo, TipoRelacao
from model.horario_dao import HorarioDAO
from model.solicitacao_dao import SolicitacaoDAO


class AgendamentoController:
    """«controller» AgendamentoController (AL.06).
    Os números nos comentários são as mensagens do diagrama de sequência de projeto."""

    def __init__(self, horarioDAO=None, solicitacaoDAO=None, contatoDAO=None):
        self.horarioDAO = horarioDAO or HorarioDAO()
        self.solicitacaoDAO = solicitacaoDAO or SolicitacaoDAO()
        self.contatoDAO = contatoDAO or ContatoDAO()
        self.idEstande = None                                        # estande escolhido no passo 1

    def listarHorariosDisponiveis(self, idEstande):
        self.idEstande = idEstande
        return self.horarioDAO.buscarDisponiveis(idEstande)          # 1.1.1

    def solicitarBatePapo(self, aluno, idHorario):
        horario = self.horarioDAO.buscarPorId(idHorario)             # 2.2.1
        if horario is None or not horario.estaDisponivel():          # 2.2.2
            return False                                             # [!disponivel]
        solicitacao = SolicitacaoBatePapo(aluno, horario)            # 2.2.3 «create»
        self.solicitacaoDAO.salvar(solicitacao)                      # 2.2.4
        self.contatoDAO.registrarRelacao(aluno.id, self.idEstande, TipoRelacao.BATE_PAPO)   # 2.2.5
        return True                                                  # [disponivel]
