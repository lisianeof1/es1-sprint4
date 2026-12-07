"""«view» CadastroEmpresaView na web.

A CadastroEmpresaView original é de linha de comando. Esta subclasse NÃO muda
acessar_cadastro() nem enviar_cadastro() (mensagens 1 e 2 do diagrama de sequência);
só troca as "telas":
  * exibir_feiras(feiras) ..... guarda a lista para a página (1.2)
  * exibir_formulario() ....... lê o formulário HTML enviado, em vez de input() (1.3)
  * exibir_mensagem / exibir_erros ... mostram na página, em vez de print() (2.2 / 2.3)
"""
import uuid
from pathlib import Path

from flask import render_template
from werkzeug.datastructures import MultiDict
from werkzeug.utils import secure_filename

from nucleo.db import RAIZ

from .us import CadastroEmpresaView, DadosEmpresa, DadosEstande, DadosRepresentante, Material, Vaga, inteiro, lista

PASTA_UPLOADS = RAIZ / "dados" / "uploads" / "estandes"


class CadastroEmpresaViewWeb(CadastroEmpresaView):

    def __init__(self, controller, formulario=None, arquivos=None, representante_sugerido=None):
        super().__init__(controller)
        self.formulario = formulario            # None no GET: nada foi preenchido ainda
        self._arquivos = arquivos if arquivos is not None else MultiDict()
        self.representante_sugerido = representante_sugerido or {}
        self.feiras = []
        self.mensagem = None
        self.erros = []
        self._uploads = []                      # (arquivo, destino): só gravados se o cadastro der certo

    # --- telas -------------------------------------------------------------------------
    def exibir_feiras(self, feiras):                                     # 1.2
        self.feiras = feiras

    def exibir_formulario(self):                                         # 1.3
        f = self.formulario
        if f is None:
            return
        self._id_feira = inteiro(f.get("id_feira", ""))
        self._dados_empresa = DadosEmpresa(
            razao_social=f.get("razao_social"), nome_fantasia=f.get("nome_fantasia"), cnpj=f.get("cnpj"),
            area_atuacao=f.get("area_atuacao"), descricao=f.get("descricao"), email=f.get("email_empresa"),
            telefone=f.get("telefone_empresa"))
        self._dados_representante = DadosRepresentante(
            nome=f.get("rep_nome"), cargo=f.get("rep_cargo"), email=f.get("rep_email"),
            telefone=f.get("rep_telefone"))

        vagas = []
        for titulo, desc, cursos, habs, modal in zip(
                f.getlist("vaga_titulo"), f.getlist("vaga_descricao"), f.getlist("vaga_cursos"),
                f.getlist("vaga_habilidades"), f.getlist("vaga_modalidade")):
            if any(x.strip() for x in (titulo, desc, cursos, habs)):
                vagas.append(Vaga(titulo=titulo, descricao=desc, cursos_interesse=lista(cursos),
                                  habilidades=lista(habs), modalidade=modal))
        materiais = []
        for nome, arquivo in zip(f.getlist("material_nome"), self._arquivos.getlist("material_arquivo")):
            if nome.strip() or arquivo.filename:
                materiais.append(Material(nome=nome, arquivo_pdf=self._planejar_upload(arquivo)))
        logotipo = self._planejar_upload(self._arquivos.get("logotipo"))
        self._dados_estande = DadosEstande(logotipo, f.get("video_url"), vagas, materiais)

    def exibir_mensagem(self, msg):                                      # 2.2
        self.mensagem = msg

    def exibir_erros(self, erros):                                       # 2.3
        self.erros = list(erros)

    def renderizar(self):
        return render_template("re01_cadastrar_empresa.html", tela=self)

    # --- arquivos enviados (logotipo e materiais) -----------------------------------------
    def _planejar_upload(self, arquivo):
        if arquivo is None or not arquivo.filename:
            return ""
        destino = PASTA_UPLOADS / f"{uuid.uuid4().hex[:8]}_{secure_filename(arquivo.filename) or 'arquivo'}"
        self._uploads.append((arquivo, destino))
        return destino.name

    def gravar_arquivos(self):
        PASTA_UPLOADS.mkdir(parents=True, exist_ok=True)
        for arquivo, destino in self._uploads:
            arquivo.save(Path(destino))
