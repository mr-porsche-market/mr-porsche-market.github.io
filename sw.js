const prefix='mr-porsche:'+self.registration.scope+':';
const version=prefix+'1';
const files=['./','./index.html','./manifest.webmanifest','./logo.svg','./apple-touch-icon.png','./icon-192.png','./icon-512.png'].map(x=>new URL(x,self.registration.scope).href);
self.addEventListener('install',e=>e.waitUntil(caches.open(version).then(c=>c.addAll(files)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil((async()=>{
 for(const key of await caches.keys())if(key.startsWith(prefix)&&key!==version)await caches.delete(key);
 await self.clients.claim();
})()));
self.addEventListener('fetch',e=>{
 if(e.request.method!=='GET'||!files.includes(e.request.url))return;
 e.respondWith((async()=>{
  const cache=await caches.open(version);
  try{
   const res=await fetch(e.request);
   if(res.ok)await cache.put(e.request,res.clone());
   return res;
  }catch(err){return (await cache.match(e.request))||Response.error()}
 })());
});
