importScripts("https://www.gstatic.com/firebasejs/9.22.0/firebase-app-compat.js");
importScripts("https://www.gstatic.com/firebasejs/9.22.0/firebase-messaging-compat.js");

firebase.initializeApp({
  apiKey: "AIzaSyAV6X853x5a6OhlYbG0TT3m1PujIRn0sx0",
  authDomain: "souqna-1ac44.firebaseapp.com",
  projectId: "souqna-1ac44",
  storageBucket: "souqna-1ac44.firebasestorage.app",
  messagingSenderId: "1073552085912",
  appId: "1:1073552085912:web:ef36a14cc3e9042571d1ed",
  measurementId: "G-GXVXFE4VSY"
});

const messaging = firebase.messaging();

messaging.onBackgroundMessage((payload) => {
  const title = payload?.notification?.title || "سوقنا";
  const options = {
    body: payload?.notification?.body || "نزل إعلان جديد في سوقنا.",
    icon: "./icon-192.jpg",
    badge: "./icon-192.jpg",
    data: payload?.data || {}
  };
  self.registration.showNotification(title, options);
});

self.addEventListener("notificationclick", (event) => {
  event.notification.close();
  const targetUrl = event.notification?.data?.url || "./";
  event.waitUntil(
    clients.matchAll({ type: "window", includeUncontrolled: true }).then((clientList) => {
      for (const client of clientList) {
        if ("focus" in client) return client.focus();
      }
      if (clients.openWindow) return clients.openWindow(targetUrl);
    })
  );
});
