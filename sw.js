/* Worksheet Maker offline cache.
   Keeps the page and the PDF library in this browser so the site opens without internet.
   Online: the newest page is fetched (the saved copy is used if the network is slow or gone).
   Nothing is sent anywhere: this only stores this site's own files. */
const CACHE='worksheet-maker-2c13f1164b84', BUILD='2027-01-02.65cfff';
const FILES=['./','./index.html','./vendor/jspdf.umd.min.js','./manifest.webmanifest','./icons/icon-192.png','./icons/icon-512.png','./icons/icon-maskable-512.png'];

self.addEventListener('install',e=>{
  // Fresh from the site. If the page is not this version yet (GitHub can send files at different moments), stop: the browser tries again at the next check.
  e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES.map(f=>new Request(f,{cache:'reload'}))).then(()=>Promise.all(['./','./index.html'].map(f=>c.match(f).then(r=>r.text())))))
    .then(pages=>{if(!pages.every(p=>p.includes("__build='"+BUILD+"'")))return caches.delete(CACHE).then(()=>{throw new Error('the new page is not on the site yet');});})
    .then(()=>self.skipWaiting()));
});
self.addEventListener('activate',e=>{
  e.waitUntil(caches.keys()
    .then(keys=>Promise.all(keys.filter(k=>k.startsWith('worksheet-maker-')&&k!==CACHE).map(k=>caches.delete(k))))
    .then(()=>self.clients.claim()));
});
const timeout=(ms)=>new Promise((_,no)=>setTimeout(()=>no(new Error('slow network')),ms));
self.addEventListener('fetch',e=>{
  const req=e.request;
  if(req.method!=='GET')return;
  const url=new URL(req.url);
  if(url.origin!==self.location.origin)return;
  if(url.pathname.endsWith('/version.json')||url.searchParams.has('fresh'))return;   // the update check always asks the site
  if(req.mode==='navigate'){
    // newest page when online; the saved copy when offline or the network takes longer than 4 seconds
    e.respondWith(Promise.race([fetch(req,{cache:'no-cache'}),timeout(4000)])
      .then(res=>{if(res.ok){const copy=res.clone();caches.open(CACHE).then(c=>c.put('./index.html',copy));}return res;})
      .catch(()=>caches.match('./index.html').then(hit=>hit||caches.match('./'))));
    return;
  }
  // other files (the PDF library): saved copy first, then the network
  e.respondWith(caches.match(req,{ignoreSearch:true}).then(hit=>hit||fetch(req).then(res=>{
    if(res.ok){const copy=res.clone();caches.open(CACHE).then(c=>c.put(req,copy));}
    return res;
  })));
});
