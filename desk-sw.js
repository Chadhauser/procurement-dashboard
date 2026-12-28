// The sales desk's own phone alerts, separate from Bid Radar's (28 Dec 2026).
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", (e) => e.waitUntil(self.clients.claim()));
self.addEventListener("push", (e) => {
  let d = {}; try { d = e.data ? e.data.json() : {}; } catch (x) { d = { title: "Sales desk", body: "" }; }
  e.waitUntil(self.registration.showNotification(d.title || "Sales desk", { body: d.body || "", icon: "icon-192.png", badge: "icon-192.png", data: { url: d.url || "desk.html" } }));
});
self.addEventListener("notificationclick", (e) => {
  e.notification.close();
  const url = (e.notification.data && e.notification.data.url) || "desk.html";
  e.waitUntil(self.clients.matchAll({ type: "window", includeUncontrolled: true }).then((cs) => {
    for (const c of cs) { if (c.url.indexOf("desk.html") >= 0 && "focus" in c) return c.focus(); }
    return self.clients.openWindow(url);
  }));
});
