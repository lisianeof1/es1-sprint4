"""Protótipo web do AL.04 (só biblioteca padrão).

Rodar na raiz do projeto:  python -m demo.servidor_web
Abrir no navegador:        http://localhost:8000
"""

import json
import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer

from controller.controller import CurriculoController
from dao.dao import CurriculoDAO, EmpresaDAO, criar_tabelas
from model.model import Aluno, File
from view.view import CurriculoView

PAGINA = """<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Impulso - Enviar currículo</title>
<style>
  body{font-family:system-ui,Arial,sans-serif;background:#f3f4f8;margin:0;color:#1f2430}
  header{background:#3b3f9e;color:#fff;padding:16px 24px;font-size:20px;font-weight:600}
  main{max-width:560px;margin:24px auto;padding:0 16px}
  .card{background:#fff;border-radius:12px;padding:20px;box-shadow:0 1px 4px #0002;margin-bottom:16px}
  label{display:block;font-weight:600;margin:12px 0 6px}
  select,input[type=file]{width:100%;padding:10px;border:1px solid #c5c8d6;border-radius:8px;box-sizing:border-box;background:#fff}
  button{padding:10px 18px;border:0;border-radius:8px;font-size:15px;cursor:pointer;background:#3b3f9e;color:#fff}
  button.sec{background:#e3e5f0;color:#1f2430}
  .acoes{margin-top:16px;display:flex;gap:8px}
  .msg{padding:12px;border-radius:8px;margin-top:12px}
  .ok{background:#e3f6e8;color:#14532d}.erro{background:#fde8e8;color:#7f1d1d}.info{background:#fff4d6;color:#7a4b00}
  table{width:100%;border-collapse:collapse;font-size:14px}th,td{text-align:left;padding:6px;border-bottom:1px solid #e6e8f0}
</style></head><body>
<header>Impulso · Feira de Carreiras</header>
<main>
  <div class="card">
    <h2 style="margin-top:0">Enviar currículo</h2>
    <label for="empresa">Empresa (estande)</label>
    <select id="empresa"></select>
    <label for="arquivo">Currículo</label>
    <input id="arquivo" type="file" accept="application/pdf,.pdf,.doc,.docx">
    <div class="acoes"><button id="enviar">Enviar</button></div>
    <div id="mensagens" aria-live="polite"></div>
    <div id="confirmacao" style="display:none">
      <div class="msg info">Você já enviou. Deseja substituir?</div>
      <div class="acoes"><button id="sim">Substituir</button><button id="nao" class="sec">Manter o anterior</button></div>
    </div>
  </div>
  <div class="card">
    <h3 style="margin-top:0">Currículos recebidos (visão do representante · RE.02)</h3>
    <table><thead><tr><th>Empresa</th><th>Arquivo</th><th>Enviado em</th></tr></thead><tbody id="recebidos"></tbody></table>
  </div>
</main>
<script>
const $ = id => document.getElementById(id);
async function api(caminho, corpo){
  const r = await fetch(caminho, {method: corpo ? "POST" : "GET", headers: {"Content-Type": "application/json"}, body: corpo ? JSON.stringify(corpo) : undefined});
  return r.json();
}
function mostrar(res){
  $("mensagens").innerHTML = "";
  res.mensagens.forEach(m => {
    if (m.startsWith("Você já enviou")) return;
    const ok = m.includes("sucesso");
    const d = document.createElement("div");
    d.className = "msg " + (ok ? "ok" : "erro"); d.textContent = m;
    $("mensagens").appendChild(d);
  });
  $("confirmacao").style.display = res.aguardandoConfirmacao ? "block" : "none";
  $("enviar").disabled = res.aguardandoConfirmacao;
  carregarRecebidos();
}
async function carregarRecebidos(){
  const lista = await api("/curriculos");
  $("recebidos").innerHTML = lista.length ? "" : "<tr><td colspan=3>Nenhum currículo recebido.</td></tr>";
  lista.forEach(c => { const tr = document.createElement("tr");
    [c.empresa, c.arquivo, c.enviado].forEach(t => { const td = document.createElement("td"); td.textContent = t; tr.appendChild(td); });
    $("recebidos").appendChild(tr); });
}
$("enviar").onclick = async () => {
  const f = $("arquivo").files[0];
  if (!f) { $("mensagens").innerHTML = '<div class="msg erro">Selecione um arquivo.</div>'; return; }
  mostrar(await api("/enviar", {idEmpresa: Number($("empresa").value), nome: f.name, tamanho: f.size}));
};
$("sim").onclick = async () => mostrar(await api("/confirmar", {confirmar: true}));
$("nao").onclick = async () => mostrar(await api("/confirmar", {confirmar: false}));
(async () => {
  (await api("/empresas")).forEach(e => { const o = document.createElement("option"); o.value = e.id; o.textContent = e.nome; $("empresa").appendChild(o); });
  carregarRecebidos();
})();
</script></body></html>"""


def montar_sistema():
    conexao = sqlite3.connect(":memory:", check_same_thread=False)
    criar_tabelas(conexao)
    conexao.executemany("INSERT INTO empresa VALUES (?, ?, ?, ?)", [
        (1, "TechCorp (aprovada, estande publicado)", "APROVADO", 1),
        (2, "Pendente Ltda (cadastro pendente)", "PENDENTE_APROVACAO", 0),
        (3, "SemEstande S/A (aprovada, sem estande)", "APROVADO", 0),
    ])
    conexao.commit()
    mensagens: list = []
    view = CurriculoView(Aluno(10, "Maria", "maria@estudante.ufscar.br"), saida=mensagens.append)
    CurriculoController(view, CurriculoDAO(conexao), EmpresaDAO(conexao))
    return conexao, view, mensagens


CONEXAO, VIEW, MENSAGENS = montar_sistema()


def resposta() -> dict:
    return {"mensagens": list(MENSAGENS),
            "aguardandoConfirmacao": any(m.startswith("Você já enviou") for m in MENSAGENS)}


class Handler(BaseHTTPRequestHandler):
    def _json(self, dados) -> None:
        corpo = json.dumps(dados, ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self):
        if self.path == "/":
            corpo = PAGINA.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(corpo)))
            self.end_headers()
            self.wfile.write(corpo)
        elif self.path == "/empresas":
            self._json([{"id": i, "nome": n} for i, n in CONEXAO.execute("SELECT id, nome FROM empresa")])
        elif self.path == "/curriculos":  # o que o RE.02 leria
            self._json([{"empresa": e, "arquivo": a, "enviado": d[:19].replace("T", " ")}
                        for e, a, d in CONEXAO.execute(
                            "SELECT e.nome, c.nome_arquivo, c.data_hora_envio FROM curriculo c "
                            "JOIN empresa e ON e.id = c.empresa_id ORDER BY c.data_hora_envio DESC")])
        else:
            self.send_error(404)

    def do_POST(self):
        dados = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        MENSAGENS.clear()
        if self.path == "/enviar":
            VIEW.clicar_enviar(int(dados["idEmpresa"]), File(dados["nome"], int(dados["tamanho"])))
        elif self.path == "/confirmar":
            VIEW.responder_confirmacao(bool(dados["confirmar"]))
        else:
            self.send_error(404)
            return
        self._json(resposta())

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    print("Protótipo em http://localhost:8000  (Ctrl+C para parar)")
    HTTPServer(("localhost", 8000), Handler).serve_forever()