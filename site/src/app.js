/* Curso de IA: app de estudo. Sem servidor: todos os dados vêm embutidos pelo build.py. */
(function () {
  "use strict";

  const DADOS = JSON.parse(document.getElementById("dados").textContent);
  const BLOCOS = {
    A: "Fundação", B: "Entendendo a IA", C: "Agentes", D: "Fundamentos técnicos", E: "Avançado",
  };
  const CHAVE = "curso-ia-v1";
  const $ = (s, el) => (el || document).querySelector(s);
  const $$ = (s, el) => Array.from((el || document).querySelectorAll(s));
  const esc = (t) => String(t).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const semAcento = (t) => t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();

  /* ---------- Estado salvo no navegador ---------- */
  function carregar() {
    try { return Object.assign({ lidos: {}, quizzes: {}, flash: {}, provas: [], tema: null }, JSON.parse(localStorage.getItem(CHAVE) || "{}")); }
    catch (e) { return { lidos: {}, quizzes: {}, flash: {}, provas: [], tema: null }; }
  }
  let estado = carregar();
  function salvar() { try { localStorage.setItem(CHAVE, JSON.stringify(estado)); } catch (e) { /* modo privado */ } }

  /* ---------- Tema ---------- */
  function aplicarTema() {
    const escuro = estado.tema ? estado.tema === "escuro" : window.matchMedia("(prefers-color-scheme: dark)").matches;
    document.documentElement.dataset.theme = escuro ? "dark" : "light";
    $("#tema-btn").textContent = escuro ? "☀" : "☾";
  }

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
        mod = { num: m ? +m[1] : modulos.length, titulo: m ? m[2] : titulo, bruto: titulo, bloco: "A", intro: [], caps: [] };
        modulos.push(mod); cap = null; continue;
      }
      if (!cerca && /^## /.test(l) && mod) {
        const titulo = l.slice(3).trim();
        const m = titulo.match(/^(\d+\.\d+)\s+(.*)$/);
        cap = { id: m ? m[1] : titulo, titulo: m ? m[2] : titulo, bruto: titulo, mod, linhas: [] };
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
      for (const c of m.caps) { c.md = c.linhas.join("\n"); delete c.linhas; c.texto = semAcento(c.md); }
    }
    return { modulos, intro: intro.join("\n").trim() };
  }
  const APOSTILA = dividirApostila(DADOS.apostila);
  const CAPS = APOSTILA.modulos.flatMap((m) => m.caps);
  const CAP = Object.fromEntries(CAPS.map((c) => [c.id, c]));
  const POR_SLUG = Object.fromEntries(CAPS.map((c) => [c.slug, c]));
  const QUIZ = {};
  for (const q of DADOS.quizzes) for (const [id, lista] of Object.entries(q.capitulos || {})) QUIZ[id] = lista;
  const GLOSSARIO = DADOS.glossario;

  /* ---------- Markdown, alertas, matemática ---------- */
  marked.setOptions({ gfm: true, breaks: false });
  function katexSeguro(tex, display) {
    try { return katex.renderToString(tex, { displayMode: display, throwOnError: false, output: "html" }); }
    catch (e) { return "<code>" + esc(tex) + "</code>"; }
  }
  function renderMd(md) {
    const formulas = [];
    // $$...$$ em linhas próprias (fora de blocos de código)
    const partes = md.split(/(^```[\s\S]*?^```)/m);
    for (let i = 0; i < partes.length; i += 2) {
      partes[i] = partes[i].replace(/^\$\$\s*\n([\s\S]+?)\n\s*\$\$\s*$/gm, (_, tex) => {
        formulas.push(tex);
        return "\n<div class=\"formula\" data-f=\"" + (formulas.length - 1) + "\"></div>\n";
      });
    }
    let html = marked.parse(partes.join(""));
    html = html.replace(/<div class="formula" data-f="(\d+)"><\/div>/g, (_, i) => katexSeguro(formulas[+i], true));
    // $`...`$ (estilo GitHub) vira matemática no meio da frase
    html = html.replace(/\$<code>([^<]*)<\/code>\$/g, (_, tex) => katexSeguro(desfazerEsc(tex), false));
    return html;
  }
  function desfazerEsc(t) {
    const d = document.createElement("textarea"); d.innerHTML = t; return d.value;
  }
  const ROTULOS = { note: "Nota", tip: "Dica", warning: "Atenção", caution: "Cuidado", important: "Importante" };
  function enfeitar(el) {
    // Alertas do GitHub: > [!NOTE]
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
    // Código: rótulo da linguagem e botão copiar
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
    // Tabelas roláveis no celular
    for (const t of $$("table", el)) {
      if (t.parentElement.classList.contains("tabela")) continue;
      const w = document.createElement("div"); w.className = "tabela"; t.replaceWith(w); w.appendChild(t);
    }
    // Links: apostila vira navegação interna; arquivos do repositório abrem no lugar certo
    for (const a of $$("a[href]", el)) {
      const href = a.getAttribute("href");
      if (/^https?:/i.test(href)) { a.target = "_blank"; a.rel = "noopener"; continue; }
      const m = href.match(/^(?:\.\.\/)*(?:APOSTILA\.md)?#(.+)$/);
      if (m) {
        const c = POR_SLUG[decodeURIComponent(m[1])];
        if (c) a.setAttribute("href", "#/cap/" + c.id);
        else a.setAttribute("href", "#/");
        continue;
      }
      if (!href.startsWith("#")) a.setAttribute("href", linkRepo(href.replace(/^(\.\.\/)+/, "")));
    }
    // Títulos internos com âncora
    for (const h of $$("h3, h4", el)) h.id = "s-" + slugGitHub(h.textContent);
  }
  function secaoDe(el) {
    let n = el.previousElementSibling;
    while (n && n.tagName !== "H3") n = n.previousElementSibling;
    return n ? n.textContent.trim() : "";
  }
  function linkRepo(caminho) {
    if (location.protocol === "file:") return "../" + caminho;
    return (DADOS.repo || "").replace(/\/$/, "") + "/blob/main/" + caminho;
  }
  function copiar(texto, botao) {
    const fim = () => { botao.textContent = "copiado"; botao.classList.add("ok"); setTimeout(() => { botao.textContent = "copiar"; botao.classList.remove("ok"); }, 1500); };
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(texto).then(fim, () => copiarVelho(texto, fim));
    else copiarVelho(texto, fim);
  }
  function copiarVelho(texto, fim) {
    const t = document.createElement("textarea"); t.value = texto; t.style.position = "fixed"; t.style.opacity = "0";
    document.body.appendChild(t); t.select(); try { document.execCommand("copy"); } catch (e) { /* nada */ } t.remove(); fim();
  }

  /* ---------- Barra lateral ---------- */
  function pctModulo(m) {
    if (!m.caps.length) return 0;
    return Math.round((100 * m.caps.filter((c) => estado.lidos[c.id]).length) / m.caps.length);
  }
  function montarSidebar() {
    const nav = $("#nav-modulos");
    let html = "", blocoAtual = null;
    for (const m of APOSTILA.modulos) {
      if (m.bloco !== blocoAtual) { blocoAtual = m.bloco; html += `<div class="bloco-titulo">Bloco ${m.bloco}. ${esc(BLOCOS[m.bloco] || "")}</div>`; }
      html += `<div class="mod" data-mod="${m.num}"><button class="mod-btn" type="button"><span>${m.num}. ${esc(m.titulo)}</span><span class="mod-pct">${pctModulo(m)}%</span><span class="seta">›</span></button><div class="caps">`;
      for (const c of m.caps) html += `<a href="#/cap/${c.id}" data-cap="${c.id}" class="${estado.lidos[c.id] ? "lido" : ""}"><span class="num">${c.id}</span><span>${esc(c.titulo)}</span></a>`;
      html += "</div></div>";
    }
    nav.innerHTML = html;
    for (const b of $$(".mod-btn", nav)) b.addEventListener("click", () => b.parentElement.classList.toggle("aberto"));
  }
  function marcarSidebar(rota) {
    for (const a of $$(".nav-main a, .caps a")) a.classList.toggle("ativo", a.getAttribute("href") === "#" + rota);
    const capAtivo = $(".caps a.ativo");
    if (capAtivo) {
      const mod = capAtivo.closest(".mod"); mod.classList.add("aberto");
      if (!esta_visivel(capAtivo)) capAtivo.scrollIntoView({ block: "center" });
    }
  }
  function esta_visivel(el) {
    const r = el.getBoundingClientRect(); return r.top > 60 && r.bottom < window.innerHeight - 20;
  }

  /* ---------- Telas ---------- */
  const conteudo = () => $("#conteudo");
  function tela(html) { const c = conteudo(); c.innerHTML = html; window.scrollTo(0, 0); return c; }

  function telaInicio() {
    const total = CAPS.length, lidos = CAPS.filter((c) => estado.lidos[c.id]).length;
    const proximo = CAPS.find((c) => !estado.lidos[c.id]);
    let html = `<h1>Curso de IA</h1><p class="muted">Do zero ao avançado. ${total} capítulos publicados até agora.</p>`;
    html += `<div class="card"><div style="display:flex;justify-content:space-between;align-items:baseline"><b>Seu progresso</b><span class="muted small">${lidos} de ${total} capítulos</span></div><div class="barra" style="margin-top:10px"><i style="width:${total ? (100 * lidos) / total : 0}%"></i></div>`;
    if (proximo) html += `<div class="acoes"><a class="btn primario" href="#/cap/${proximo.id}">${lidos ? "Continuar" : "Começar"}: ${proximo.id} ${esc(proximo.titulo)}</a></div>`;
    html += `</div>`;
    if (APOSTILA.intro) html += `<div class="md">${renderMd(APOSTILA.intro)}</div>`;
    html += `<h3>Módulos</h3><div class="grid">`;
    for (const m of APOSTILA.modulos) {
      const q = m.caps.map((c) => estado.quizzes[c.id]).filter(Boolean);
      const media = q.length ? Math.round(q.reduce((s, x) => s + x.melhor, 0) / q.length) : null;
      html += `<a class="card" href="#/cap/${m.caps[0] ? m.caps[0].id : ""}" style="color:inherit;text-decoration:none"><div class="muted small">Bloco ${m.bloco} · Módulo ${m.num}</div><div style="font-weight:600;font-size:17px;margin:4px 0 12px">${esc(m.titulo)}</div><div class="barra"><i style="width:${pctModulo(m)}%"></i></div><div class="muted small" style="margin-top:8px">${m.caps.length} capítulos · ${pctModulo(m)}% lido${media !== null ? ` · quiz ${media}%` : ""}</div></a>`;
    }
    html += `</div>`;
    html += `<h3>Seu progresso fica neste navegador</h3><p class="muted small">Para levar o progresso para outro computador ou navegador, exporte um arquivo e importe lá.</p><div class="acoes"><button class="btn" id="exportar" type="button">Exportar progresso</button><label class="btn" style="cursor:pointer">Importar progresso<input type="file" id="importar" accept="application/json" hidden></label></div>`;
    const c = tela(html);
    enfeitar(c);
    $("#exportar").addEventListener("click", exportar);
    $("#importar").addEventListener("change", importar);
  }

  function telaCapitulo(id) {
    const c = CAP[id];
    if (!c) return telaInicio();
    const i = CAPS.indexOf(c), ant = CAPS[i - 1], prox = CAPS[i + 1];
    const temQuiz = (QUIZ[id] || []).length;
    let html = `<div class="cap-meta">Módulo ${c.mod.num}. ${esc(c.mod.titulo)}</div><h2>${esc(c.id)} ${esc(c.titulo)}</h2>`;
    if (c === c.mod.caps[0] && c.mod.intro) html += renderMd(c.mod.intro);
    html += renderMd(c.md);
    const lido = !!estado.lidos[id], q = estado.quizzes[id];
    html += `<div class="fim-cap"><div class="muted">${lido ? "Capítulo marcado como lido." : "Terminou de estudar? Marque como lido e faça o quiz."}${q ? ` Melhor nota no quiz: <b>${q.melhor}%</b>.` : ""}</div>`;
    html += `<button class="btn ${lido ? "" : "primario"}" id="marcar" type="button">${lido ? "Desmarcar" : "Marcar como lido"}</button>`;
    if (temQuiz) html += `<a class="btn" href="#/quiz/${id}">Fazer o quiz (${temQuiz})</a>`;
    html += `</div><div class="nav-cap">`;
    html += ant ? `<a href="#/cap/${ant.id}"><small>Anterior</small>${ant.id} ${esc(ant.titulo)}</a>` : "<span></span>";
    html += prox ? `<a class="prox" href="#/cap/${prox.id}"><small>Próximo</small>${prox.id} ${esc(prox.titulo)}</a>` : "<span></span>";
    html += `</div>`;
    const el = tela(html);
    enfeitar(el);
    $("#marcar").addEventListener("click", () => {
      if (estado.lidos[id]) delete estado.lidos[id]; else estado.lidos[id] = new Date().toISOString();
      salvar(); montarSidebar(); telaCapitulo(id); marcarSidebar("/cap/" + id);
    });
  }

  /* Quiz de um capítulo */
  function telaQuiz(id) {
    const perguntas = QUIZ[id] || [], c = CAP[id];
    if (!perguntas.length) return tela(`<h2>Quiz</h2><p class="muted">Este capítulo ainda não tem quiz.</p>`);
    let i = 0, acertos = 0;
    const desenhar = () => {
      if (i >= perguntas.length) {
        const pct = Math.round((100 * acertos) / perguntas.length);
        const ant = estado.quizzes[id];
        estado.quizzes[id] = { melhor: Math.max(pct, ant ? ant.melhor : 0), ultima: pct, data: new Date().toISOString() };
        salvar();
        tela(`<div class="cap-meta">Quiz do capítulo ${esc(id)}</div><h2>${pct >= 70 ? "Mandou bem" : "Vale revisar"}: ${acertos} de ${perguntas.length}</h2>
          <div class="card"><div class="barra"><i style="width:${pct}%"></i></div><p class="muted">${pct}% de acerto. ${pct >= 70 ? "Pode seguir para o próximo capítulo." : "Releia as seções ligadas às perguntas que errou e tente de novo."}</p>
          <div class="acoes"><a class="btn" href="#/cap/${id}">Voltar ao capítulo</a><button class="btn primario" id="refazer" type="button">Refazer o quiz</button></div></div>`);
        $("#refazer").addEventListener("click", () => telaQuiz(id));
        return;
      }
      const p = perguntas[i];
      const el = tela(`<div class="cap-meta">Quiz do capítulo ${esc(id)}${c ? " · " + esc(c.titulo) : ""}</div>
        <div class="progresso-quiz"><span>${i + 1} de ${perguntas.length}</span><div class="barra"><i style="width:${(100 * i) / perguntas.length}%"></i></div></div>
        <div class="card"><div class="md enunciado">${renderMd(p.pergunta)}</div><div class="opcoes">${p.opcoes.map((o, k) => `<button class="opcao" data-k="${k}" type="button"><span class="letra">${"ABCDEFG"[k]}</span><span>${renderInline(o)}</span></button>`).join("")}</div><div id="fb"></div></div>`);
      enfeitar(el);
      for (const b of $$(".opcao", el)) b.addEventListener("click", () => {
        const k = +b.dataset.k, certo = k === p.correta;
        if (certo) acertos++;
        for (const o of $$(".opcao", el)) { o.disabled = true; if (+o.dataset.k === p.correta) o.classList.add("certa"); }
        if (!certo) b.classList.add("errada");
        $("#fb").innerHTML = `<div class="explicacao"><b>${certo ? "Certo." : "Não foi dessa vez."}</b> ${renderInline(p.explicacao || "")}</div><div class="acoes"><button class="btn primario" id="seguir" type="button">${i + 1 < perguntas.length ? "Próxima" : "Ver resultado"}</button></div>`;
        $("#seguir").addEventListener("click", () => { i++; desenhar(); });
        $("#seguir").focus();
      });
    };
    desenhar();
  }
  function renderInline(t) {
    let html = marked.parseInline(String(t));
    return html.replace(/\$<code>([^<]*)<\/code>\$/g, (_, tex) => katexSeguro(desfazerEsc(tex), false));
  }

  /* Flashcards com repetição espaçada simples (caixas de Leitner) */
  const INTERVALOS = [0, 1, 3, 7, 16, 35]; // dias por caixa
  function telaFlashcards() {
    const hoje = Date.now();
    const devidos = GLOSSARIO.filter((g) => {
      const f = estado.flash[g.termo];
      return !f || f.proxima <= hoje;
    });
    const porCaixa = [0, 0, 0, 0, 0, 0];
    for (const g of GLOSSARIO) porCaixa[(estado.flash[g.termo] || { caixa: 0 }).caixa]++;
    let fila = embaralhar(devidos.slice()).slice(0, 20), virado = false;
    const desenhar = () => {
      if (!fila.length) {
        tela(`<h2>Flashcards</h2><div class="card"><p><b>Nada para revisar agora.</b> Volte amanhã: os cartões que você acertou reaparecem em intervalos cada vez maiores (1, 3, 7, 16 e 35 dias).</p>${resumoCaixas(porCaixa)}<div class="acoes"><button class="btn" id="todos" type="button">Revisar 20 cartões mesmo assim</button></div></div>`);
        $("#todos").addEventListener("click", () => { fila = embaralhar(GLOSSARIO.slice()).slice(0, 20); desenhar(); });
        return;
      }
      const g = fila[0];
      const el = tela(`<h2>Flashcards</h2><p class="muted small">${fila.length} cartão(ões) nesta rodada. Clique no cartão para ver a resposta.</p>
        <div class="card flash" id="cartao">${virado
          ? `<div><div class="muted small">${esc(g.termo)}${g.traducao ? " · " + esc(g.traducao) : ""}</div><div class="def" style="margin-top:10px">${renderInline(g.definicao)}</div>${g.capitulo && CAP[g.capitulo] ? `<div class="small" style="margin-top:14px"><a href="#/cap/${g.capitulo}">Capítulo ${g.capitulo}</a></div>` : ""}</div>`
          : `<div><div class="termo">${renderInline(g.termo)}</div><div class="muted small" style="margin-top:10px">O que é?</div></div>`}</div>
        <div class="acoes" style="justify-content:center">${virado ? `<button class="btn ruim" id="nao" type="button">Não sabia</button><button class="btn bom" id="sim" type="button">Sabia</button>` : `<button class="btn primario" id="virar" type="button">Mostrar resposta</button>`}</div>${resumoCaixas(porCaixa)}`);
      const virar = () => { virado = true; desenhar(); };
      $("#cartao").addEventListener("click", () => { if (!virado) virar(); });
      if (!virado) $("#virar").addEventListener("click", virar);
      else {
        const responder = (sabia) => {
          const f = estado.flash[g.termo] || { caixa: 0 };
          porCaixa[f.caixa]--;
          f.caixa = sabia ? Math.min(f.caixa + 1, 5) : 0;
          porCaixa[f.caixa]++;
          f.proxima = Date.now() + INTERVALOS[f.caixa] * 864e5;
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
    return `<div class="caixas" style="margin-top:18px">${c.map((n, i) => `<span class="pill">${nomes[i]}: ${n}</span>`).join("")}</div>`;
  }
  function embaralhar(a) { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }

  /* Modo prova */
  let relogio = null;
  function telaProvas() {
    pararRelogio();
    const provas = DADOS.provas;
    let html = `<h2>Modo prova</h2><p class="muted">A parte objetiva de cada prova roda aqui, com cronômetro. As partes discursiva e prática estão em <code>provas/</code> e são corrigidas pelo subagente <b>corretor</b> no Claude Code. Aprovação: 70% no total.</p>`;
    if (!provas.length) html += `<div class="card muted">Nenhuma prova publicada ainda.</div>`;
    for (const p of provas) {
      const hist = estado.provas.filter((r) => r.id === p.id);
      const melhor = hist.length ? Math.max(...hist.map((r) => r.pct)) : null;
      html += `<div class="card"><div style="display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap"><b>${esc(p.titulo)}</b>${melhor !== null ? `<span class="pill ${melhor >= 70 ? "bom" : "ruim"}">melhor: ${melhor}%</span>` : ""}</div><p class="muted small">${p.questoes.length} questões objetivas · ${p.minutos} minutos${p.descricao ? " · " + esc(p.descricao) : ""}</p><div class="acoes"><a class="btn primario" href="#/prova/${p.id}">Começar</a></div></div>`;
    }
    tela(html);
  }
  function pararRelogio() { if (relogio) { clearInterval(relogio); relogio = null; } }
  function telaProva(id) {
    pararRelogio();
    const p = DADOS.provas.find((x) => x.id === id);
    if (!p) return telaProvas();
    const respostas = {};
    const fim = Date.now() + p.minutos * 60e3;
    let html = `<div class="topo-prova" style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap"><div><div class="cap-meta">Modo prova</div><h2 style="margin:0">${esc(p.titulo)}</h2></div><div class="card" style="margin:0;padding:10px 18px"><span class="cronometro" id="cron"></span></div></div><p class="muted small">Sem consulta. As respostas só aparecem quando você entregar.</p>`;
    p.questoes.forEach((q, n) => {
      html += `<div class="card questao" data-q="${esc(q.id)}"><div class="muted small">Questão ${n + 1}${q.capitulo ? " · capítulo " + esc(q.capitulo) : ""}</div><div class="enunciado">${renderMd(q.pergunta)}</div><div class="opcoes">${q.opcoes.map((o, k) => `<button class="opcao" data-k="${k}" type="button"><span class="letra">${"ABCDEFG"[k]}</span><span>${renderInline(o)}</span></button>`).join("")}</div><div class="fb"></div></div>`;
    });
    html += `<div class="acoes"><button class="btn primario" id="entregar" type="button">Entregar prova</button><a class="btn" href="#/provas">Sair sem entregar</a></div>`;
    const el = tela(html);
    enfeitar(el);
    for (const card of $$(".questao", el)) {
      for (const b of $$(".opcao", card)) b.addEventListener("click", () => {
        if (b.disabled) return;
        for (const o of $$(".opcao", card)) o.classList.remove("marcada");
        b.classList.add("marcada"); respostas[card.dataset.q] = +b.dataset.k;
      });
    }
    const tick = () => {
      const r = Math.max(0, fim - Date.now()), m = Math.floor(r / 60e3), s = Math.floor((r % 60e3) / 1e3);
      const cron = $("#cron"); if (!cron) return pararRelogio();
      cron.textContent = `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
      cron.classList.toggle("acabando", r < 5 * 60e3);
      if (r <= 0) entregar(true);
    };
    const entregar = (tempo) => {
      pararRelogio();
      let acertos = 0; const revisar = {};
      for (const q of p.questoes) {
        const card = $(`.questao[data-q="${CSS.escape(q.id)}"]`, el), dada = respostas[q.id];
        const ok = dada === q.correta; if (ok) acertos++; else if (q.capitulo) revisar[q.capitulo] = (revisar[q.capitulo] || 0) + 1;
        for (const o of $$(".opcao", card)) { o.disabled = true; if (+o.dataset.k === q.correta) o.classList.add("certa"); else if (+o.dataset.k === dada) o.classList.add("errada"); }
        $(".fb", card).innerHTML = `<div class="explicacao"><b>${ok ? "Certo." : dada === undefined ? "Em branco." : "Errado."}</b> ${renderInline(q.explicacao || "")}</div>`;
      }
      const pct = Math.round((100 * acertos) / p.questoes.length);
      estado.provas.push({ id: p.id, pct, data: new Date().toISOString() }); salvar();
      const lista = Object.entries(revisar).sort((a, b) => b[1] - a[1]).map(([cap, n]) => `<li><a href="#/cap/${cap}">${esc(cap)} ${CAP[cap] ? esc(CAP[cap].titulo) : ""}</a> (${n} erro${n > 1 ? "s" : ""})</li>`).join("");
      const res = document.createElement("div"); res.className = "card";
      res.innerHTML = `<h3 style="margin-top:0">${tempo ? "Tempo esgotado. " : ""}Parte objetiva: ${acertos} de ${p.questoes.length} (${pct}%)</h3><div class="barra"><i style="width:${pct}%"></i></div><p class="muted">${pct >= 70 ? "Acima dos 70% na parte objetiva." : "Abaixo de 70% na parte objetiva."} A nota final soma as partes discursiva e prática, corrigidas pelo corretor.</p>${lista ? `<b>O que revisar</b><ul>${lista}</ul>` : "<p>Nenhum erro. Excelente.</p>"}<div class="acoes"><a class="btn" href="#/provas">Voltar às provas</a></div>`;
      el.prepend(res); window.scrollTo(0, 0);
      $("#entregar").disabled = true;
    };
    $("#entregar").addEventListener("click", () => {
      const faltam = p.questoes.length - Object.keys(respostas).length;
      if (faltam && !window.confirm(`Ainda há ${faltam} questão(ões) em branco. Entregar mesmo assim?`)) return;
      entregar(false);
    });
    tick(); relogio = setInterval(tick, 1000);
  }

  /* Glossário */
  function telaGlossario() {
    const el = tela(`<h2>Glossário</h2><p class="muted">${GLOSSARIO.length} termos. Cada um aponta para o capítulo onde é explicado.</p><div class="busca-wrap" style="max-width:none;margin:8px 0 18px"><span class="lupa">⌕</span><input id="filtro-g" type="search" placeholder="Filtrar termos" autocomplete="off"></div><div class="card" id="lista-g"></div>`);
    const desenhar = (f) => {
      const q = semAcento(f || "");
      const itens = GLOSSARIO.filter((g) => !q || semAcento(g.termo + " " + g.traducao + " " + g.definicao).includes(q))
        .sort((a, b) => semAcento(a.termo).localeCompare(semAcento(b.termo)));
      $("#lista-g").innerHTML = itens.length ? itens.map((g) => `<div class="termo-g"><b>${renderInline(g.termo)}</b>${g.traducao ? ` <span class="muted">(${renderInline(g.traducao)})</span>` : ""}<div>${renderInline(g.definicao)}</div>${g.capitulo && CAP[g.capitulo] ? `<div class="small"><a href="#/cap/${g.capitulo}">Capítulo ${g.capitulo}. ${esc(CAP[g.capitulo].titulo)}</a></div>` : ""}</div>`).join("") : `<p class="muted">Nenhum termo encontrado.</p>`;
    };
    desenhar("");
    $("#filtro-g").addEventListener("input", (e) => desenhar(e.target.value));
    $("#filtro-g").focus();
  }

  /* Busca */
  function telaBusca(termo) {
    const q = semAcento(termo.trim());
    let html = `<h2>Busca</h2>`;
    if (q.length < 2) { tela(html + `<p class="muted">Digite pelo menos 2 letras.</p>`); return; }
    const res = [];
    for (const c of CAPS) {
      const texto = c.texto, pos = texto.indexOf(q);
      const noTitulo = semAcento(c.titulo).includes(q);
      if (pos < 0 && !noTitulo) continue;
      let n = 0, p = pos; while (p >= 0 && n < 99) { n++; p = texto.indexOf(q, p + q.length); }
      res.push({ c, pos, n: n + (noTitulo ? 20 : 0) });
    }
    res.sort((a, b) => b.n - a.n);
    const gl = GLOSSARIO.filter((g) => semAcento(g.termo + " " + g.traducao).includes(q));
    html += `<p class="muted">${res.length} capítulo(s) e ${gl.length} termo(s) do glossário com “${esc(termo)}”.</p>`;
    if (gl.length) html += `<div class="card">${gl.slice(0, 6).map((g) => `<div class="termo-g"><b>${renderInline(g.termo)}</b>: ${renderInline(g.definicao)}</div>`).join("")}</div>`;
    html += `<div class="card">`;
    for (const r of res.slice(0, 40)) {
      const md = r.c.md.replace(/[#>*`|_\[\]]/g, " ").replace(/\s+/g, " ");
      const base = semAcento(md), p = base.indexOf(q);
      let trecho = p >= 0 ? md.slice(Math.max(0, p - 70), p + q.length + 110) : md.slice(0, 160);
      trecho = esc(trecho).replace(new RegExp("(" + escRegex(esc(termo.trim())) + ")", "ig"), "<mark>$1</mark>");
      html += `<a class="resultado" href="#/cap/${r.c.id}"><div class="titulo">${r.c.id} ${esc(r.c.titulo)}</div><div class="trecho">…${trecho}…</div></a>`;
    }
    html += `</div>`;
    tela(html);
  }
  function escRegex(t) { return t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }

  /* Exportar e importar progresso */
  function exportar() {
    const blob = new Blob([JSON.stringify(estado, null, 2)], { type: "application/json" });
    const a = document.createElement("a"); a.href = URL.createObjectURL(blob);
    a.download = "progresso-curso-ia-" + new Date().toISOString().slice(0, 10) + ".json"; a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  }
  function importar(e) {
    const f = e.target.files[0]; if (!f) return;
    f.text().then((t) => {
      try {
        const novo = JSON.parse(t);
        if (typeof novo !== "object" || !novo.lidos) throw new Error("formato");
        estado = Object.assign(carregar(), novo); salvar(); montarSidebar(); rotear();
      } catch (err) { window.alert("Arquivo inválido: use um arquivo exportado por este site."); }
    });
  }

  /* ---------- Rotas ---------- */
  function rotear() {
    pararRelogio();
    document.body.classList.remove("menu-aberto");
    const rota = decodeURIComponent(location.hash.replace(/^#/, "")) || "/";
    const [, tipo, arg] = rota.split("/");
    if (tipo === "cap") telaCapitulo(arg);
    else if (tipo === "quiz") telaQuiz(arg);
    else if (tipo === "flashcards") telaFlashcards();
    else if (tipo === "provas") telaProvas();
    else if (tipo === "prova") telaProva(arg);
    else if (tipo === "glossario") telaGlossario();
    else if (tipo === "busca") { telaBusca(arg || ""); $("#busca").value = arg || ""; }
    else telaInicio();
    marcarSidebar(rota);
    const titulo = tipo === "cap" && CAP[arg] ? `${arg} ${CAP[arg].titulo} · Curso de IA` : "Curso de IA";
    document.title = titulo;
  }

  /* ---------- Início ---------- */
  aplicarTema();
  montarSidebar();
  $("#tema-btn").addEventListener("click", () => {
    estado.tema = document.documentElement.dataset.theme === "dark" ? "claro" : "escuro"; salvar(); aplicarTema();
  });
  window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", () => { if (!estado.tema) aplicarTema(); });
  $("#menu-btn").addEventListener("click", () => document.body.classList.toggle("menu-aberto"));
  $(".overlay").addEventListener("click", () => document.body.classList.remove("menu-aberto"));
  let espera = null;
  $("#busca").addEventListener("input", (e) => {
    clearTimeout(espera);
    const v = e.target.value;
    espera = setTimeout(() => { if (v.trim().length >= 2) location.hash = "#/busca/" + encodeURIComponent(v); }, 250);
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "/" && document.activeElement.tagName !== "INPUT") { e.preventDefault(); $("#busca").focus(); }
  });
  window.addEventListener("hashchange", rotear);
  rotear();
})();
