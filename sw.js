// オフラインでも あそべるようにする Service Worker
// 中身を更新したら VERSION を上げてください（古いキャッシュが消えます）
// ※ tools/art_process.py を うごかすと じどうで あがります
const VERSION = 'v7';
const CACHE = 'oshite-' + VERSION;
const ASSETS = [
  './',
  './index.html',
  './art.js',
  './manifest.webmanifest',
  './icons/icon-192.png',
  './icons/icon-512.png',
  './icons/maskable-512.png',
  './icons/apple-touch-icon.png',
];

// art.js に のっている え（img/*.webp）も さきに ぜんぶ ほぞんする
async function precache() {
  const c = await caches.open(CACHE);
  await c.addAll(ASSETS);
  try {
    const js = await (await c.match('./art.js')).text();
    const m = js.match(/ART_READY = new Set\((\[[^\]]*\])\)/);
    const ids = m ? JSON.parse(m[1]) : [];
    await Promise.all(ids.map(id => c.add(`./img/${id}.webp`).catch(() => {})));
  } catch (e) {}
}

self.addEventListener('install', e => {
  e.waitUntil(precache().then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k.startsWith('oshite-') && k !== CACHE).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  const sameOrigin = url.origin === self.location.origin;

  // ページ本体と art.js：ネット優先（更新をすぐ反映）、つながらなければキャッシュ
  if (req.mode === 'navigate' || (sameOrigin && url.pathname.endsWith('/art.js'))) {
    const key = req.mode === 'navigate' ? './index.html' : './art.js';
    e.respondWith(
      fetch(req)
        .then(res => { if (res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(key, copy)); } return res; })
        .catch(() => caches.match(key))
    );
    return;
  }

  // 同じサイトのファイルと Google Fonts：キャッシュ優先、なければ取得して保存
  const isFont = url.hostname === 'fonts.googleapis.com' || url.hostname === 'fonts.gstatic.com';
  if (!sameOrigin && !isFont) return;

  e.respondWith(
    caches.match(req).then(hit => hit || fetch(req).then(res => {
      if (res && (res.ok || res.type === 'opaque')) {
        const copy = res.clone();
        caches.open(CACHE).then(c => c.put(req, copy));
      }
      return res;
    }))
  );
});
