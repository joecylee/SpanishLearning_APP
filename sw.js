// v4.4：答題畫面（Quiz）上方題目區與底部檢查答案欄放大 20%，配對雙欄卡片放大 10%（保留 v2-audio 音檔快取）
const CACHE_VERSION = 'spanish-app-v4.4';
const CORE_CACHE = `${CACHE_VERSION}-core`;
const AUDIO_CACHE = 'spanish-app-v2-audio';

// 預快取核心殼層與題庫 JSON（採用相對路徑以相容 GitHub Pages 子目錄部署）
const CORE_ASSETS = [
  './',
  './index.html',
  './manifest.json',
  './data/lesson1.json',
  './data/lesson2.json'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CORE_CACHE).then((cache) =>
      cache.addAll(CORE_ASSETS.map((url) => new Request(url, { cache: 'reload' })))
    )
  );
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  const validCaches = new Set([CORE_CACHE, AUDIO_CACHE]);
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(
        keys
          .filter((key) => !validCaches.has(key))
          .map((key) => caches.delete(key))
      )
    )
  );
  self.clients.claim();
});

self.addEventListener('fetch', (event) => {
  const { request } = event;
  if (request.method !== 'GET') return;

  const url = new URL(request.url);
  if (url.origin !== self.location.origin) return;

  // 1. 音檔（audio/*.mp3）：Cache-First，首次播放後自動快取供離線使用
  //    僅快取 200 完整回應，避免 iOS Safari Range 請求回傳 206 導致 cache.put 報錯
  if (url.pathname.includes('/audio/') && url.pathname.endsWith('.mp3')) {
    event.respondWith(
      caches.open(AUDIO_CACHE).then(async (cache) => {
        const cached = await cache.match(request, { ignoreVary: true });
        if (cached) return cached;

        try {
          const networkResponse = await fetch(new Request(request, { cache: 'reload' }));
          if (networkResponse && networkResponse.status === 200) {
            cache.put(request, networkResponse.clone());
          }
          return networkResponse;
        } catch (err) {
          return new Response('', { status: 503, statusText: 'Audio Offline' });
        }
      })
    );
    return;
  }

  // 2. HTML 與題庫 JSON（data/*.json）：Network-First，確保新增課數或更新題庫時優先同步最新內容
  if (
    request.mode === 'navigate' ||
    url.pathname.endsWith('.html') ||
    url.pathname.endsWith('.json')
  ) {
    event.respondWith(
      fetch(request)
        .then((networkResponse) => {
          if (networkResponse && networkResponse.status === 200) {
            const copy = networkResponse.clone();
            caches.open(CORE_CACHE).then((cache) => cache.put(request, copy));
          }
          return networkResponse;
        })
        .catch(() => caches.match(request))
    );
    return;
  }

  // 3. 其他靜態資源（CSS / JS / 圖示）：Cache-First 搭配網路回退
  event.respondWith(
    caches.match(request).then((cached) => {
      if (cached) return cached;
      return fetch(request).then((networkResponse) => {
        if (networkResponse && networkResponse.status === 200) {
          const copy = networkResponse.clone();
          caches.open(CORE_CACHE).then((cache) => cache.put(request, copy));
        }
        return networkResponse;
      });
    })
  );
});
