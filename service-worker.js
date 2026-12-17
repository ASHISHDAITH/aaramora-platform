"use strict";
const CACHE_NAME="aaramora-support-v48";
const CORE=[
"/","/index.html","/get-help.html","/get-help","/check-ins.html","/check-ins","/tools.html","/tools","/offline.html","/site.css","/assets/css/sitewide-release.css","/assets/css/relationship-visual-refresh.css","/site.js","/assets/reading-library-book-still-life.webp","/manifest.webmanifest",
"/wellbeing","/relationships","/reading-library","/faith-and-wisdom","/yoga-and-breath","/gentle-activities","/womens-health","/access-map","/research","/trust","/privacy","/about","/community","/404.html",
"/assets/reading-library-book-still-life.webp",
"/assets/css/reading-library.css",
"/assets/reading-library/covers/ramcharitmanas-illustrated-page.webp",
"/assets/reading-library/covers/gitanjali-bengali-1913-cover.webp",
"/assets/reading-library/covers/odia-bhagabata-title-page.webp",
"/assets/reading-library/covers/tirukkural-project-madurai-title-page.webp",
"/assets/reading-library/covers/openstax-psychology-2e-title-page.webp",
"/assets/reading-library/covers/capacity-to-connect-cover.webp",
"/assets/reading-library/covers/who-doing-what-matters-cover.webp",
"/assets/reading-library/covers/mental-health-continuum-title-page.webp",
"/assets/reading-library/covers/jnaneshwari-title-page.webp",
"/assets/reading-library/covers/guru-granth-sahib-opening-folio.webp",
"/assets/reading-library/covers/quran-manuscript-folio.webp",
"/assets/reading-library/covers/world-english-bible-title-page.webp",
"/assets/reading-library/covers/buddhist-manuscript-folio.webp",
"/assets/reading-library/covers/kalpa-sutra-jain-page.webp",
"/assets/reading-library/covers/tanakh-jps-1917-title-page.webp",
"/assets/home/relaxation.webp","/assets/home/encouragement.webp",
"/assets/home/pathway-find.webp","/assets/home/pathway-try.webp","/assets/home/pathway-understand.webp",

"/access-map.html","/access-map.js","/data/pune-services.json",
  "/js/check-ins.js",
  "/js/reading-library.js",
  "/js/relationships.js",
  "/js/relationship-problems.js"
];
self.addEventListener("install",event=>{
 event.waitUntil(caches.open(CACHE_NAME)
  .then(cache=>cache.addAll(CORE))
  .then(()=>self.skipWaiting()));
});
self.addEventListener("activate",event=>{
 event.waitUntil(caches.keys()
  .then(keys=>Promise.all(keys.filter(key=>key.startsWith("aaramora-")&&key!==CACHE_NAME).map(key=>caches.delete(key))))
  .then(()=>self.clients.claim()));
});
self.addEventListener("fetch",event=>{
 const request=event.request;
 if(request.method!=="GET")return;
 const url=new URL(request.url);
 if(url.origin!==self.location.origin)return;
 if(request.mode==="navigate"){
  event.respondWith(fetch(request).then(response=>{
   if(response&&response.ok){const copy=response.clone();caches.open(CACHE_NAME).then(cache=>cache.put(request,copy));}
   return response;
  }).catch(()=>caches.match(request).then(hit=>hit||caches.match("/offline.html"))));
  return;
 }
 event.respondWith(caches.match(request).then(hit=>hit||fetch(request).then(response=>{
  if(response&&response.ok){const copy=response.clone();caches.open(CACHE_NAME).then(cache=>cache.put(request,copy));}
  return response;
 }).catch(()=>Response.error())));
});