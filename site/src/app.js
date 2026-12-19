/* Curso de IA: hub de estudo.
   Sem servidor: o build.py embute a apostila, os quizzes, as provas, os projetos e os arquivos dos exercícios.
   Uma etapa abre a seguinte: capítulo (quiz com 70%) -> próximo capítulo -> ... -> prova do bloco (70%) -> próximo bloco. */
(function () {
  "use strict";

  const DADOS = JSON.parse(document.getElementById("dados").textContent);
  const BLOCOS = { A: "Fundação", B: "Entendendo a IA", C: "Agentes", D: "Fundamentos técnicos", E: "Avançado" };
  const CHAVE = "curso-ia-v1";
  const NOTA = 70;
  const $ = (s, el) => (el || document).querySelector(s);
  const $$ = (s, el) => Array.from((el || document).querySelectorAll(s));
  const esc = (t) => String(t).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const semAcento = (t) => t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
  const dois = (n) => String(n).padStart(2, "0");
  const rotaDe = (id) => id.replace(/\./g, "-");
  const IC = {
    cadeado: '<svg class="ic" viewBox="0 0 16 16" aria-hidden="true"><path d="M5 7V5.2a3 3 0 0 1 6 0V7" fill="none" stroke="currentColor" stroke-width="1.7"/><rect x="3" y="7" width="10" height="7.5" rx="2" fill="currentColor"/></svg>',
    ok: '<svg class="ic" viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 8.5l3 3 6-7" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    seta: '<svg class="ic" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h9M8.5 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    pasta: '<svg class="ic" viewBox="0 0 16 16" aria-hidden="true"><path d="M1.5 4.5a1.5 1.5 0 0 1 1.5-1.5h3l1.5 1.5H13a1.5 1.5 0 0 1 1.5 1.5v6A1.5 1.5 0 0 1 13 13.5H3A1.5 1.5 0 0 1 1.5 12z" fill="currentColor"/></svg>',
    arquivo: '<svg class="ic" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 1.5h5l3.5 3.5v9a1 1 0 0 1-1 1h-7.5a1 1 0 0 1-1-1v-11.5a1 1 0 0 1 1-1z M9 1.5V5h3.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"/></svg>',
  };

  /* ---------- Lendo a apostila ---------- */
  function slugGitHub(t) {
    return t.trim().toLowerCase().replace(/[^\p{L}\p{N}\s_-]/gu, "").replace(/\s/g, "-");
  }
  function dividirApostila(md) {
    const linhas = md.replace(/\r\n/g, "\n").split("\n");
    const modulos = [];
    let mod = null, cap = null, cerca = null, intro = [];
    for (const l of linhas) {
      // Cerca de código (CommonMark): abre com 3+ crases ou tis; fecha só com o mesmo caractere,
      // pelo menos o mesmo tamanho e nada além de espaços depois.
      const f = l.match(/^ {0,3}(`{3,}|~{3,})(.*)$/);
      if (f) {
        if (!cerca) cerca = f[1];
        else if (f[1][0] === cerca[0] && f[1].length >= cerca.length && !f[2].trim()) cerca = null;
      }
      if (!cerca && /^# /.test(l)) {
        const titulo = l.slice(2).trim();
        const m = titulo.match(/^Módulo\s+(\d+)\.?\s*(.*)$/i);
        mod = { num: m ? +m[1] : modulos.length, titulo: m ? m[2] : titulo, bloco: "A", intro: [], caps: [] };
        modulos.push(mod); cap = null; continue;
      }
      if (!cerca && /^## /.test(l) && mod) {
        const titulo = l.slice(3).trim();
        const m = titulo.match(/^(\d+\.\d+)\s+(.*)$/);
        cap = { id: m ? m[1] : titulo, titulo: m ? m[2] : titulo, mod, linhas: [] };
        cap.slug = slugGitHub(titulo);
        mod.caps.push(cap); continue;
      }
      if (mod && !cap) {
        const b = l.match(/<!--\s*bloco:\s*([A-E])\s*-->/);
        if (b) { mod.bloco = b[1]; continue; }
        mod.intro.push(l);
      } else if (cap) cap.linhas.push(l);
      else intro.push(l);
    }
    for (const m of modulos) {
      m.intro = m.intro.join("\n").trim();
      for (const c of m.caps) { c.md = c.linhas.join("\n"); delete c.linhas; }
    }
    return { modulos, intro: intro.join("\n").trim() };
  }
  const APOSTILA = dividirApostila(DADOS.apostila);
  const MODULOS = APOSTILA.modulos;
  const CAPS = MODULOS.flatMap((m) => m.caps);
  const CAP = Object.fromEntries(CAPS.map((c) => [c.id, c]));
  const POR_SLUG = Object.fromEntries(CAPS.map((c) => [c.slug, c]));
  const QUIZ = {};
  for (const q of DADOS.quizzes) for (const [id, lista] of Object.entries(q.capitulos || {})) QUIZ[id] = lista;
  const GLOSSARIO = DADOS.glossario;
  const PROVAS = DADOS.provas;
  const PROVA = Object.fromEntries(PROVAS.map((p) => [p.id, p]));
  const PROJETOS = DADOS.projetos || [];
  const PROJETO = Object.fromEntries(PROJETOS.map((p) => [p.n, p]));
  const ARQS = DADOS.arquivos || [];
  const ARQ_IDX = Object.fromEntries(ARQS.map((a, i) => [a.p, i]));
  const PASTAS = [], PASTA_IDX = {};
  for (const a of ARQS) {
    const partes = a.p.split("/");
    for (let k = 1; k < partes.length; k++) {
      const d = partes.slice(0, k).join("/");
      if (!(d in PASTA_IDX)) { PASTA_IDX[d] = PASTAS.length; PASTAS.push(d); }
    }
  }
  const textoArq = (p) => (p in ARQ_IDX && ARQS[ARQ_IDX[p]].t !== undefined ? ARQS[ARQ_IDX[p]].t : null);

  /* ---------- A trilha: a ordem em que as etapas abrem ---------- */
  const SEQ = [], ITEM_CAP = {}, ITEM_PROVA = {};
  for (const b of Object.keys(BLOCOS)) {
    for (const m of MODULOS.filter((x) => x.bloco === b)) {
      for (const c of m.caps) { const it = { tipo: "cap", id: c.id, cap: c, bloco: b }; ITEM_CAP[c.id] = it; SEQ.push(it); }
    }
    const p = PROVAS.find((x) => x.bloco === b);
    if (p) { const it = { tipo: "prova", id: p.id, prova: p, bloco: b }; ITEM_PROVA[p.id] = it; SEQ.push(it); }
  }
  for (const p of PROVAS) if (!ITEM_PROVA[p.id]) { const it = { tipo: "prova", id: p.id, prova: p, bloco: "F" }; ITEM_PROVA[p.id] = it; SEQ.push(it); }
  SEQ.forEach((it, i) => { it.i = i; });

  /* ---------- Estado: neste aparelho e, quando dá, na sua conta ---------- */
  const VAZIO = () => ({ lidos: {}, quizzes: {}, flash: {}, provas: [], livre: false, livreT: 0 });
  const ehObj = (o) => o && typeof o === "object" && !Array.isArray(o);
  function normal(o) {
    const e = VAZIO();
    if (!ehObj(o)) return e;
    if (ehObj(o.lidos)) for (const [k, v] of Object.entries(o.lidos)) if (typeof v === "string") e.lidos[k] = v;
    if (ehObj(o.quizzes)) for (const [k, v] of Object.entries(o.quizzes)) {
      if (ehObj(v) && typeof v.melhor === "number") e.quizzes[k] = { melhor: v.melhor, ultima: +v.ultima || 0, data: String(v.data || "") };
    }
    if (Array.isArray(o.provas)) e.provas = o.provas.filter((r) => ehObj(r) && typeof r.id === "string" && typeof r.pct === "number").map((r) => ({ id: r.id, pct: r.pct, data: String(r.data || "") }));
    if (ehObj(o.flash)) for (const [k, v] of Object.entries(o.flash)) {
      if (ehObj(v)) e.flash[k] = { caixa: Math.min(5, Math.max(0, v.caixa | 0)), proxima: +v.proxima || 0, quando: +v.quando || +v.proxima || 0 };
    }
    e.livre = o.livre === true; e.livreT = +o.livreT || 0;
    return e;
  }
  // Junta dois estados sem perder nada: o que foi feito em qualquer aparelho conta.
  function juntar(a, b) {
    const e = normal(a); b = normal(b);
    for (const [k, v] of Object.entries(b.lidos)) if (!e.lidos[k] || v < e.lidos[k]) e.lidos[k] = v;
    for (const [k, v] of Object.entries(b.quizzes)) {
      const x = e.quizzes[k];
      if (!x) e.quizzes[k] = v;
      else { const novo = v.data > x.data ? v : x; e.quizzes[k] = { melhor: Math.max(x.melhor, v.melhor), ultima: novo.ultima, data: novo.data }; }
    }
    const vistos = new Set(e.provas.map((r) => r.id + "|" + r.data));
    for (const r of b.provas) if (!vistos.has(r.id + "|" + r.data)) { e.provas.push(r); vistos.add(r.id + "|" + r.data); }
    e.provas.sort((x, y) => (x.data < y.data ? -1 : x.data > y.data ? 1 : x.id < y.id ? -1 : x.id > y.id ? 1 : 0));
    if (e.provas.length > 300) e.provas = e.provas.slice(-300);
    for (const [k, v] of Object.entries(b.flash)) { const x = e.flash[k]; if (!x || v.quando > x.quando) e.flash[k] = v; }
    if (b.livreT > e.livreT) { e.livre = b.livre; e.livreT = b.livreT; }
    return e;
  }
  function canon(o) {
    if (Array.isArray(o)) return "[" + o.map(canon).join(",") + "]";
    if (o && typeof o === "object") return "{" + Object.keys(o).sort().map((k) => JSON.stringify(k) + ":" + canon(o[k])).join(",") + "}";
    return JSON.stringify(o);
  }
  function carregarLocal() {
    try { return normal(JSON.parse(localStorage.getItem(CHAVE) || "{}")); } catch (e) { return VAZIO(); }
  }
  let estado = carregarLocal();

  const nuvem = { ref: null, pronto: false, escrevendo: false, pendente: false, timer: null, status: "local" };
  function salvar() {
    try { localStorage.setItem(CHAVE, JSON.stringify(estado)); } catch (e) { /* modo privado */ }
    if (nuvem.ref && nuvem.pronto) { clearTimeout(nuvem.timer); nuvem.timer = setTimeout(enviar, 700); }
  }
  async function enviar(tentativa) {
    if (!nuvem.ref) return;
    if (nuvem.escrevendo) { nuvem.pendente = true; return; }
    nuvem.escrevendo = true;
    let deuErro = null;
    try { await nuvem.ref.set(JSON.parse(JSON.stringify(estado))); mostrarStatus("nuvem"); }
    catch (e) { deuErro = e; }
    nuvem.escrevendo = false;
    if (deuErro) {
      if (deuErro.code === "unavailable" && !tentativa) { setTimeout(() => enviar(1), 1500 + Math.random() * 2000); return; }
      mostrarStatus("erro");
    }
    if (nuvem.pendente) { nuvem.pendente = false; enviar(); }
  }
  async function ligarNuvem() {
    if (!window.claude || typeof window.claude.use !== "function") return;
    let db = null, user = null, id = null;
    try { [db, user] = await Promise.all([window.claude.use("db"), window.claude.use("user")]); } catch (e) { return; }
    if (!db || !user) { mostrarStatus("local"); return; }
    try { id = await user.id(); } catch (e) { id = null; }
    if (!id) { mostrarStatus("local"); return; }
    try { nuvem.ref = db.doc("data/users/" + id + "/progresso"); } catch (e) { return; }
    mostrarStatus("conectando");
    const espera = setTimeout(() => { if (!nuvem.pronto) mostrarStatus("lento"); }, 10000);
    nuvem.ref.onSnapshot((snap) => {
      const remoto = snap.exists ? normal(snap.data()) : null;
      if (snap.metadata.fromCache || snap.metadata.hasPendingWrites) {
        if (remoto) aplicarRemoto(remoto);
        return;
      }
      clearTimeout(espera);
      nuvem.pronto = true;
      if (remoto) aplicarRemoto(remoto);
      mostrarStatus("nuvem");
      // O que este aparelho tem e a conta ainda não tem sobe agora.
      const temAlgo = Object.keys(estado.quizzes).length || estado.provas.length || Object.keys(estado.flash).length || estado.livreT;
      if (remoto ? canon(estado) !== canon(remoto) : temAlgo) enviar();
    }, () => { clearTimeout(espera); mostrarStatus("erro"); });
  }
  function aplicarRemoto(remoto) {
    const antes = canon(estado);
    estado = juntar(estado, remoto);
    if (canon(estado) === antes) return;
    try { localStorage.setItem(CHAVE, JSON.stringify(estado)); } catch (e) { /* nada */ }
    aoMudarProgresso();
  }
  const STATUS = {
    local: "Progresso salvo neste aparelho.",
    conectando: "Conectando à sua conta…",
    lento: "Sua conta não respondeu ainda. O progresso fica salvo neste aparelho e sobe quando a conexão voltar.",
    nuvem: "Progresso salvo na sua conta: aparece igual no PC e no celular.",
    erro: "Não deu para salvar na sua conta agora. O progresso continua salvo neste aparelho.",
  };
  const STATUS_CURTO = { local: "salvo neste aparelho", conectando: "conectando à conta", lento: "salvo neste aparelho", nuvem: "salvo na sua conta", erro: "salvo neste aparelho" };
  function mostrarStatus(s) {
    nuvem.status = s;
    for (const el of $$(".salvo-txt")) el.textContent = STATUS[s];
  }

  /* ---------- Regras de liberação ---------- */
  const melhorQuiz = (id) => (estado.quizzes[id] ? estado.quizzes[id].melhor : null);
  function melhorProva(id) {
    const h = estado.provas.filter((r) => r.id === id);
    return h.length ? Math.max(...h.map((r) => r.pct)) : null;
  }
  function feito(it) {
    if (it.tipo === "cap") return (melhorQuiz(it.id) ?? -1) >= NOTA;
    return (melhorProva(it.id) ?? -1) >= NOTA;
  }
  function atual() { return SEQ.find((it) => !feito(it)) || null; }
  function liberado(it) {
    if (estado.livre || it.i === 0 || feito(it)) return true;
    const a = atual();
    return !a || it.i <= a.i || feito(SEQ[it.i - 1]);
  }
  const capFeito = (c) => feito(ITEM_CAP[c.id]);
  const moduloFeito = (num) => { const m = MODULOS.find((x) => x.num === num); return !!m && m.caps.every(capFeito); };
  const moduloAberto = (num) => { const m = MODULOS.find((x) => x.num === num); return !!m && m.caps.some((c) => liberado(ITEM_CAP[c.id])); };
  const projetoAberto = (p) => estado.livre || p.apos.every(moduloFeito);
  const provaTentada = (id) => estado.provas.some((r) => r.id === id);
  function rotaItem(it) { return it.tipo === "cap" ? "#cap-" + rotaDe(it.id) : "#prova-" + it.id; }
  function tituloItem(it) { return it.tipo === "cap" ? it.id + " " + it.cap.titulo : it.prova.titulo; }
  function pastaDoCap(c) { const p = "exercicios/m" + dois(c.mod.num) + "/" + c.id; return p in PASTA_IDX ? p : null; }
  function moduloDoCaminho(p) { const m = p.match(/^exercicios\/m(\d+)(\/|$)/); return m ? +m[1] : null; }

  /* ---------- Markdown, alertas, matemática ---------- */
  marked.setOptions({ gfm: true, breaks: false });
  function katexSeguro(tex, display) {
    try { return katex.renderToString(tex, { displayMode: display, throwOnError: false, output: "html" }); }
    catch (e) { return "<code>" + esc(tex) + "</code>"; }
  }
  function renderMd(md) {
    const formulas = [];
    const partes = md.split(/(^```[\s\S]*?^```)/m);
    for (let i = 0; i < partes.length; i += 2) {
      partes[i] = partes[i].replace(/^\$\$\s*\n([\s\S]+?)\n\s*\$\$\s*$/gm, (_, tex) => {
        formulas.push(tex);
        return "\n<div class=\"formula\" data-f=\"" + (formulas.length - 1) + "\"></div>\n";
      });
    }
    let html = marked.parse(partes.join(""));
    html = html.replace(/<div class="formula" data-f="(\d+)"><\/div>/g, (_, i) => katexSeguro(formulas[+i], true));
    html = html.replace(/\$<code>([^<]*)<\/code>\$/g, (_, tex) => katexSeguro(desfazerEsc(tex), false));
    return html;
  }
  function renderInline(t) {
    const html = marked.parseInline(String(t));
    return html.replace(/\$<code>([^<]*)<\/code>\$/g, (_, tex) => katexSeguro(desfazerEsc(tex), false));
  }
  function desfazerEsc(t) { const d = document.createElement("textarea"); d.innerHTML = t; return d.value; }

  // Um link relativo, visto a partir do arquivo "base", vira um caminho do repositório.
  function resolver(base, href) {
    const [caminho, ancora] = href.split("#");
    const dir = base.includes("/") ? base.slice(0, base.lastIndexOf("/") + 1) : "";
    const partes = (caminho ? dir + caminho : base).replace(/\\/g, "/").split("/");
    const out = [];
    for (const p of partes) { if (p === "..") out.pop(); else if (p && p !== ".") out.push(p); }
    let a = ancora || "";
    try { a = decodeURIComponent(a); } catch (e) { /* fica como está */ }
    return { p: out.join("/"), ancora: a };
  }
  // Para onde, dentro do hub, cada arquivo do repositório leva.
  function rotaArquivo(p, ancora) {
    let m;
    if (p === "APOSTILA.md") { const c = ancora && POR_SLUG[ancora]; return c ? "#cap-" + rotaDe(c.id) : null; }
    if ((m = p.match(/^exercicios\/m(\d+)\/solucoes\.md$/))) return "#solucoes-m" + m[1];
    if ((m = p.match(/^portfolio\/(\d+)-[^/]+\.md$/)) && PROJETO[m[1]]) return "#projeto-" + m[1];
    if (p === "portfolio/perfil-github.md") return "#projeto-perfil";
    if (p === "portfolio/README.md" || p === "portfolio") return "#projetos";
    if ((m = p.match(/^provas\/([a-z0-9-]+)\.(md|json)$/)) && PROVA[m[1]]) return "#prova-" + m[1];
    if ((m = p.match(/^provas\/gabaritos\/([a-z0-9-]+)\.(md|json)$/)) && PROVA[m[1]]) return "#gabarito-" + m[1];
    if (p === "provas" || p === "provas/README.md") return "#provas";
    if (p === "glossario.md") return "#glossario";
    if (p in ARQ_IDX) return "#arquivo-" + ARQ_IDX[p];
    if (p in PASTA_IDX) return "#pasta-" + PASTA_IDX[p];
    return null;
  }

  const ROTA_HUB = /^#(inicio|aulas|bloco-[a-f]|modulo-\d+|trilha|provas|projetos|glossario|revisar|ajustes|busca|(cap|quiz)-\d+-\d+|(prova|objetiva|gabarito)-[a-z0-9-]+|projeto-[a-z0-9]+|solucoes-m\d+|(pasta|arquivo)-\d+)$/;
  const ROTULOS = { note: "Nota", tip: "Dica", warning: "Atenção", caution: "Cuidado", important: "Importante" };
  function enfeitar(el, base) {
    base = base || "APOSTILA.md";
    // Fórmula no meio do texto mais larga que a tela vira uma linha própria, que desliza para o lado.
    for (const k of $$(".katex", el)) {
      if (k.closest(".katex-display")) continue;
      const larg = k.parentElement && k.parentElement.clientWidth;
      if (larg && k.getBoundingClientRect().width > larg) k.classList.add("mat-larga");
    }
    for (const bq of $$("blockquote", el)) {
      const p = bq.firstElementChild;
      if (!p) continue;
      const m = p.innerHTML.match(/^\s*\[!(NOTE|TIP|WARNING|CAUTION|IMPORTANT)\]\s*(<br\s*\/?>)?\s*/i);
      if (!m) continue;
      const tipo = m[1].toLowerCase();
      p.innerHTML = p.innerHTML.slice(m[0].length);
      if (!p.textContent.trim() && !p.querySelector("img")) p.remove();
      bq.classList.add("alerta", tipo);
      let rotulo = ROTULOS[tipo];
      const primeiro = bq.firstElementChild;
      const forte = primeiro && primeiro.firstElementChild;
      if (forte && forte.tagName === "STRONG" && primeiro.innerHTML.trim().startsWith("<strong>")) {
        const t = forte.textContent.trim();
        if (/^lendo o código/i.test(t)) { bq.classList.add("lendo"); rotulo = "Lendo o código"; forte.remove(); }
        else if (t.length < 40) { rotulo = t.replace(/:$/, ""); forte.remove(); }
        primeiro.innerHTML = primeiro.innerHTML.replace(/^\s*(<br\s*\/?>)?\s*:?\s*/, "");
        if (!primeiro.textContent.trim() && !primeiro.querySelector("img,code")) primeiro.remove();
      }
      if (tipo === "tip" && rotulo === ROTULOS.tip && secaoDe(bq) === "Analogia") rotulo = "Analogia";
      const r = document.createElement("span"); r.className = "alerta-rotulo"; r.textContent = rotulo;
      bq.prepend(r);
    }
    for (const pre of $$("pre", el)) {
      const code = pre.querySelector("code");
      const lang = code && (code.className.match(/language-(\S+)/) || [])[1];
      if (lang && lang !== "text") {
        const s = document.createElement("span"); s.className = "lang"; s.textContent = lang;
        pre.prepend(s); pre.classList.add("tem-lang");
      }
      const b = document.createElement("button");
      b.className = "copiar"; b.textContent = "copiar"; b.type = "button";
      b.addEventListener("click", () => copiar(code ? code.innerText : pre.innerText, b));
      pre.appendChild(b);
    }
    for (const t of $$("table", el)) {
      if (t.parentElement.classList.contains("tabela")) continue;
      const w = document.createElement("div"); w.className = "tabela"; t.replaceWith(w); w.appendChild(t);
    }
    for (const a of $$("a[href]", el)) {
      const href = a.getAttribute("href");
      if (/^https?:\/\//i.test(href)) { a.target = "_blank"; a.rel = "noopener"; continue; }
      if (/^mailto:/i.test(href) || ROTA_HUB.test(href)) continue;
      const r = resolver(base, href);
      const rota = rotaArquivo(r.p, r.ancora);
      if (rota) a.setAttribute("href", rota);
      else { const s = document.createElement("span"); s.innerHTML = a.innerHTML; a.replaceWith(s); }
    }
    // Caminhos citados como código (`exercicios/m07/solucoes.md`) viram links para dentro do hub
    for (const code of $$("code", el)) {
      if (code.closest("pre, a")) continue;
      const t = code.textContent.trim().replace(/\\/g, "/").replace(/\/$/, "");
      if (!/^(exercicios|portfolio|provas|notas|\.claude)\/|^(README|CLAUDE|glossario)\.md$/.test(t)) continue;
      const rota = rotaArquivo(t, "");
      if (!rota) continue;
      const a = document.createElement("a"); a.href = rota; code.replaceWith(a); a.appendChild(code);
    }
    for (const h of $$("h3, h4", el)) h.id = "s-" + slugGitHub(h.textContent);
  }
  function secaoDe(el) {
    let n = el.previousElementSibling;
    while (n && n.tagName !== "H3") n = n.previousElementSibling;
    return n ? n.textContent.trim() : "";
  }
  function copiar(texto, botao, rotulo) {
    rotulo = rotulo || botao.textContent;
    const fim = (ok) => {
      botao.textContent = ok ? "copiado" : "não deu para copiar"; botao.classList.toggle("ok", ok);
      setTimeout(() => { botao.textContent = rotulo; botao.classList.remove("ok"); }, 1600);
    };
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(texto).then(() => fim(true), () => fim(copiarVelho(texto)));
    else fim(copiarVelho(texto));
  }
  function copiarVelho(texto) {
    const t = document.createElement("textarea"); t.value = texto; t.style.position = "fixed"; t.style.opacity = "0";
    document.body.appendChild(t); t.select();
    let ok = false; try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
    t.remove(); return ok;
  }

  /* ---------- Baixar arquivos (um arquivo ou uma pasta em .zip) ---------- */
  const PODE_BAIXAR = /\.(txt|json|md|csv|html|xlsx|png|zip)$/i;
  let baixador;
  async function obterBaixador() {
    if (baixador !== undefined) return baixador;
    if (!window.claude || typeof window.claude.use !== "function") return (baixador = "local");
    try { baixador = await window.claude.use("downloads"); } catch (e) { baixador = null; }
    return baixador;
  }
  function bytesDe(a) {
    if (a.t !== undefined) return new TextEncoder().encode(a.t);
    const bin = atob(a.b), u = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) u[i] = bin.charCodeAt(i);
    return u;
  }
  const CRC = (() => { const t = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
  function crc32(u) { let c = 0xffffffff; for (let i = 0; i < u.length; i++) c = CRC[(c ^ u[i]) & 0xff] ^ (c >>> 8); return (c ^ 0xffffffff) >>> 0; }
  // Zip sem compressão (método "store"): pequeno, simples e aberto por qualquer Windows.
  function zip(lista) {
    const enc = new TextEncoder(), partes = [], central = [];
    const d = new Date();
    const hora = ((d.getHours() << 11) | (d.getMinutes() << 5) | (d.getSeconds() >> 1)) & 0xffff;
    const dia = (((d.getFullYear() - 1980) << 9) | ((d.getMonth() + 1) << 5) | d.getDate()) & 0xffff;
    let pos = 0;
    for (const a of lista) {
      const nome = enc.encode(a.nome), dados = a.dados, crc = crc32(dados);
      const h = new DataView(new ArrayBuffer(30));
      h.setUint32(0, 0x04034b50, true); h.setUint16(4, 20, true); h.setUint16(6, 0x0800, true); h.setUint16(8, 0, true);
      h.setUint16(10, hora, true); h.setUint16(12, dia, true); h.setUint32(14, crc, true);
      h.setUint32(18, dados.length, true); h.setUint32(22, dados.length, true); h.setUint16(26, nome.length, true); h.setUint16(28, 0, true);
      partes.push(new Uint8Array(h.buffer), nome, dados);
      const c = new DataView(new ArrayBuffer(46));
      c.setUint32(0, 0x02014b50, true); c.setUint16(4, 20, true); c.setUint16(6, 20, true); c.setUint16(8, 0x0800, true); c.setUint16(10, 0, true);
      c.setUint16(12, hora, true); c.setUint16(14, dia, true); c.setUint32(16, crc, true);
      c.setUint32(20, dados.length, true); c.setUint32(24, dados.length, true); c.setUint16(28, nome.length, true);
      c.setUint32(42, pos, true);
      central.push(new Uint8Array(c.buffer), nome);
      pos += 30 + nome.length + dados.length;
    }
    const tam = central.reduce((s, x) => s + x.length, 0);
    const fim = new DataView(new ArrayBuffer(22));
    fim.setUint32(0, 0x06054b50, true); fim.setUint16(8, lista.length, true); fim.setUint16(10, lista.length, true);
    fim.setUint32(12, tam, true); fim.setUint32(16, pos, true);
    return new Blob([...partes, ...central, new Uint8Array(fim.buffer)], { type: "application/zip" });
  }
  async function baixar(nome, dados, aviso) {
    const b = await obterBaixador();
    const dizer = (t) => { if (aviso) aviso.textContent = t; };
    if (b === "local") {
      const url = URL.createObjectURL(dados instanceof Blob ? dados : new Blob([dados]));
      const a = document.createElement("a"); a.href = url; a.download = nome; document.body.appendChild(a); a.click(); a.remove();
      setTimeout(() => URL.revokeObjectURL(url), 5000);
      return;
    }
    if (!b) { dizer("Baixar não funciona nesta tela. Use o botão Copiar, ou abra o hub no navegador do computador."); return; }
    try { await b.save({ filename: nome, data: dados }); dizer("Arquivo enviado para a pasta de downloads."); }
    catch (e) {
      const c = e && e.code;
      if (c === "declined") dizer("Download cancelado.");
      else if (c === "rate_limited") dizer("Espere alguns segundos e tente de novo.");
      else if (c === "host_unavailable") dizer("Este app não salva arquivos. Abra o hub no navegador do computador para baixar.");
      else dizer("Não deu para baixar aqui. Use o botão Copiar.");
    }
  }
  function baixarArquivo(i, aviso) {
    const a = ARQS[i], nome = a.p.split("/").pop();
    if (PODE_BAIXAR.test(nome)) return baixar(nome, new Blob([bytesDe(a)]), aviso);
    return baixar(nome.replace(/^\./, "") + ".zip", zip([{ nome, dados: bytesDe(a) }]), aviso);
  }
  function baixarPasta(d, aviso) {
    const pref = d + "/", raiz = d.split("/").pop();
    const lista = ARQS.filter((a) => a.p.startsWith(pref)).map((a) => ({ nome: raiz + "/" + a.p.slice(pref.length), dados: bytesDe(a) }));
    return baixar(d.replace(/\//g, "-") + ".zip", zip(lista), aviso);
  }

  /* ---------- Barra lateral ---------- */
  const abertos = new Set();
  function montarSidebar() {
    const nav = $("#nav-modulos");
    if (!nav) return;
    let html = "";
    for (const b of Object.keys(BLOCOS)) {
      html += `<div class="bloco-titulo">Bloco ${b}. ${esc(BLOCOS[b])}</div>`;
      for (const m of MODULOS.filter((x) => x.bloco === b)) {
        const n = m.caps.filter(capFeito).length, aberto = moduloAberto(m.num);
        html += `<div class="mod${abertos.has(m.num) ? " aberto" : ""}${aberto ? "" : " fechado"}" data-mod="${m.num}"><button class="mod-btn" type="button">${aberto ? "" : IC.cadeado}<span>${m.num}. ${esc(m.titulo)}</span><span class="mod-pct">${n}/${m.caps.length}</span><span class="seta">›</span></button><div class="caps">`;
        for (const c of m.caps) {
          const it = ITEM_CAP[c.id], st = feito(it) ? "feito" : liberado(it) ? "" : "fechado";
          html += `<a href="#cap-${rotaDe(c.id)}" class="${st}"><span class="num">${c.id}</span><span>${esc(c.titulo)}</span>${st === "feito" ? IC.ok : st === "fechado" ? IC.cadeado : ""}</a>`;
        }
        if (textoArq("exercicios/m" + dois(m.num) + "/solucoes.md") !== null) html += `<a href="#solucoes-m${dois(m.num)}" class="extra${aberto ? "" : " fechado"}"><span class="num"></span><span>Soluções dos exercícios</span></a>`;
        html += "</div></div>";
      }
      const p = PROVAS.find((x) => x.bloco === b);
      if (p) html += linkProvaSidebar(p);
    }
    for (const p of PROVAS.filter((x) => !BLOCOS[x.bloco])) html += `<div class="bloco-titulo">Fim do curso</div>` + linkProvaSidebar(p);
    nav.innerHTML = html;
    for (const bt of $$(".mod-btn", nav)) bt.addEventListener("click", () => {
      const mod = bt.parentElement, num = +mod.dataset.mod;
      mod.classList.toggle("aberto");
      if (mod.classList.contains("aberto")) abertos.add(num); else abertos.delete(num);
    });
  }
  function linkProvaSidebar(p) {
    const it = ITEM_PROVA[p.id], st = feito(it) ? "feito" : liberado(it) ? "" : "fechado";
    return `<a class="prova-link ${st}" href="#prova-${p.id}">${st === "fechado" ? IC.cadeado : st === "feito" ? IC.ok : IC.seta}<span>${esc(p.titulo)}</span></a>`;
  }
  function marcarSidebar(rota) {
    const aba = /^(cap|quiz|modulo|bloco|solucoes|pasta|arquivo)-|^aulas$/.test(rota) ? "aulas" : /^(prova|objetiva|gabarito)-|^provas$/.test(rota) ? "provas" : /^(inicio|trilha|)$/.test(rota) ? "inicio" : "";
    for (const a of $$(".barra-baixo a:not(#bb-continuar)")) a.classList.toggle("ativo", a.getAttribute("href") === "#" + aba);
    const ativo = $(".caps a.ativo");
    if (ativo) {
      const mod = ativo.closest(".mod"); mod.classList.add("aberto"); abertos.add(+mod.dataset.mod);
      const r = ativo.getBoundingClientRect();
      if (r.top < 60 || r.bottom > window.innerHeight - 20) ativo.scrollIntoView({ block: "center" });
    }
  }
  function atualizarAtalhos() {
    const a = atual(), cont = $("#bb-continuar");
    if (cont) cont.setAttribute("href", a ? rotaItem(a) : "#inicio");
  }
  let rotaAtual = "";
  function aoMudarProgresso() {
    montarSidebar(); marcarSidebar(rotaAtual); atualizarAtalhos();
    if (/^(inicio|trilha|aulas|provas|projetos|ajustes|bloco-[a-f]|modulo-\d+|)$/.test(rotaAtual)) rotear();
  }

  /* ---------- Telas ---------- */
  let vivo = {}, restaurar = {};
  const conteudo = () => $("#conteudo");
  function tela(html, larga) {
    vivo = {}; const c = conteudo(); c.classList.toggle("larga", !!larga); c.innerHTML = html; window.scrollTo(0, 0);
    mostrarVoltar(paiDaTela); paiDaTela = null;
    return c;
  }
  // Caminho no topo: Início / Aulas / Bloco A / Módulo 0
  // No app não há trilha de links no topo: a tela só guarda para onde a seta de voltar leva.
  let paiDaTela = null;
  function migalhas(...partes) {
    const l = [["Início", "#inicio"], ...partes];
    paiDaTela = l[l.length - 2][1] || "#inicio";
    return "";
  }
  function mostrarVoltar(pai) {
    const v = $("#topo-voltar"), marca = $(".topbar .brand");
    if (!v || !marca) return;
    v.hidden = !pai; marca.hidden = !!pai;
    if (pai) v.setAttribute("href", pai);
  }
  const mBloco = (b) => [b === "F" ? "Fim do curso" : "Bloco " + b, "#bloco-" + b.toLowerCase()];
  const mModulo = (m) => ["Módulo " + m.num, "#modulo-" + m.num];
  const mAulas = ["Aulas", "#aulas"];
  const pct = (n, d) => (d ? Math.round((100 * n) / d) : 0);

  function telaFechada(oQue, fem) {
    const a = atual();
    tela(`<div class="card fechada"><div class="selo">${IC.cadeado}</div><h2>${esc(oQue)} ainda está ${fem ? "fechada" : "fechado"}</h2>
      <p>O curso abre uma etapa de cada vez. Conclua o próximo passo da trilha e esta etapa abre quando chegar a vez dela.</p>
      ${a ? `<div class="acoes"><a class="btn primario" href="${rotaItem(a)}">Ir para o próximo passo: ${esc(tituloItem(a))}</a><a class="btn" href="#inicio">Início</a></div>` : ""}
      <p class="muted small">Quer só dar uma olhada? Em <a href="#ajustes">Ajustes</a> você pode ligar o modo livre, que abre tudo.</p></div>`);
  }

  const IC_SECAO = {
    aulas: '<path d="M4 5.5A1.5 1.5 0 0 1 5.5 4H11v16H5.5A1.5 1.5 0 0 1 4 18.5zM20 5.5A1.5 1.5 0 0 0 18.5 4H13v16h5.5a1.5 1.5 0 0 0 1.5-1.5z"/>',
    provas: '<path d="M7 3h7l5 5v12a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1zM9 13l2 2 4-4"/>',
    projetos: '<path d="M3.5 8.5A1.5 1.5 0 0 1 5 7h14a1.5 1.5 0 0 1 1.5 1.5v9A1.5 1.5 0 0 1 19 19H5a1.5 1.5 0 0 1-1.5-1.5zM9 7V5.5A1.5 1.5 0 0 1 10.5 4h3A1.5 1.5 0 0 1 15 5.5V7"/>',
    revisar: '<path d="M7 6.5A1.5 1.5 0 0 1 8.5 5h10A1.5 1.5 0 0 1 20 6.5v9a1.5 1.5 0 0 1-1.5 1.5h-10A1.5 1.5 0 0 1 7 15.5zM4 9v9.5A1.5 1.5 0 0 0 5.5 20H16"/>',
    glossario: '<path d="M4 19l4.5-12h1L14 19M5.8 15h6.4M15.5 13.5c.6-1 1.6-1.5 2.7-1.5 1.6 0 2.3.9 2.3 2.3V19M20.5 16.3c-3.6-.2-5 .5-5 1.6 0 .7.6 1.2 1.6 1.2 1.9 0 3.4-1.2 3.4-2.8"/>',
    ajustes: '<path d="M4 7h10M18 7h2M4 17h2M10 17h10M14 5v4M6 15v4"/>',
  };
  const icSecao = (k) => `<svg class="ic-secao" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">${IC_SECAO[k]}</svg>`;
  function flashAbertos() { return GLOSSARIO.filter((g) => !g.capitulo || !ITEM_CAP[g.capitulo] || liberado(ITEM_CAP[g.capitulo])); }
  function cartaoSecao(k, href, titulo, linha, barra, faixa) {
    return `<a class="card mod-card secao-card" href="${href}"><span class="secao-ic">${icSecao(k)}</span><div class="mod-titulo">${titulo}</div><div class="muted small">${linha}</div>
      ${barra === null ? "<span></span>" : `<div class="barra"><i style="width:${barra}%"></i></div>`}<div class="faixa">${faixa.map((f) => `<span>${f}</span>`).join("")}</div></a>`;
  }
  function telaTrilha() { telaInicio(); }
  function telaInicio() {
    const total = SEQ.length, nFeitos = SEQ.filter(feito).length, a = atual();
    let html = `<section class="heroi"><div>
      <p class="heroi-num"><b>${nFeitos}</b> de ${total} etapas concluídas</p>
      <div class="barra grossa"><i style="width:${pct(nFeitos, total)}%"></i></div></div>`;
    if (a) {
      const q = a.tipo === "cap" ? melhorQuiz(a.id) : melhorProva(a.id);
      const dica = q !== null ? `Última nota: ${q}%. Precisa de ${NOTA}%.` : a.tipo === "cap" ? `Módulo ${a.cap.mod.num}. ${a.cap.mod.titulo}` : `${a.prova.questoes.length} questões · ${a.prova.minutos} min`;
      html += `<a class="proximo" href="${rotaItem(a)}"><div class="muted small">Próximo passo</div>
        <div class="proximo-titulo">${esc(tituloItem(a))}</div><div class="muted small">${esc(dica)}</div><span class="btn primario">${nFeitos ? "Continuar" : "Começar"} ${IC.seta}</span></a>`;
    } else html += `<div class="proximo"><div class="proximo-titulo">Curso concluído</div><a class="btn primario" href="#projeto-10">Projeto final</a></div>`;
    html += `</section>`;
    const caps = CAPS.filter(capFeito).length, provasOk = PROVAS.filter((p) => feito(ITEM_PROVA[p.id])).length;
    const projAb = PROJETOS.filter(projetoAberto).length, hoje = Date.now();
    const devidos = flashAbertos().filter((g) => { const f = estado.flash[g.termo]; return !f || f.proxima <= hoje; }).length;
    const blocoAtual = a ? (a.bloco === "F" ? "prova final" : "bloco " + a.bloco) : "concluído";
    html += `<div class="secoes">`
      + cartaoSecao("aulas", "#aulas", "Aulas", `${caps} de ${CAPS.length} capítulos`, pct(caps, CAPS.length), [`${MODULOS.length} módulos`, `agora: ${blocoAtual}`])
      + cartaoSecao("provas", "#provas", "Provas", `${provasOk} de ${PROVAS.length} aprovadas`, pct(provasOk, PROVAS.length), ["uma por bloco", `${NOTA}% para passar`])
      + cartaoSecao("projetos", "#projetos", "Projetos", `${projAb} de ${PROJETOS.length} abertos`, pct(projAb, PROJETOS.length), ["portfólio no GitHub"])
      + cartaoSecao("revisar", "#revisar", "Revisar", `${devidos} cartões para hoje`, null, ["flashcards", "repetição espaçada"])
      + cartaoSecao("glossario", "#glossario", "Glossário", `${GLOSSARIO.length} termos`, null, ["com o capítulo de cada um"])
      + cartaoSecao("ajustes", "#ajustes", "Ajustes", "Tema e modo livre", null, [STATUS_CURTO[nuvem.status] || "salvo neste aparelho"])
      + `</div>`;
    ligarCartoes(tela(html, true));
  }
  function statusBloco(b) {
    const its = SEQ.filter((x) => x.bloco === b), n = its.filter(feito).length;
    const st = n === its.length ? "feito" : its.some(liberado) ? "andando" : "fechado";
    return { its, n, st, chip: st === "fechado" ? `${IC.cadeado} fechado` : st === "feito" ? `${IC.ok} concluído` : `${pct(n, its.length)}%` };
  }
  function telaAulas() {
    let html = migalhas(["Aulas", ""]) + `<h2>Aulas</h2><div class="grid">`;
    for (const b of Object.keys(BLOCOS)) {
      const { its, n, st } = statusBloco(b), mods = MODULOS.filter((x) => x.bloco === b);
      const caps = mods.reduce((s, m) => s + m.caps.length, 0);
      html += `<a class="card mod-card${st === "fechado" ? " fechado" : ""}${st === "feito" ? " feito" : ""}" href="#bloco-${b.toLowerCase()}"><div class="rotulo">${st === "fechado" ? IC.cadeado : ""}Bloco ${b}</div><div class="mod-titulo">${esc(BLOCOS[b])}</div>
        <div class="barra"><i style="width:${pct(n, its.length)}%"></i></div><div class="faixa"><span>${mods.length} módulos</span><span>${caps} capítulos</span><span>${st === "fechado" ? "fechado" : st === "feito" ? "concluído" : pct(n, its.length) + "%"}</span></div></a>`;
    }
    html += PROVAS.filter((x) => !BLOCOS[x.bloco]).map(cartaoProva).join("") + `</div>`;
    ligarCartoes(tela(html, true));
  }
  function telaBloco(b) {
    if (b === "F") { const f = PROVAS.find((x) => !BLOCOS[x.bloco]); return f ? telaProva(f.id) : telaAulas(); }
    if (!BLOCOS[b]) return telaAulas();
    const { chip, st } = statusBloco(b);
    let html = migalhas(mAulas, ["Bloco " + b, ""]) + `<div class="titulo-chip"><h2>${esc(BLOCOS[b])}</h2><span class="chip ${st}">${chip}</span></div><div class="grid">`;
    for (const m of MODULOS.filter((x) => x.bloco === b)) html += cartaoModulo(m);
    const p = PROVAS.find((x) => x.bloco === b);
    if (p) html += cartaoProva(p);
    ligarCartoes(tela(html + `</div>`, true));
  }
  function telaModulo(num) {
    const m = MODULOS.find((x) => x.num === num);
    if (!m) return telaAulas();
    const n = m.caps.filter(capFeito).length, a = atual();
    let html = migalhas(mAulas, mBloco(m.bloco), ["Módulo " + m.num, ""]) + `<h2>${esc(m.titulo)}</h2>
      <div class="linha-progresso"><div class="barra"><i style="width:${pct(n, m.caps.length)}%"></i></div><span class="muted small">${n} de ${m.caps.length}</span></div><div class="card lista-caps">`;
    for (const c of m.caps) {
      const it = ITEM_CAP[c.id], f = feito(it), lib = liberado(it), eh = a && a.id === c.id, q = melhorQuiz(c.id);
      html += `<a class="cap-linha${f ? " feito" : ""}${lib ? "" : " fechado"}${eh ? " atual" : ""}" href="#cap-${rotaDe(c.id)}"><span class="num">${c.id}</span><span class="t">${esc(c.titulo)}</span><span class="st">${f ? IC.ok : !lib ? IC.cadeado : eh ? "próximo" : q !== null ? q + "%" : ""}</span></a>`;
    }
    html += `</div>`;
    const sol = textoArq("exercicios/m" + dois(num) + "/solucoes.md") !== null, pasta = "exercicios/m" + dois(num);
    if (sol || pasta in PASTA_IDX) html += `<div class="acoes">${sol ? `<a class="btn" href="#solucoes-m${dois(num)}">${IC.arquivo} Soluções</a>` : ""}${pasta in PASTA_IDX ? `<a class="btn" href="#pasta-${PASTA_IDX[pasta]}">${IC.pasta} Arquivos</a>` : ""}</div>`;
    tela(html, true);
  }
  function cartaoModulo(m) {
    const n = m.caps.filter(capFeito).length, aberto = moduloAberto(m.num), tudo = n === m.caps.length;
    const perguntas = m.caps.reduce((s, c) => s + (QUIZ[c.id] || []).length, 0);
    const status = tudo ? "concluído" : !aberto ? "fechado" : n ? "em andamento" : "aberto";
    return `<a class="card mod-card${aberto ? "" : " fechado"}${tudo ? " feito" : ""}" href="#modulo-${m.num}">
      <div class="rotulo">${aberto ? "" : IC.cadeado}Módulo ${m.num}</div><div class="mod-titulo">${esc(m.titulo)}</div>
      <div class="barra"><i style="width:${pct(n, m.caps.length)}%"></i></div>
      <div class="faixa"><span>${m.caps.length} capítulos</span><span>${perguntas} perguntas</span><span>${status}</span></div></a>`;
  }
  function cartaoProva(p) {
    const it = ITEM_PROVA[p.id], f = feito(it), lib = liberado(it), m = melhorProva(p.id);
    const status = f ? `aprovado, ${m}%` : m !== null ? `melhor: ${m}%` : lib ? "aberta" : "fechada";
    return `<a class="card mod-card prova-card${lib ? "" : " fechado"}${f ? " feito" : ""}" href="#prova-${p.id}">
      <div class="rotulo">${lib ? "" : IC.cadeado}Prova</div><div class="mod-titulo">${esc(p.titulo.replace(/^Prova (do|da) /, "").replace(/^./, (c) => c.toUpperCase()))}</div>
      <div class="barra"><i style="width:${f ? 100 : m || 0}%"></i></div>
      <div class="faixa"><span>${p.questoes.length} questões</span><span>${p.minutos} min</span><span>${status}</span></div></a>`;
  }
  // Fileiras deslizáveis (setas e teclado) e cartões que mostram a faixa ao tocar e segurar
  function ligarCartoes(el) {
    for (const f of $$(".fileira", el)) {
      const rolar = (dir) => f.scrollBy({ left: dir * f.clientWidth * 0.8, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
      const cab = f.previousElementSibling;
      if (cab) for (const b of $$(".setas button", cab)) b.addEventListener("click", () => rolar(+b.dataset.dir));
      f.addEventListener("keydown", (e) => {
        if (e.target !== f) return;
        if (e.key === "ArrowRight") { e.preventDefault(); rolar(1); }
        else if (e.key === "ArrowLeft") { e.preventDefault(); rolar(-1); }
      });
    }
    for (const c of $$(".mod-card", el)) {
      let timer = null, segurou = false;
      const soltar = () => { clearTimeout(timer); timer = null; };
      c.addEventListener("pointerdown", (e) => {
        if (e.pointerType === "mouse") return;
        segurou = false; soltar();
        timer = setTimeout(() => { segurou = true; for (const o of $$(".mod-card.segurando")) o.classList.remove("segurando"); c.classList.add("segurando"); }, 450);
      });
      for (const ev of ["pointerup", "pointercancel", "pointerleave"]) c.addEventListener(ev, soltar);
      c.addEventListener("contextmenu", (e) => { if (segurou || timer) e.preventDefault(); });
      c.addEventListener("click", (e) => { if (segurou) { e.preventDefault(); segurou = false; } });
    }
  }
  document.addEventListener("pointerdown", (e) => {
    if (!e.target.closest || !e.target.closest(".mod-card.segurando")) for (const o of $$(".mod-card.segurando")) o.classList.remove("segurando");
  });

  function telaCapitulo(id) {
    const c = CAP[id];
    if (!c) return telaTrilha();
    const it = ITEM_CAP[id];
    if (!liberado(it)) return telaFechada("O capítulo " + id);
    const prox = SEQ[it.i + 1], ant = SEQ[it.i - 1];
    const perguntas = (QUIZ[id] || []).length, q = melhorQuiz(id), f = feito(it);
    let html = migalhas(mAulas, mBloco(c.mod.bloco), mModulo(c.mod), [c.id, ""]) + `<h2>${esc(c.id)} ${esc(c.titulo)}</h2>`;
    html += playerAudio(id);
    if (c === c.mod.caps[0] && c.mod.intro) html += renderMd(c.mod.intro);
    html += renderMd(c.md);
    html += `<div class="fim-cap ${f ? "ok" : ""}">`;
    if (f) html += `<div class="fim-txt"><b>${IC.ok} Capítulo concluído.</b> Melhor nota no quiz: ${q}%.</div><div class="acoes">${prox ? `<a class="btn primario" href="${rotaItem(prox)}">Próximo: ${esc(tituloItem(prox))}</a>` : ""}<a class="btn" href="#quiz-${rotaDe(id)}">Refazer o quiz</a></div>`;
    else html += `<div class="fim-txt"><b>Para abrir o próximo passo</b>, faça o quiz deste capítulo e acerte pelo menos ${NOTA}%.${q !== null ? ` Sua melhor nota até agora: ${q}%.` : ""}</div><div class="acoes"><a class="btn primario" href="#quiz-${rotaDe(id)}">Fazer o quiz (${perguntas} perguntas)</a></div>`;
    const pasta = pastaDoCap(c), sol = textoArq("exercicios/m" + dois(c.mod.num) + "/solucoes.md") !== null;
    if (pasta || sol) html += `<div class="material">${pasta ? `<a href="#pasta-${PASTA_IDX[pasta]}">${IC.pasta} Arquivos dos exercícios</a>` : ""}${sol ? `<a href="#solucoes-m${dois(c.mod.num)}">${IC.arquivo} Soluções do módulo ${c.mod.num}</a>` : ""}</div>`;
    html += `</div><div class="nav-cap">`;
    html += ant ? `<a href="${rotaItem(ant)}"><small>Anterior</small>${esc(tituloItem(ant))}</a>` : "<span></span>";
    html += prox ? `<a class="prox${liberado(prox) ? "" : " fechado"}" href="${rotaItem(prox)}"><small>${liberado(prox) ? "Próximo" : "Próximo (abre com o quiz)"}</small>${esc(tituloItem(prox))}</a>` : "<span></span>";
    html += `</div>`;
    const el = tela(html);
    enfeitar(el, "APOSTILA.md");
    ligarAudio(el, c);
  }

  // Aula em áudio: um MP3 por capítulo em site/audio/ (lista em DADOS.audios, gerada pelo build.py).
  // No app (GitHub Pages) o caminho é relativo; no hub do Claude o arquivo vem do mesmo endereço do Pages.
  const PAGES = "https://gustavogigli.github.io/curso-ia/";
  const AUDIOS = DADOS.audios || {};
  const VELOCIDADES = [1, 1.25, 1.5, 1.75, 2];

  function lerAudio(k, pad) { try { const v = localStorage.getItem("curso-ia-audio-" + k); return v === null ? pad : v; } catch (e) { return pad; } }
  function gravarAudio(k, v) { try { localStorage.setItem("curso-ia-audio-" + k, v); } catch (e) { /* modo privado */ } }
  function playerAudio(id) {
    const a = AUDIOS[id];
    if (!a) return "";
    // No hub do Claude não há site/audio: o cartão leva para a mesma aula no app.
    if (window.__ehApp !== true) return `<a class="aula-audio card aa-link" href="${PAGES}#cap-${rotaDe(id)}" target="_blank" rel="noopener"><span class="aa-ic">${IC_FONE}</span><div><b>Ouvir a aula em áudio</b><div class="muted small">${a.min} min · abre no app do curso</div></div></a>`;
    const vel = +lerAudio("vel", 1);
    return `<div class="aula-audio card"><div class="aa-topo"><span class="aa-ic">${IC_FONE}</span><div><b>Aula em áudio</b><div class="muted small">${a.min} min · ouça no carro ou andando; a tela pode ficar bloqueada</div></div></div>`
      + `<audio controls preload="none" src="${esc(a.arq)}"></audio>`
      + `<div class="aa-vel" role="group" aria-label="Velocidade">${VELOCIDADES.map((v) => `<button type="button" class="chip${v === vel ? " ativo" : ""}" data-vel="${v}">${String(v).replace(".", ",")}x</button>`).join("")}</div></div>`;
  }
  function ligarAudio(el, c) {
    const au = $("audio", el);
    if (!au) return;
    const chave = "pos-" + c.id;
    au.playbackRate = +lerAudio("vel", 1);
    au.addEventListener("loadedmetadata", () => {
      const pos = +lerAudio(chave, 0);
      if (pos > 5 && pos < au.duration - 10) au.currentTime = pos;
      au.playbackRate = +lerAudio("vel", 1);
    });
    au.addEventListener("play", () => {
      if ("mediaSession" in navigator) navigator.mediaSession.metadata = new MediaMetadata({ title: c.id + " " + c.titulo, artist: "Trilha AI", album: "Módulo " + c.mod.num, artwork: [{ src: PAGES + "app/icone-512.png", sizes: "512x512", type: "image/png" }] });
    });
    let ultimo = 0;
    au.addEventListener("timeupdate", () => { if (Math.abs(au.currentTime - ultimo) > 5) { ultimo = au.currentTime; gravarAudio(chave, Math.floor(ultimo)); } });
    au.addEventListener("ended", () => gravarAudio(chave, 0));
    for (const b of $$(".aa-vel button", el)) b.addEventListener("click", () => {
      au.playbackRate = +b.dataset.vel; gravarAudio("vel", b.dataset.vel);
      for (const o of $$(".aa-vel button", el)) o.classList.toggle("ativo", o === b);
    });
  }
  const IC_FONE = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 18v-6a9 9 0 0 1 18 0v6"/><path d="M21 19a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3zM3 19a2 2 0 0 0 2 2h1a2 2 0 0 0 2-2v-3a2 2 0 0 0-2-2H3z"/></svg>';

  function telaQuiz(id) {
    const perguntas = QUIZ[id] || [], c = CAP[id], it = ITEM_CAP[id];
    if (!c || !perguntas.length) return telaTrilha();
    if (!liberado(it)) return telaFechada("O quiz do capítulo " + id);
    let i = 0, acertos = 0;
    if (restaurar.quiz === id) { i = Math.min(restaurar.i | 0, perguntas.length); acertos = restaurar.acertos | 0; }
    restaurar = {};
    const desenhar = () => {
      if (i >= perguntas.length) {
        const nota = pct(acertos, perguntas.length), jaEra = feito(it);
        const ant = estado.quizzes[id];
        estado.quizzes[id] = { melhor: Math.max(nota, ant ? ant.melhor : 0), ultima: nota, data: new Date().toISOString() };
        if (nota >= NOTA && !estado.lidos[id]) estado.lidos[id] = new Date().toISOString();
        salvar(); montarSidebar(); marcarSidebar(rotaAtual); atualizarAtalhos();
        const prox = SEQ[it.i + 1];
        let html = migalhas(mAulas, mModulo(c.mod), [id, "#cap-" + rotaDe(id)], ["Quiz", ""]) + `<h2>${nota >= NOTA ? "Mandou bem" : "Vale revisar"}: ${acertos} de ${perguntas.length}</h2><div class="card"><div class="barra grossa"><i style="width:${nota}%"></i></div>`;
        if (nota >= NOTA) html += `<p>${nota}% de acerto. ${jaEra ? "Este capítulo já estava concluído." : prox ? `<b>Próximo passo liberado:</b> ${esc(tituloItem(prox))}.` : "Capítulo concluído."}</p><div class="acoes">${prox ? `<a class="btn primario" href="${rotaItem(prox)}">${prox.tipo === "prova" ? "Ir para a prova" : "Próximo capítulo"}</a>` : ""}<a class="btn" href="#cap-${rotaDe(id)}">Voltar ao capítulo</a></div>`;
        else html += `<p>${nota}% de acerto. Precisa de ${NOTA}% para abrir o próximo passo. Releia as seções das perguntas que errou e tente de novo.</p><div class="acoes"><button class="btn primario" id="refazer" type="button">Refazer o quiz</button><a class="btn" href="#cap-${rotaDe(id)}">Voltar ao capítulo</a></div>`;
        html += `</div>`;
        tela(html);
        const r = $("#refazer"); if (r) r.addEventListener("click", () => telaQuiz(id));
        return;
      }
      const p = perguntas[i];
      const el = tela(migalhas(mAulas, mModulo(c.mod), [id, "#cap-" + rotaDe(id)], ["Quiz", ""]) + `
        <div class="progresso-quiz"><span>${i + 1} de ${perguntas.length}</span><div class="barra"><i style="width:${pct(i, perguntas.length)}%"></i></div><span>${acertos} certa(s)</span></div>
        <div class="card"><div class="md enunciado">${renderMd(p.pergunta)}</div><div class="opcoes">${p.opcoes.map((o, k) => `<button class="opcao" data-k="${k}" type="button"><span class="letra">${"ABCDEFG"[k]}</span><span>${renderInline(o)}</span></button>`).join("")}</div><div id="fb"></div></div>`);
      vivo = { quiz: id, i, acertos };
      enfeitar(el, "APOSTILA.md");
      for (const b of $$(".opcao", el)) b.addEventListener("click", () => {
        const k = +b.dataset.k, certo = k === p.correta;
        if (certo) acertos++;
        vivo = { quiz: id, i: i + 1, acertos };
        for (const o of $$(".opcao", el)) { o.disabled = true; if (+o.dataset.k === p.correta) o.classList.add("certa"); }
        if (!certo) b.classList.add("errada");
        $("#fb").innerHTML = `<div class="explicacao"><b>${certo ? "Certo." : "Não foi dessa vez."}</b> ${renderInline(p.explicacao || "")}</div><div class="acoes"><button class="btn primario" id="seguir" type="button">${i + 1 < perguntas.length ? "Próxima" : "Ver resultado"}</button></div>`;
        $("#seguir").addEventListener("click", () => { i++; desenhar(); });
        $("#seguir").focus();
      });
    };
    desenhar();
  }

  /* Provas */
  let relogio = null;
  function pararRelogio() { if (relogio) { clearInterval(relogio); relogio = null; } }
  function telaProvas() {
    let html = migalhas(["Provas", ""]) + `<h2>Provas</h2><p class="muted">Uma por bloco e uma final. ${NOTA}% na parte objetiva abre o bloco seguinte.</p><div class="grid">`;
    html += PROVAS.map(cartaoProva).join("") + `</div>`;
    ligarCartoes(tela(html, true));
  }
  function telaProva(id) {
    const p = PROVA[id];
    if (!p) return telaProvas();
    const it = ITEM_PROVA[id];
    if (!liberado(it)) return telaFechada("A " + p.titulo.charAt(0).toLowerCase() + p.titulo.slice(1), true);
    const m = melhorProva(id), f = feito(it), prox = SEQ[it.i + 1];
    const hist = estado.provas.filter((r) => r.id === id);
    let html = migalhas(["Provas", "#provas"], [p.titulo.replace(/^Prova (do|da) /, "").replace(/:.*/, "").replace(/^./, (x) => x.toUpperCase()), ""]) + `<h2>${esc(p.titulo)}</h2><div class="card destaque">`;
    html += f ? `<p><b>${IC.ok} Aprovado na parte objetiva com ${m}%.</b> ${prox ? `O próximo passo já está aberto: ${esc(tituloItem(prox))}.` : ""}</p>`
      : m !== null ? `<p>Sua melhor nota na parte objetiva: <b>${m}%</b>. Precisa de ${NOTA}% para abrir ${prox ? "o próximo bloco" : "o fim do curso"}.</p>`
      : `<p>${p.questoes.length} questões objetivas, ${p.minutos} minutos, sem consulta. Com ${NOTA}% ou mais, ${prox ? "o próximo bloco abre" : "você conclui o curso"}.</p>`;
    html += `<div class="acoes"><a class="btn primario" href="#objetiva-${id}">${hist.length ? "Fazer a parte objetiva de novo" : "Começar a parte objetiva"}</a>${f && prox ? `<a class="btn" href="${rotaItem(prox)}">Próximo passo</a>` : ""}${provaTentada(id) || estado.livre ? `<a class="btn" href="#gabarito-${id}">Gabarito comentado</a>` : ""}</div>`;
    if (hist.length) html += `<p class="muted small">Tentativas: ${hist.map((r) => r.pct + "%").join(", ")}</p>`;
    html += `</div>`;
    const md = textoArq("provas/" + id + ".md");
    if (md) html += `<div class="md">${renderMd(md.replace(/^# .*\n/, ""))}</div>`;
    enfeitar(tela(html), "provas/" + id + ".md");
  }
  function telaGabarito(id) {
    const p = PROVA[id], md = (DADOS.gabaritos || {})[id];
    if (!p || !md) return telaProvas();
    if (!provaTentada(id) && !estado.livre) {
      return tela(`<div class="card fechada"><div class="selo">${IC.cadeado}</div><h2>O gabarito abre depois da sua primeira tentativa</h2><p>Faça a parte objetiva da ${esc(p.titulo.charAt(0).toLowerCase() + p.titulo.slice(1))} primeiro. Depois o gabarito comentado das três partes fica aqui.</p><div class="acoes"><a class="btn primario" href="#prova-${id}">Ir para a prova</a></div></div>`);
    }
    enfeitar(tela(migalhas(["Provas", "#provas"], [p.titulo.replace(/:.*/, ""), "#prova-" + id], ["Gabarito", ""]) + `<div class="md">${renderMd(md)}</div>`), "provas/gabaritos/" + id + ".md");
  }
  function telaObjetiva(id) {
    const p = PROVA[id];
    if (!p) return telaProvas();
    if (!liberado(ITEM_PROVA[id])) return telaFechada("A " + p.titulo.charAt(0).toLowerCase() + p.titulo.slice(1), true);
    const respostas = {};
    let fim = Date.now() + p.minutos * 60e3;
    if (restaurar.prova === id && restaurar.fim > Date.now()) { Object.assign(respostas, restaurar.respostas || {}); fim = restaurar.fim; }
    restaurar = {};
    let html = `<div class="topo-prova"><div>${migalhas(["Provas", "#provas"], [p.titulo.replace(/:.*/, ""), "#prova-" + id], ["Parte objetiva", ""])}<h2>${esc(p.titulo)}</h2></div><div class="cronometro" id="cron" aria-live="off"></div></div><p class="muted small">Sem consulta. As respostas aparecem quando você entregar.</p>`;
    p.questoes.forEach((q, n) => {
      html += `<div class="card questao" data-q="${esc(q.id)}"><div class="muted small">Questão ${n + 1} de ${p.questoes.length}${q.capitulo ? " · capítulo " + esc(q.capitulo) : ""}</div><div class="enunciado">${renderMd(q.pergunta)}</div><div class="opcoes">${q.opcoes.map((o, k) => `<button class="opcao" data-k="${k}" type="button"><span class="letra">${"ABCDEFG"[k]}</span><span>${renderInline(o)}</span></button>`).join("")}</div><div class="fb"></div></div>`;
    });
    html += `<div id="aviso"></div><div class="acoes"><button class="btn primario" id="entregar" type="button">Entregar prova</button><a class="btn" href="#prova-${id}">Sair sem entregar</a></div>`;
    const el = tela(html);
    enfeitar(el, "provas/" + id + ".md");
    const lembrar = () => { vivo = { prova: id, respostas: Object.assign({}, respostas), fim }; };
    lembrar();
    for (const card of $$(".questao", el)) {
      const dada = respostas[card.dataset.q];
      for (const b of $$(".opcao", card)) {
        if (dada === +b.dataset.k) b.classList.add("marcada");
        b.addEventListener("click", () => {
          if (b.disabled) return;
          for (const o of $$(".opcao", card)) o.classList.remove("marcada");
          b.classList.add("marcada"); respostas[card.dataset.q] = +b.dataset.k; lembrar();
        });
      }
    }
    let entregue = false;
    const entregar = (tempo) => {
      if (entregue) return; entregue = true;
      pararRelogio(); vivo = {};
      let acertos = 0; const revisar = {};
      for (const q of p.questoes) {
        const card = $(`.questao[data-q="${CSS.escape(q.id)}"]`, el), dada = respostas[q.id];
        const ok = dada === q.correta; if (ok) acertos++; else if (q.capitulo) revisar[q.capitulo] = (revisar[q.capitulo] || 0) + 1;
        for (const o of $$(".opcao", card)) { o.disabled = true; if (+o.dataset.k === q.correta) o.classList.add("certa"); else if (+o.dataset.k === dada) o.classList.add("errada"); }
        $(".fb", card).innerHTML = `<div class="explicacao"><b>${ok ? "Certo." : dada === undefined ? "Em branco." : "Errado."}</b> ${renderInline(q.explicacao || "")}</div>`;
      }
      const nota = pct(acertos, p.questoes.length), jaEra = feito(ITEM_PROVA[id]);
      estado.provas.push({ id, pct: nota, data: new Date().toISOString() }); salvar();
      montarSidebar(); marcarSidebar(rotaAtual); atualizarAtalhos();
      const prox = SEQ[ITEM_PROVA[id].i + 1];
      const lista = Object.entries(revisar).sort((a, b) => b[1] - a[1]).map(([cap, n]) => `<li><a href="#cap-${rotaDe(cap)}">${esc(cap)} ${CAP[cap] ? esc(CAP[cap].titulo) : ""}</a> (${n} erro${n > 1 ? "s" : ""})</li>`).join("");
      const res = document.createElement("div"); res.className = "card destaque";
      let msg;
      if (nota >= NOTA) msg = jaEra ? "Você já estava aprovado nesta prova." : prox ? `<b>Aprovado.</b> ${prox.tipo === "prova" ? "A prova final está aberta." : `O bloco ${esc(prox.bloco)} está aberto.`}` : "<b>Aprovado.</b> Você concluiu a trilha do curso.";
      else msg = `Abaixo de ${NOTA}%. Revise os capítulos da lista e tente de novo quando quiser.`;
      res.innerHTML = `<h3 style="margin-top:0">${tempo ? "Tempo esgotado. " : ""}Parte objetiva: ${acertos} de ${p.questoes.length} (${nota}%)</h3><div class="barra grossa"><i style="width:${nota}%"></i></div><p>${msg}</p><p class="muted small">As partes discursiva e prática estão no enunciado da prova; o gabarito comentado já está aberto.</p>${lista ? `<b>O que revisar</b><ul>${lista}</ul>` : "<p>Nenhum erro. Excelente.</p>"}<div class="acoes">${nota >= NOTA && prox ? `<a class="btn primario" href="${rotaItem(prox)}">Próximo passo</a>` : ""}<a class="btn" href="#gabarito-${id}">Gabarito comentado</a><a class="btn" href="#prova-${id}">Voltar à prova</a></div>`;
      el.prepend(res); window.scrollTo(0, 0);
      $("#entregar").disabled = true; $("#aviso").innerHTML = "";
    };
    const tick = () => {
      const r = Math.max(0, fim - Date.now()), mm = Math.floor(r / 60e3), ss = Math.floor((r % 60e3) / 1e3);
      const cron = $("#cron"); if (!cron) return pararRelogio();
      cron.textContent = `${dois(mm)}:${dois(ss)}`;
      cron.classList.toggle("acabando", r < 5 * 60e3);
      if (r <= 0) entregar(true);
    };
    $("#entregar").addEventListener("click", () => {
      const faltam = p.questoes.length - Object.keys(respostas).length;
      if (!faltam) return entregar(false);
      $("#aviso").innerHTML = `<div class="card aviso"><p><b>${faltam} questão(ões) em branco.</b> Questão em branco conta como erro.</p><div class="acoes"><button class="btn primario" id="mesmo" type="button">Entregar assim mesmo</button><button class="btn" id="voltar" type="button">Voltar e responder</button></div></div>`;
      $("#mesmo").addEventListener("click", () => entregar(false));
      $("#voltar").addEventListener("click", () => { $("#aviso").innerHTML = ""; const vazia = p.questoes.find((q) => respostas[q.id] === undefined); if (vazia) $(`.questao[data-q="${CSS.escape(vazia.id)}"]`, el).scrollIntoView({ block: "center" }); });
    });
    tick(); relogio = setInterval(tick, 1000);
  }

  /* Projetos de portfólio */
  function telaProjetos() {
    let html = migalhas(["Projetos", ""]) + `<h2>Projetos</h2><p class="muted">Dez projetos para o seu GitHub. Cada um abre com o módulo que ele usa.</p><div class="grid">`;
    for (const p of PROJETOS) {
      const ab = projetoAberto(p), apos = (p.apos.length > 1 ? "módulos " + p.apos.join(" e ") : "módulo " + p.apos[0]);
      html += `<a class="card mod-card${ab ? "" : " fechado"}" href="#projeto-${p.n}"><div class="rotulo">${ab ? "" : IC.cadeado}Projeto ${+p.n}</div><div class="mod-titulo">${esc(p.titulo)}</div><span></span>
        <div class="faixa"><span>depois do ${apos}</span><span>${ab ? "aberto" : "fechado"}</span></div></a>`;
    }
    html += `</div>`;
    const md = textoArq("portfolio/README.md");
    if (md) html += `<div class="md">${renderMd(md.split(/\n(?=## )/).slice(1).join("\n"))}</div>`;
    const el = tela(html, true);
    enfeitar(el, "portfolio/README.md");
    ligarCartoes(el);
  }
  function telaProjeto(n) {
    const p = n === "perfil" ? { n, arquivo: "portfolio/perfil-github.md", titulo: "Perfil do GitHub", apos: [2] } : PROJETO[n];
    if (!p) return telaProjetos();
    if (!projetoAberto(p)) return telaFechada("Este projeto");
    const md = textoArq(p.arquivo) || "";
    enfeitar(tela(migalhas(["Projetos", "#projetos"], [p.n === "perfil" ? "Perfil" : "Projeto " + +p.n, ""]) + `<div class="md">${renderMd(md)}</div>`), p.arquivo);
  }

  /* Soluções e arquivos dos exercícios */
  function telaSolucoes(num) {
    const md = textoArq("exercicios/m" + dois(num) + "/solucoes.md");
    if (md === null) return telaTrilha();
    if (!estado.livre && !moduloAberto(num)) return telaFechada("O módulo " + num);
    const pasta = "exercicios/m" + dois(num);
    const mod = MODULOS.find((x) => x.num === num);
    const el = tela(migalhas(mAulas, mModulo(mod), ["Soluções", ""]) + `<div class="acoes" style="margin-top:0"><a class="btn" href="#pasta-${PASTA_IDX[pasta]}">${IC.pasta} Arquivos do módulo</a></div>`
      + `<div class="alerta tip"><span class="alerta-rotulo">Antes de olhar</span>Tente o exercício primeiro. A solução ensina mais depois que você travou nela.</div><div class="md">${renderMd(md)}</div>`);
    enfeitar(el, pasta + "/solucoes.md");
  }
  function trilhaCaminho(d) {
    const partes = d.split("/");
    return `<a href="#inicio">Início</a> / ` + partes.map((p, k) => {
      const sub = partes.slice(0, k + 1).join("/");
      return k < partes.length - 1 && sub in PASTA_IDX ? `<a href="#pasta-${PASTA_IDX[sub]}">${esc(p)}</a>` : `<span>${esc(p)}</span>`;
    }).join(" / ");
  }
  function telaPasta(i) {
    const d = PASTAS[i];
    if (d === undefined) return telaTrilha();
    const mod = moduloDoCaminho(d);
    if (mod !== null && !estado.livre && !moduloAberto(mod)) return telaFechada("O módulo " + mod);
    const pref = d + "/";
    const subs = PASTAS.filter((x) => x.startsWith(pref) && !x.slice(pref.length).includes("/")).sort((a, b) => a.localeCompare(b, "pt", { numeric: true }));
    const arqs = ARQS.map((a, k) => ({ a, k })).filter(({ a }) => a.p.startsWith(pref) && !a.p.slice(pref.length).includes("/"));
    const total = ARQS.filter((a) => a.p.startsWith(pref)).length;
    let html = `<div class="cap-meta caminho">${trilhaCaminho(d)}</div><h2>${esc(d.split("/").pop())}</h2>`;
    const leia = textoArq(pref + "README.md");
    html += `<div class="card"><div class="lista-arq">`;
    for (const s of subs) html += `<a href="#pasta-${PASTA_IDX[s]}">${IC.pasta}<span>${esc(s.slice(pref.length))}</span>${CAP[s.slice(pref.length)] ? `<span class="muted small">${esc(CAP[s.slice(pref.length)].titulo)}</span>` : ""}</a>`;
    for (const { a, k } of arqs) html += `<a href="#arquivo-${k}">${IC.arquivo}<span>${esc(a.p.slice(pref.length))}</span></a>`;
    html += `</div><div class="acoes"><button class="btn" id="zip" type="button">Baixar a pasta (.zip, ${total} arquivo${total > 1 ? "s" : ""})</button></div><p class="muted small" id="aviso-zip"></p></div>`;
    if (leia) html += `<div class="md">${renderMd(leia)}</div>`;
    const el = tela(html);
    if (leia) enfeitar(el, pref + "README.md");
    $("#zip").addEventListener("click", () => baixarPasta(d, $("#aviso-zip")));
  }
  const LINGUAGEM = { py: "python", ps1: "powershell", json: "json", jsonl: "json", yml: "yaml", toml: "toml", sql: "sql", html: "html", csv: "csv", txt: "text", md: "markdown" };
  function telaArquivo(i) {
    const a = ARQS[i];
    if (!a) return telaTrilha();
    const mod = moduloDoCaminho(a.p);
    if (mod !== null && !estado.livre && !moduloAberto(mod)) return telaFechada("O módulo " + mod);
    const rota = rotaArquivo(a.p, "");
    if (rota && rota !== "#arquivo-" + i) { location.replace(rota); return; }
    const nome = a.p.split("/").pop(), ext = (nome.match(/\.([^.]+)$/) || [])[1] || "";
    const dir = a.p.includes("/") ? a.p.slice(0, a.p.lastIndexOf("/")) : "";
    let html = `<div class="cap-meta caminho">${dir ? trilhaCaminho(dir) + " /" : ""}</div><h2>${esc(nome)}</h2><div class="acoes">`;
    if (a.t !== undefined) html += `<button class="btn primario" id="copiar-arq" type="button">Copiar o conteúdo</button>`;
    html += `<button class="btn" id="baixar-arq" type="button">Baixar${PODE_BAIXAR.test(nome) ? "" : " (.zip)"}</button></div><p class="muted small" id="aviso-arq"></p>`;
    if (a.t === undefined) {
      html += /\.png$/i.test(nome) ? `<div class="card"><img alt="${esc(nome)}" src="data:image/png;base64,${a.b}"></div>` : `<div class="card muted">Arquivo binário (${esc(ext)}). Use Baixar.</div>`;
    } else if (ext === "md") html += `<div class="card md">${renderMd(a.t)}</div>`;
    else html += `<pre><code class="language-${LINGUAGEM[ext] || "text"}">${esc(a.t)}</code></pre>`;
    const el = tela(html);
    enfeitar(el, a.p);
    const cp = $("#copiar-arq"); if (cp) cp.addEventListener("click", () => copiar(a.t, cp));
    $("#baixar-arq").addEventListener("click", () => baixarArquivo(i, $("#aviso-arq")));
  }

  /* Flashcards com repetição espaçada simples (caixas de Leitner), só dos capítulos já abertos */
  const INTERVALOS = [0, 1, 3, 7, 16, 35];
  function telaFlashcards() {
    const abertos = flashAbertos();
    const hoje = Date.now();
    const devidos = abertos.filter((g) => { const f = estado.flash[g.termo]; return !f || f.proxima <= hoje; });
    const porCaixa = [0, 0, 0, 0, 0, 0];
    for (const g of abertos) porCaixa[(estado.flash[g.termo] || { caixa: 0 }).caixa]++;
    let fila = embaralhar(devidos.slice()).slice(0, 20), virado = false;
    const desenhar = () => {
      if (!fila.length) {
        tela(migalhas(["Revisar", ""]) + `<h2>Revisar com flashcards</h2><div class="card"><p><b>Nada para revisar agora.</b> Os cartões que você acerta voltam em intervalos cada vez maiores (1, 3, 7, 16 e 35 dias). Novos cartões entram conforme você abre capítulos.</p>${resumoCaixas(porCaixa)}<div class="acoes"><button class="btn" id="todos" type="button">Revisar 20 cartões mesmo assim</button></div></div>`);
        $("#todos").addEventListener("click", () => { fila = embaralhar(abertos.slice()).slice(0, 20); desenhar(); });
        return;
      }
      const g = fila[0];
      const el = tela(migalhas(["Revisar", ""]) + `<h2>Revisar com flashcards</h2><p class="muted small">${abertos.length} termos dos capítulos que você já abriu · ${fila.length} nesta rodada. Toque no cartão para ver a resposta.</p>
        <div class="card flash" id="cartao">${virado
          ? `<div><div class="muted small">${esc(g.termo)}${g.traducao ? " · " + esc(g.traducao) : ""}</div><div class="def">${renderInline(g.definicao)}</div>${g.capitulo && CAP[g.capitulo] ? `<div class="small" style="margin-top:14px"><a href="#cap-${rotaDe(g.capitulo)}">Capítulo ${g.capitulo}</a></div>` : ""}</div>`
          : `<div><div class="termo">${renderInline(g.termo)}</div><div class="muted small" style="margin-top:10px">O que é?</div></div>`}</div>
        <div class="acoes centro">${virado ? `<button class="btn ruim" id="nao" type="button">Não sabia</button><button class="btn bom" id="sim" type="button">Sabia</button>` : `<button class="btn primario" id="virar" type="button">Mostrar resposta</button>`}</div>${resumoCaixas(porCaixa)}`);
      const virar = () => { virado = true; desenhar(); };
      $("#cartao", el).addEventListener("click", () => { if (!virado) virar(); });
      if (!virado) $("#virar").addEventListener("click", virar);
      else {
        const responder = (sabia) => {
          const f = Object.assign({ caixa: 0 }, estado.flash[g.termo]);
          porCaixa[f.caixa]--;
          f.caixa = sabia ? Math.min(f.caixa + 1, 5) : 0;
          porCaixa[f.caixa]++;
          f.quando = Date.now(); f.proxima = f.quando + INTERVALOS[f.caixa] * 864e5;
          estado.flash[g.termo] = f; salvar();
          fila.shift(); if (!sabia) fila.push(g);
          virado = false; desenhar();
        };
        $("#nao").addEventListener("click", () => responder(false));
        $("#sim").addEventListener("click", () => responder(true));
      }
    };
    desenhar();
  }
  function resumoCaixas(c) {
    const nomes = ["Novos", "1 dia", "3 dias", "7 dias", "16 dias", "35 dias"];
    return `<div class="caixas">${c.map((n, i) => `<span class="pill">${nomes[i]}: ${n}</span>`).join("")}</div>`;
  }
  function embaralhar(a) { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }

  /* Glossário */
  function telaGlossario() {
    const el = tela(migalhas(["Glossário", ""]) + `<h2>Glossário</h2><p class="muted">${GLOSSARIO.length} termos. Cada um aponta para o capítulo onde é explicado.</p><div class="busca-wrap larga"><span class="lupa">⌕</span><input id="filtro-g" type="search" placeholder="Filtrar termos" autocomplete="off" aria-label="Filtrar termos"></div><div class="card" id="lista-g"></div>`);
    const desenhar = (f) => {
      const q = semAcento(f || "");
      const itens = GLOSSARIO.filter((g) => !q || semAcento(g.termo + " " + g.traducao + " " + g.definicao).includes(q))
        .sort((a, b) => semAcento(a.termo).localeCompare(semAcento(b.termo)));
      $("#lista-g").innerHTML = itens.length ? itens.map((g) => `<div class="termo-g"><b>${renderInline(g.termo)}</b>${g.traducao ? ` <span class="muted">(${renderInline(g.traducao)})</span>` : ""}<div>${renderInline(g.definicao)}</div>${g.capitulo && CAP[g.capitulo] ? `<div class="small"><a href="#cap-${rotaDe(g.capitulo)}">Capítulo ${g.capitulo}. ${esc(CAP[g.capitulo].titulo)}</a></div>` : ""}</div>`).join("") : `<p class="muted">Nenhum termo encontrado.</p>`;
    };
    desenhar("");
    $("#filtro-g", el).addEventListener("input", (e) => desenhar(e.target.value));
  }

  /* Busca */
  let buscaTermo = "";
  function telaBusca() {
    const termo = buscaTermo, q = semAcento(termo.trim());
    let html = `<h2>Busca</h2>`;
    if (q.length < 2) { tela(html + `<p class="muted">Digite pelo menos 2 letras na caixa de busca.</p>`); return; }
    const res = [];
    for (const c of CAPS) {
      if (c.texto === undefined) c.texto = semAcento(c.md);
      const pos = c.texto.indexOf(q), noTitulo = semAcento(c.titulo).includes(q);
      if (pos < 0 && !noTitulo) continue;
      let n = 0, p = pos; while (p >= 0 && n < 99) { n++; p = c.texto.indexOf(q, p + q.length); }
      res.push({ c, n: n + (noTitulo ? 20 : 0) });
    }
    res.sort((a, b) => b.n - a.n);
    const gl = GLOSSARIO.filter((g) => semAcento(g.termo + " " + g.traducao).includes(q));
    html += `<p class="muted">${res.length} capítulo(s) e ${gl.length} termo(s) do glossário com “${esc(termo)}”.</p>`;
    if (gl.length) html += `<div class="card">${gl.slice(0, 6).map((g) => `<div class="termo-g"><b>${renderInline(g.termo)}</b>: ${renderInline(g.definicao)}</div>`).join("")}</div>`;
    html += `<div class="card">`;
    for (const r of res.slice(0, 40)) {
      const md = r.c.md.replace(/[#>*`|_[\]]/g, " ").replace(/\s+/g, " ");
      const p = semAcento(md).indexOf(q);
      let trecho = p >= 0 ? md.slice(Math.max(0, p - 70), p + q.length + 110) : md.slice(0, 160);
      trecho = esc(trecho).replace(new RegExp("(" + escRegex(esc(termo.trim())) + ")", "ig"), "<mark>$1</mark>");
      const lib = liberado(ITEM_CAP[r.c.id]);
      html += `<a class="resultado" href="#cap-${rotaDe(r.c.id)}"><div class="titulo">${lib ? "" : IC.cadeado} ${r.c.id} ${esc(r.c.titulo)}</div><div class="trecho">…${trecho}…</div></a>`;
    }
    html += `</div>`;
    tela(html);
  }
  function escRegex(t) { return t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }

  /* Tema: sistema, claro ou escuro (a escolha fica neste aparelho) */
  const TEMAS = { sistema: "Sistema", claro: "Claro", escuro: "Escuro" };
  const IC_TEMA = {
    sistema: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M12 4a8 8 0 0 1 0 16z" fill="currentColor"/></svg>',
    claro: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M12 2.5v2.5M12 19v2.5M2.5 12H5M19 12h2.5M5.3 5.3l1.8 1.8M16.9 16.9l1.8 1.8M5.3 18.7l1.8-1.8M16.9 7.1l1.8-1.8" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>',
    escuro: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19.5 14.5A8 8 0 0 1 9.5 4.5a8 8 0 1 0 10 10z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>',
  };
  function temaPref() {
    if (window.__temaEscolhido !== undefined) return window.__temaEscolhido || "sistema";
    try { return localStorage.getItem("curso-ia-tema") || "sistema"; } catch (e) { return "sistema"; }
  }
  function definirTema(t) {
    window.__temaEscolhido = t === "sistema" ? null : t;
    try { if (t === "sistema") localStorage.removeItem("curso-ia-tema"); else localStorage.setItem("curso-ia-tema", t); } catch (e) { /* fica só nesta visita */ }
    if (window.__aplicarTema) window.__aplicarTema();
    desenharBotaoTema();
    for (const b of $$(".temas button")) b.setAttribute("aria-pressed", String(b.dataset.tema === t));
  }
  function desenharBotaoTema() {
    const b = $("#tema-btn"), t = temaPref();
    if (!b) return;
    b.innerHTML = IC_TEMA[t];
    b.setAttribute("aria-label", "Tema: " + TEMAS[t] + ". Toque para trocar");
    b.title = "Tema: " + TEMAS[t];
  }

  /* Código de progresso: leva o avanço de um aparelho para outro */
  const b64 = {
    de(bytes) { let s = ""; for (let i = 0; i < bytes.length; i += 0x8000) s += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000)); return btoa(s); },
    para(t) { const s = atob(t), u = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) u[i] = s.charCodeAt(i); return u; },
  };
  async function passar(bytes, Classe) {
    return new Uint8Array(await new Response(new Blob([bytes]).stream().pipeThrough(new Classe("gzip"))).arrayBuffer());
  }
  async function gerarCodigo() {
    const bytes = new TextEncoder().encode(JSON.stringify(estado));
    if (typeof CompressionStream === "function") {
      try { return "CIA2:" + b64.de(await passar(bytes, CompressionStream)); } catch (e) { /* vai sem compactar */ }
    }
    return "CIA1:" + b64.de(bytes);
  }
  async function lerCodigo(texto) {
    const m = String(texto).replace(/\s+/g, "").match(/^CIA([12]):([A-Za-z0-9+/]+=*)$/);
    if (!m) throw new Error("formato");
    let bytes = b64.para(m[2]);
    if (m[1] === "2") bytes = await passar(bytes, DecompressionStream);
    const o = JSON.parse(new TextDecoder().decode(bytes));
    if (!ehObj(o)) throw new Error("formato");
    return normal(o);
  }
  function copiarTexto(texto) {
    return new Promise((ok) => {
      if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(texto).then(() => ok(true), () => ok(copiarVelho(texto)));
      else ok(copiarVelho(texto));
    });
  }
  const ehInstalado = () => (window.matchMedia && matchMedia("(display-mode: standalone)").matches) || navigator.standalone === true;
  const ehIphone = () => /iphone|ipad|ipod/i.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
  window.addEventListener("beforeinstallprompt", () => { if (rotaAtual === "ajustes") setTimeout(telaAjustes, 0); });
  window.addEventListener("appinstalled", () => { window.__pedidoInstalar = null; if (rotaAtual === "ajustes") telaAjustes(); });

  /* Ajustes */
  let avisoAjustes = "";
  function telaAjustes() {
    const nCaps = CAPS.filter(capFeito).length, nProvas = PROVAS.filter((p) => feito(ITEM_PROVA[p.id])).length;
    const t = temaPref(), app = window.__ehApp === true;
    let instalar = "";
    if (app && !ehInstalado()) {
      instalar = window.__pedidoInstalar
        ? `<div class="card"><h3>Instalar como app</h3><p class="muted">Fica com ícone na tela inicial, abre em tela cheia e funciona sem internet.</p><div class="acoes"><button class="btn primario" id="instalar" type="button">Instalar</button></div></div>`
        : `<div class="card"><h3>Instalar como app</h3><p class="muted">${ehIphone() ? "No Safari, toque em <b>Compartilhar</b> e depois em <b>Adicionar à Tela de Início</b>." : "No Chrome, toque no menu <b>⋮</b> e depois em <b>Instalar app</b> (ou <b>Adicionar à tela inicial</b>)."}</p></div>`;
    }
    const aviso = avisoAjustes; avisoAjustes = "";
    const el = tela(migalhas(["Ajustes", ""]) + `<h2>Ajustes</h2>${instalar}
      <div class="card"><h3>Tema</h3><div class="temas" role="group" aria-label="Tema">${Object.entries(TEMAS).map(([k, v]) => `<button type="button" data-tema="${k}" aria-pressed="${k === t}">${v}</button>`).join("")}</div></div>
      <div class="card"><h3>Modo livre</h3><p class="muted">Abre tudo para consulta. O progresso continua contando.</p>
        <button class="interruptor" id="livre" type="button" role="switch" aria-checked="${estado.livre}"><span></span>${estado.livre ? "Modo livre ligado" : "Modo livre desligado"}</button></div>
      <div class="card"><h3>Seu progresso</h3><p>${nCaps} de ${CAPS.length} capítulos concluídos · ${nProvas} de ${PROVAS.length} provas aprovadas.</p><p class="muted small salvo-txt">${STATUS[nuvem.status]}</p></div>
      <div class="card"><h3>Levar o progresso</h3><p class="muted">${app ? "No app, o progresso fica neste aparelho." : "Para juntar com o app do celular ou outro navegador."} Copie o código aqui e cole no outro aparelho. O que foi feito nos dois se soma.</p>
        <div class="acoes"><button class="btn primario" id="cod-copiar" type="button">Copiar meu código</button></div>
        <textarea id="cod-colar" class="campo" rows="3" placeholder="Cole aqui o código do outro aparelho" spellcheck="false" autocomplete="off" autocapitalize="off" aria-label="Código do outro aparelho"></textarea>
        <div class="acoes"><button class="btn" id="cod-juntar" type="button">Juntar ao meu progresso</button></div>
        <p class="muted small" id="cod-msg" role="status">${esc(aviso)}</p></div>
      ${app ? "" : `<div class="card"><h3>No celular</h3><p class="muted">Abra o mesmo link, com a mesma conta. O código roda no computador; no celular, leia, faça quizzes e revise.</p></div>`}`);
    for (const b of $$(".temas button", el)) b.addEventListener("click", () => definirTema(b.dataset.tema));
    $("#livre", el).addEventListener("click", () => {
      estado.livre = !estado.livre; estado.livreT = Date.now(); salvar();
      montarSidebar(); atualizarAtalhos(); telaAjustes();
    });
    const bi = $("#instalar", el);
    if (bi) bi.addEventListener("click", async () => {
      const pedido = window.__pedidoInstalar; if (!pedido) return;
      window.__pedidoInstalar = null;
      try { pedido.prompt(); await pedido.userChoice; } catch (e) { /* fica como está */ }
      telaAjustes();
    });
    // O código fica pronto antes do toque, porque alguns celulares só deixam copiar logo depois dele.
    let codigo = null; const pronto = gerarCodigo().then((c) => (codigo = c));
    const msg = $("#cod-msg", el), campo = $("#cod-colar", el), bc = $("#cod-copiar", el);
    bc.addEventListener("click", async () => {
      const c = codigo || (await pronto);
      if (await copiarTexto(c)) { msg.textContent = "Código copiado. Agora cole no outro aparelho, nesta mesma tela."; return; }
      campo.value = c; campo.focus(); campo.select();
      msg.textContent = "Não deu para copiar sozinho: o código está no campo acima. Selecione tudo e copie.";
    });
    $("#cod-juntar", el).addEventListener("click", async () => {
      const texto = campo.value.trim();
      if (!texto) { msg.textContent = "Cole primeiro o código do outro aparelho."; campo.focus(); return; }
      let outro;
      try { outro = await lerCodigo(texto); } catch (e) { msg.textContent = "Esse código não está completo. Copie de novo no outro aparelho e cole aqui."; return; }
      const antes = canon(estado);
      estado = juntar(estado, outro);
      if (canon(estado) === antes) { msg.textContent = "Nada novo: este aparelho já tinha tudo desse código."; campo.value = ""; return; }
      salvar();
      avisoAjustes = `Progresso juntado: ${CAPS.filter(capFeito).length} de ${CAPS.length} capítulos concluídos.`;
      aoMudarProgresso();
      if (rotaAtual !== "ajustes") telaAjustes();
    });
  }

  /* ---------- Rotas (só #nome simples, sem barras) ---------- */
  function rotear() {
    pararRelogio();
    document.body.classList.remove("menu-aberto");
    let h = location.hash.replace(/^#/, "");
    try { h = decodeURIComponent(h); } catch (e) { /* fica */ }
    // Endereços antigos do site (#/cap/7.3) continuam funcionando
    const velho = h.match(/^\/(cap|quiz|prova)\/(.+)$/);
    if (velho) { location.replace("#" + velho[1] + "-" + (velho[1] === "prova" ? velho[2] : rotaDe(velho[2]))); return; }
    if (h.startsWith("/")) h = { "/glossario": "glossario", "/flashcards": "revisar", "/provas": "provas" }[h] || "";
    rotaAtual = h;
    let m;
    if (!h || h === "trilha" || h === "inicio") telaInicio();
    else if (h === "aulas") telaAulas();
    else if ((m = h.match(/^bloco-([a-f])$/))) telaBloco(m[1].toUpperCase());
    else if ((m = h.match(/^modulo-(\d+)$/))) telaModulo(+m[1]);
    else if ((m = h.match(/^cap-(\d+)-(\d+)$/))) telaCapitulo(m[1] + "." + m[2]);
    else if ((m = h.match(/^quiz-(\d+)-(\d+)$/))) telaQuiz(m[1] + "." + m[2]);
    else if (h === "provas") telaProvas();
    else if ((m = h.match(/^prova-([a-z0-9-]+)$/))) telaProva(m[1]);
    else if ((m = h.match(/^objetiva-([a-z0-9-]+)$/))) telaObjetiva(m[1]);
    else if ((m = h.match(/^gabarito-([a-z0-9-]+)$/))) telaGabarito(m[1]);
    else if (h === "projetos") telaProjetos();
    else if ((m = h.match(/^projeto-([a-z0-9]+)$/))) telaProjeto(m[1]);
    else if ((m = h.match(/^solucoes-m(\d+)$/))) telaSolucoes(+m[1]);
    else if ((m = h.match(/^pasta-(\d+)$/))) telaPasta(+m[1]);
    else if ((m = h.match(/^arquivo-(\d+)$/))) telaArquivo(+m[1]);
    else if (h === "glossario") telaGlossario();
    else if (h === "revisar") telaFlashcards();
    else if (h === "busca") { telaBusca(); $("#busca").value = buscaTermo; }
    else if (h === "ajustes") telaAjustes();
    else telaTrilha();
    marcarSidebar(h || "inicio");
    const c = (m = h.match(/^cap-(\d+)-(\d+)$/)) && CAP[m[1] + "." + m[2]];
    document.title = c ? `${c.id} ${c.titulo} · Trilha AI` : "Trilha AI";
  }

  /* ---------- Início ---------- */
  function iniciar(dados) {
    restaurar = dados && typeof dados === "object" ? dados : {};
    montarSidebar();
    atualizarAtalhos();
    mostrarStatus(nuvem.status);
    desenharBotaoTema();
    $("#tema-btn").addEventListener("click", () => { const ordem = ["sistema", "claro", "escuro"]; definirTema(ordem[(ordem.indexOf(temaPref()) + 1) % 3]); });
    let espera = null;
    $("#busca").addEventListener("input", (e) => {
      clearTimeout(espera);
      const v = e.target.value;
      espera = setTimeout(() => {
        if (v.trim().length < 2) return;
        buscaTermo = v;
        if (location.hash === "#busca") telaBusca(); else location.hash = "busca";
      }, 300);
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "/" && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)) { e.preventDefault(); $("#busca").focus(); }
    });
    window.addEventListener("hashchange", rotear);
    rotear();
    ligarNuvem();
    obterBaixador();
  }
  const hot = window.claude && window.claude.hot;
  if (hot && typeof hot.snapshot === "function") hot.snapshot(() => vivo);
  if (hot && typeof hot.ready === "function") hot.ready(iniciar);
  else iniciar((hot && hot.data) || {});
})();
