/* Guarda o hub no celular para abrir sem internet. Gerado pelo build.py: a versão muda a cada build. */
const VERSAO = "curso-ia-f20f8178d4ad";
const ARQUIVOS = ["./", "./index.html", "./manifest.webmanifest", "./app/icone-192.png", "./app/icone-512.png", "./app/icone-maskable-512.png", "./app/apple-touch-icon.png"];
self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(VERSAO).then((c) => c.addAll(ARQUIVOS)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== VERSAO).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", (e) => {
  const r = e.request;
  if (r.method !== "GET" || new URL(r.url).origin !== self.location.origin) return;
  e.respondWith(caches.match(r, { ignoreSearch: true }).then((salvo) => {
    const rede = fetch(r).then((resp) => {
      if (resp.ok) { const copia = resp.clone(); caches.open(VERSAO).then((c) => c.put(r, copia)); }
      return resp;
    }).catch(() => salvo);
    return salvo || rede;
  }));
});
