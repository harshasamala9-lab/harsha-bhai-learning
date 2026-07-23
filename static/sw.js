const CACHE_NAME = 'hbl-programmar-v2';
const STATIC_CACHE = 'hbl-static-v2';
const DYNAMIC_CACHE = 'hbl-dynamic-v2';

const STATIC_URLS = [
  '/',
  '/login',
  '/register',
  '/courses',
  '/static/manifest.json',
  '/static/icons/icon-192.png',
  '/static/icons/icon-512.png',
  '/static/icons/icon.svg',
];

self.addEventListener('install', event => {
  self.skipWaiting();
  event.waitUntil(
    caches.open(STATIC_CACHE).then(cache => {
      return cache.addAll(STATIC_URLS);
    })
  );
});

self.addEventListener('activate', event => {
  event.waitUntil(
    Promise.all([
      self.clients.claim(),
      caches.keys().then(names => {
        return Promise.all(
          names.filter(n => n !== STATIC_CACHE && n !== DYNAMIC_CACHE)
            .map(n => caches.delete(n))
        );
      })
    ])
  );
});

self.addEventListener('fetch', event => {
  if (event.request.method !== 'GET') return;

  event.respondWith(
    caches.match(event.request)
      .then(cached => {
        const fetchPromise = fetch(event.request)
          .then(response => {
            if (response && response.ok && response.type === 'basic') {
              const clone = response.clone();
              caches.open(DYNAMIC_CACHE).then(cache => {
                cache.put(event.request, clone);
              });
            }
            return response;
          })
          .catch(() => cached);

        return cached || fetchPromise;
      })
  );
});

self.addEventListener('push', event => {
  if (!event.data) return;
  try {
    const data = event.data.json();
    const options = {
      body: data.body || 'New update from Harsha Bhai Learning',
      icon: '/static/icons/icon-192.png',
      badge: '/static/icons/icon-192.png',
      vibrate: [200, 100, 200],
      data: { url: data.url || '/' },
      actions: [
        { action: 'open', title: 'Open' },
        { action: 'close', title: 'Dismiss' }
      ]
    };
    event.waitUntil(
      self.registration.showNotification(
        data.title || 'HBL Programmar',
        options
      )
    );
  } catch (e) {
    const options = {
      body: event.data.text(),
      icon: '/static/icons/icon-192.png',
      badge: '/static/icons/icon-192.png'
    };
    event.waitUntil(
      self.registration.showNotification('HBL Programmar', options)
    );
  }
});

self.addEventListener('notificationclick', event => {
  event.notification.close();
  if (event.action === 'close') return;
  const url = event.notification.data?.url || '/';
  event.waitUntil(
    clients.matchAll({ type: 'window' }).then(clientsList => {
      for (const client of clientsList) {
        if (client.url === url && 'focus' in client) {
          return client.focus();
        }
      }
      if (clients.openWindow) return clients.openWindow(url);
    })
  );
});

self.addEventListener('periodicsync', event => {
  if (event.tag === 'update-check') {
    event.waitUntil(
      caches.open(STATIC_CACHE).then(cache => {
        return cache.addAll(STATIC_URLS);
      })
    );
  }
});

self.addEventListener('backgroundfetchsuccess', event => {
  event.waitUntil(
    self.registration.showNotification('Download Complete', {
      body: 'Your content has been downloaded for offline use.',
      icon: '/static/icons/icon-192.png'
    })
  );
});
