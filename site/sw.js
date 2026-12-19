/* Guarda o hub no celular para abrir sem internet. Gerado pelo build.py: a versão muda a cada build. */
const VERSAO = "curso-ia-45f3a61f10c7";
const ARQUIVOS = ["./", "./index.html", "./app/icone-192.png", "./app/icone-512.png", "./app/icone-maskable-512.png", "./app/apple-touch-icon.png"];
self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(VERSAO).then((c) => c.addAll(ARQUIVOS)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== VERSAO).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", (e) => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== "GET" || u.origin !== self.location.origin) return;
  // Áudio e vídeo vão direto para a rede: não enchem o celular e o avanço/retrocesso do player continua funcionando.
  if (r.headers.has("range") || r.destination === "audio" || r.destination === "video" || u.pathname.includes("/audio/")) return;
  // O manifesto vem sempre da rede, para o Android ver logo a cor e o ícone novos.
  if (u.pathname.endsWith(".webmanifest")) return;
  e.respondWith(caches.match(r, { ignoreSearch: true }).then((salvo) => {
    const rede = fetch(r).then((resp) => {
      if (resp.ok) { const copia = resp.clone(); caches.open(VERSAO).then((c) => c.put(r, copia)); }
      return resp;
    }).catch(() => salvo);
    return salvo || rede;
  }));
});
