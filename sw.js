// Bid Radar service worker: shows phone alerts sent by the daily job and opens Bid Radar when tapped.
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", (e) => e.waitUntil(self.clients.claim()));
self.addEventListener("push", (e) => {
  let d = {}; try { d = e.data ? e.data.json() : {}; } catch (x) { d = { title: "Bid Radar", body: e.data ? e.data.text() : "" }; }
  e.waitUntil(self.registration.showNotification(d.title || "Bid Radar", { body: d.body || "", icon: "icon-192.png", badge: "icon-192.png", data: { url: d.url || "bid.html" } }));
});
self.addEventListener("notificationclick", (e) => {
  e.notification.close();
  const url = (e.notification.data && e.notification.data.url) || "bid.html";
  e.waitUntil(self.clients.matchAll({ type: "window", includeUncontrolled: true }).then((cs) => {
    for (const c of cs) { if (c.url.indexOf("bid.html") >= 0 && "focus" in c) return c.focus(); }
    return self.clients.openWindow(url);
  }));
});
