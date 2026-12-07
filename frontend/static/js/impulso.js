// Impulso — comportamento das páginas (JavaScript puro, sem bibliotecas).
// Cada bloco só age se encontrar os elementos da sua página.

document.addEventListener("DOMContentLoaded", () => {

  // --- U.02 (login): botões de "contas de teste" preenchem o formulário -----------------
  document.querySelectorAll("[data-login]").forEach(botao => {
    botao.addEventListener("click", () => {
      const ident = document.getElementById("identificador");
      const senha = document.getElementById("senha");
      if (!ident || !senha) return;
      ident.value = botao.dataset.login;
      senha.value = botao.dataset.senha;
      senha.focus();
    });
  });

  // --- OF.03 (criar feira): atalhos para preencher o período --------------------------------
  const paraCampo = d => new Date(d.getTime() - d.getTimezoneOffset() * 60000).toISOString().slice(0, 16);
  document.querySelectorAll("[data-periodo]").forEach(botao => {
    botao.addEventListener("click", () => {
      const [diasInicio, diasFim] = botao.dataset.periodo.split(",").map(Number);
      const agora = new Date();
      document.getElementById("inicio").value = paraCampo(new Date(agora.getTime() + diasInicio * 864e5));
      document.getElementById("termino").value = paraCampo(new Date(agora.getTime() + diasFim * 864e5));
    });
  });

  // --- RE.01 (cadastrar empresa): adicionar/remover vagas e materiais ------------------------
  document.querySelectorAll("[data-adicionar]").forEach(botao => {
    const modelo = document.getElementById(botao.dataset.adicionar);   // <template>
    const destino = document.getElementById(botao.dataset.destino);
    botao.addEventListener("click", () => {
      destino.appendChild(modelo.content.cloneNode(true));
      numerar(destino);
    });
  });
  document.addEventListener("click", evento => {
    const remover = evento.target.closest(".remover");
    if (!remover) return;
    const lista = remover.closest("[data-lista]");
    remover.closest(".bloco").remove();
    numerar(lista);
  });
  function numerar(lista) {
    if (!lista) return;
    lista.querySelectorAll(".bloco").forEach((bloco, i) => {
      const n = bloco.querySelector("[data-numero]");
      if (n) n.textContent = i + 1;
    });
  }
  // CNPJ: máscara enquanto digita (a validação real é a Empresa.validar_cnpj da US)
  const cnpj = document.getElementById("cnpj");
  if (cnpj) {
    cnpj.addEventListener("input", () => {
      const d = cnpj.value.replace(/\D/g, "").slice(0, 14);
      cnpj.value = d.replace(/^(\d{2})(\d)/, "$1.$2").replace(/^(\d{2})\.(\d{3})(\d)/, "$1.$2.$3")
                    .replace(/\.(\d{3})(\d)/, ".$1/$2").replace(/(\d{4})(\d)/, "$1-$2");
    });
  }

  // --- AL.04 (enviar currículo): mostra o arquivo escolhido e aceita arrastar-e-soltar --------
  // Não bloqueia arquivos inválidos: quem valida formato e tamanho é a classe Curriculo da US.
  const zona = document.querySelector(".arquivo");
  const entrada = document.getElementById("arquivo");
  const info = document.getElementById("info-arquivo");
  if (zona && entrada && info) {
    const mostrar = () => {
      const f = entrada.files[0];
      if (!f) { info.textContent = ""; return; }
      const mb = (f.size / 1024 / 1024).toFixed(2);
      const pdf = f.name.toLowerCase().endsWith(".pdf");
      info.textContent = `${f.name} · ${mb} MB` + (pdf ? "" : " · atenção: não é PDF");
    };
    entrada.addEventListener("change", mostrar);
    ["dragenter", "dragover"].forEach(t => zona.addEventListener(t, e => { e.preventDefault(); zona.classList.add("arrastando"); }));
    ["dragleave", "drop"].forEach(t => zona.addEventListener(t, e => { e.preventDefault(); zona.classList.remove("arrastando"); }));
    zona.addEventListener("drop", e => { entrada.files = e.dataTransfer.files; mostrar(); });
  }

  // --- confirmação antes de ações com data-confirmar (ex.: aprovar cadastro na OF.01) --------
  document.querySelectorAll("form[data-confirmar]").forEach(form => {
    form.addEventListener("submit", evento => {
      const botao = evento.submitter;
      const texto = botao && botao.dataset.confirmar;
      if (texto && !window.confirm(texto)) evento.preventDefault();
    });
  });

  // --- OF.01: o motivo só é obrigatório para rejeitar ----------------------------------------
  document.querySelectorAll("form.decisao").forEach(form => {
    const motivo = form.querySelector("textarea[name=motivo]");
    form.querySelectorAll("button[name=acao]").forEach(b => b.addEventListener("click", () => {
      motivo.required = b.value === "rejeitar";
    }));
  });
});
