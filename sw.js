// קודם רשת (כדי לקבל עדכונים), ובלי רשת מהזיכרון.
// הכתובת משותפת עם אפליקציות נוספות, לכן נוגעים רק בזיכרון ששמו מתחיל ב-totzaot.
const CACHE = 'totzaot-v2';
const SHELL = ['./', 'index.html', 'manifest.webmanifest', 'icons/icon-180.png', 'icons/icon-512.png'];
const FONTS = ['https://fonts.googleapis.com', 'https://fonts.gstatic.com'];

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys()
    .then((keys) => Promise.all(keys.filter((k) => k.startsWith('totzaot-') && k !== CACHE).map((k) => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', (e) => {
  const origin = new URL(e.request.url).origin, same = origin === location.origin;
  if (e.request.method !== 'GET' || !(same || FONTS.includes(origin))) return;
  const req = same ? new Request(e.request.url, { cache: 'no-cache', credentials: 'same-origin' }) : e.request;
  e.respondWith(fetch(req).then((res) => {
    if (res.ok || res.type === 'opaque') {
      const copy = res.clone();
      e.waitUntil(caches.open(CACHE).then((c) => c.put(e.request, copy)));
    }
    return res;
  }).catch(async () => (await (await caches.open(CACHE)).match(e.request, { ignoreSearch: same })) || Response.error()));
});
