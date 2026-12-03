const CACHE='gym-v1';
const FILES=['./','./index.html','./icon-180.png','./icon-512.png','./manifest.webmanifest'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  const req=e.request;
  if(req.method!=='GET'||new URL(req.url).origin!==location.origin) return;
  const key=req.mode==='navigate'?'./index.html':req;
  e.respondWith(caches.open(CACHE).then(cache=>cache.match(key,{ignoreSearch:true}).then(hit=>{
    const net=fetch(req,{cache:'no-cache'}).then(res=>{if(res&&res.ok) cache.put(key,res.clone()); return res});
    if(hit){e.waitUntil(net.catch(()=>{})); return hit}
    return net;
  })));
});
