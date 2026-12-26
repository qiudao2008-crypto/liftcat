const CACHE='gym-v2';
const FILES=['./','./index.html','./icon-180.png','./icon-512.png','./manifest.webmanifest'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
// Network first: when online the newest page shows on the first open.
// If the network is slow (over 5 s) or offline, the saved copy is shown and the new one is saved for next time.
self.addEventListener('fetch',e=>{
  const req=e.request;
  if(req.method!=='GET'||new URL(req.url).origin!==location.origin) return;
  const key=req.mode==='navigate'?'./index.html':req;
  e.respondWith(caches.open(CACHE).then(cache=>cache.match(key,{ignoreSearch:true}).then(hit=>{
    const net=fetch(req,{cache:'no-cache'}).then(res=>{if(res&&res.ok) cache.put(key,res.clone()); return res});
    if(!hit) return net;
    e.waitUntil(net.catch(()=>{}));
    return Promise.race([net.then(res=>res&&res.ok?res:hit).catch(()=>hit),new Promise(r=>setTimeout(()=>r(hit),5000))]);
  })));
});
