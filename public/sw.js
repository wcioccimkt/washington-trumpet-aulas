// Service worker seguro: cache só de arquivos estáticos do próprio site.
// Navegação é network-first (página sempre fresca; cache só como reserva offline).
// Nunca intercepta POST nem chamadas de API.
const CACHE = 'trompete-pwa-v1-20261221';
const PRECACHE = [
  '/',
  '/manifest.webmanifest',
  '/favicon.svg',
  '/icons/icon-192.png',
  '/icons/icon-512.png',
  '/icons/maskable-512.png',
  '/icons/apple-touch-icon.png',
  '/pwa.js',
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE)
      .then((cache) => cache.addAll(PRECACHE))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

function isStaticAsset(url, request) {
  if (url.pathname.startsWith('/_astro/') || url.pathname.startsWith('/icons/')) return true;
  if (['style', 'script', 'image', 'font', 'manifest'].includes(request.destination)) return true;
  return /\.(?:css|js|png|jpe?g|webp|svg|ico|woff2?|webmanifest)$/.test(url.pathname);
}

self.addEventListener('fetch', (event) => {
  const { request } = event;
  if (request.method !== 'GET') return; // nunca POST/PUT/etc.
  const url = new URL(request.url);
  if (url.origin !== self.location.origin) return; // só o próprio site
  if (url.pathname.startsWith('/api/')) return; // nunca API
  if (url.pathname === '/sw.js') return;

  if (request.mode === 'navigate') {
    // Network-first: conteúdo sempre atualizado; cache apenas se estiver offline.
    event.respondWith(
      fetch(request)
        .then((response) => {
          if (response.ok) {
            const copy = response.clone();
            caches.open(CACHE).then((cache) => cache.put('/', copy));
          }
          return response;
        })
        .catch(() => caches.match('/', { ignoreSearch: true }))
    );
    return;
  }

  if (!isStaticAsset(url, request)) return;

  // Estáticos: serve do cache e atualiza em segundo plano (stale-while-revalidate).
  event.respondWith(
    caches.match(request).then((cached) => {
      const network = fetch(request)
        .then((response) => {
          if (response.ok) {
            const copy = response.clone();
            caches.open(CACHE).then((cache) => cache.put(request, copy));
          }
          return response;
        })
        .catch(() => cached);
      return cached || network;
    })
  );
});
