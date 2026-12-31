"use strict";
/* Demo do piso-2027-mcp — mesma base versionada do servidor (data/snapshot.json).
   Invariante na tela: 2027 é PROJETADO, decreto pendente, nunca oficial. */

const FERRAMENTAS = [
  ["piso_por_ano", "Piso do ano com status vigente/projetado/decretado."],
  ["piso_vigente", "Vigente na base para uma data, projeção separada."],
  ["piso_projecao_2027", "R$ 1.743 projetado, fórmula e efeitos projetados."],
  ["piso_formula", "INPC de 4,89% + ganho real sobre R$ 1.621."],
  ["piso_efeitos", "INSS/BPC, seguro, abono, DAS-MEI, carnê, hora/210."],
  ["piso_comparar", "2026 × 2027, piso e efeito a efeito."],
  ["piso_simular_percentual", "Percentual sobre o piso, herdando o status."],
  ["piso_base_info", "Versão, anos, status e a invariante da base."],
];

let BASE = null;

/* Snapshot é dado, nunca HTML: tudo que vem dele é escapado antes de
   entrar em innerHTML (XSS stored se a base um dia vier de fora). */
function esc(valor) {
  return String(valor ?? "").replace(/[&<>"']/g, (c) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;",
  })[c]);
}

function brl(centavos) {
  return (centavos / 100).toLocaleString("pt-BR", { style: "currency", currency: "BRL" });
}

function registro(ano) {
  return BASE.anos.find((r) => r.ano === ano);
}

function selo(r) {
  return r.status === "projetado"
    ? '<span class="carimbo carimbo-projetado">projetado · decreto pendente</span>'
    : '<span class="carimbo carimbo-vigente">vigente</span>';
}

function efeitos(ano) {
  const r = registro(ano);
  return BASE.efeitos.map((e) => {
    let valor;
    if (e.tipo === "multiplo") valor = Math.round(r.valor_centavos * e.multiplo);
    else if (e.tipo === "percentual") valor = Math.round((r.valor_centavos * e.percentual) / 100);
    else valor = Math.round(r.valor_centavos / e.divisor);
    return { ...e, valor_centavos: valor, status: r.status, oficial: r.oficial };
  });
}

function mostrar(html) {
  document.getElementById("resultado").innerHTML = html;
}

function fonte() {
  return `<p class="fonte-piso">Fonte: ${esc(BASE.fonte_nome)} · ${esc(BASE.fonte_data)} · base ${esc(BASE.versao)}</p>`;
}

function consultarAno() {
  const r = registro(Number(document.getElementById("ano").value));
  mostrar(
    `<div class="folha-resultado"><h3>${esc(r.ano)}: ${brl(r.valor_centavos)} ${selo(r)}</h3>` +
      `<p>${esc(r.rotulo)}. ${esc(r.observacao)}</p>${fonte()}</div>`
  );
}

function consultarEfeitos() {
  const ano = Number(document.getElementById("ano-efeitos").value);
  const r = registro(ano);
  const linhas = efeitos(ano)
    .map((e) => `<tr><td>${esc(e.nome)}</td><td>${esc(e.regra)}</td><td class="valor-piso">${brl(e.valor_centavos)}</td><td>${esc(e.status)}</td></tr>`)
    .join("");
  mostrar(
    `<div class="folha-resultado"><h3>Efeitos de ${ano} sobre ${brl(r.valor_centavos)} ${selo(r)}</h3>` +
      `<table><thead><tr><th>Efeito</th><th>Regra</th><th>Valor</th><th>Status</th></tr></thead><tbody>${linhas}</tbody></table>${fonte()}</div>`
  );
}

function comparar() {
  const base = Object.fromEntries(efeitos(2026).map((e) => [e.id, e]));
  const linhas = efeitos(2027)
    .map((e) => `<tr><td>${esc(e.nome)}</td><td class="valor-piso">${brl(base[e.id].valor_centavos)}</td><td class="valor-piso">${brl(e.valor_centavos)}</td><td class="valor-piso">+${brl(e.valor_centavos - base[e.id].valor_centavos)}</td></tr>`)
    .join("");
  mostrar(
    `<div class="folha-resultado"><h3>2026 vigente × 2027 projetado (+R$ 122,00 · +7,53%)</h3>` +
      `<table><thead><tr><th>Efeito</th><th>2026</th><th>2027 projetado</th><th>Diferença</th></tr></thead><tbody>${linhas}</tbody></table>${fonte()}</div>`
  );
}

function simular() {
  const percentual = Number(document.getElementById("percentual").value);
  const r = registro(2027);
  if (!(percentual > 0 && percentual <= 100)) {
    mostrar('<div class="folha-resultado" data-estado="vazio"><p>Nenhum resultado: informe um percentual maior que 0 e até 100.</p></div>');
    return;
  }
  const valor = Math.round((r.valor_centavos * percentual) / 100);
  mostrar(
    `<div class="folha-resultado"><h3>${percentual}% de ${brl(r.valor_centavos)} = ${brl(valor)} ${selo(r)}</h3>` +
      `<p>Resultado projetado, como o piso de 2027, não é valor oficial.</p>${fonte()}</div>`
  );
}

const TITULOS_ABA = {
  ano: "Piso por ano: piso-2027-mcp",
  efeitos: "Cadeia de efeitos: piso-2027-mcp",
  comparar: "Comparar 2026 e 2027: piso-2027-mcp",
  simular: "Simular percentual: piso-2027-mcp",
};

function ativarAba(nome) {
  document.title = TITULOS_ABA[nome] || document.title;
  for (const aba of ["ano", "efeitos", "comparar", "simular"]) {
    document.getElementById(`aba-${aba}`).classList.toggle("ativa", aba === nome);
    document.getElementById(`aba-${aba}`).setAttribute("aria-selected", String(aba === nome));
    document.getElementById(`painel-${aba}`).classList.toggle("oculto", aba !== nome);
  }
}

async function iniciar() {
  document.getElementById("grade-ferramentas").innerHTML = FERRAMENTAS.map(
    ([nome, desc]) => `<tr class="ferramenta-linha"><td><code>${esc(nome)}</code></td><td>${esc(desc)}</td></tr>`
  ).join("");
  const resposta = await fetch("data/snapshot.json");
  BASE = await resposta.json();
  document.getElementById("num-versao").textContent = BASE.versao;
  document.getElementById("rodape-versao").textContent = BASE.versao;
  for (const aba of ["ano", "efeitos", "comparar", "simular"]) {
    document.getElementById(`aba-${aba}`).addEventListener("click", () => ativarAba(aba));
  }
  document.getElementById("btn-ano").addEventListener("click", consultarAno);
  document.getElementById("btn-efeitos").addEventListener("click", consultarEfeitos);
  document.getElementById("btn-comparar").addEventListener("click", comparar);
  document.getElementById("btn-simular").addEventListener("click", simular);
  consultarAno();
}

// Estados da UI (A95): carregando sai só após os dados chegarem; erro de
// carga vira estado de erro com recuperação (tentar de novo), nunca tela
// presa em "Carregando…" nem console sujo.
iniciar()
  .then(() => document.querySelector('[data-estado="carregando"]')?.remove())
  .catch(() => {
    const el = document.querySelector('[data-estado="carregando"]');
    if (!el) return;
    el.dataset.estado = "erro";
    el.setAttribute("role", "alert");
    el.textContent = "Erro ao carregar os dados. ";
    const btn = document.createElement("button");
    btn.type = "button";
    btn.textContent = "Tentar de novo";
    btn.addEventListener("click", () => window.location.reload());
    el.append(btn);
  });
