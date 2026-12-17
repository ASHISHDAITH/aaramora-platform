import { chromium } from "playwright";
const ORIGIN = "https://aaramora-platform.noa660219.workers.dev";
const ROUTES = ["/","/get-help","/wellbeing","/tools","/check-ins","/relationships","/relationship-reflections","/relationship-glossary","/reading-library","/faith-and-wisdom","/yoga-and-breath","/gentle-activities","/access-map","/trust","/privacy","/about","/womens-health","/research","/community","/404.html","/offline.html"];
const VIEWPORTS = [320,375,768,1280,1440];
const failures = [];
const warnings = [];
const browser = await chromium.launch({headless:true});
const context = await browser.newContext();
const page = await context.newPage();
let imageCount = 0;
let viewportCount = 0;
let themeCount = 0;
page.on("pageerror", e => failures.push("Page error: "+e.message));
page.on("console", m => { if(m.type()==="error") failures.push("Console error: "+m.text()); });
page.on("requestfailed", r => { if(r.url().startsWith(ORIGIN)) failures.push("Request failed: "+r.url()); });
page.on("response", r => { if(r.url().startsWith(ORIGIN) && r.status()>=400) failures.push("HTTP "+r.status()+": "+r.url()); });
for (const route of ROUTES) {
  for (const width of VIEWPORTS) {
    await page.setViewportSize({width,height:900});
    await page.goto(ORIGIN+route,{waitUntil:"domcontentloaded",timeout:45000});
    await page.waitForTimeout(750);\n    const result = await page.evaluate(() => {
      const images=[...document.images].map(i=>({src:i.currentSrc||i.src,complete:i.complete,width:i.naturalWidth,alt:i.getAttribute("alt")}));
      const ids=[...document.querySelectorAll("[id]")].map(el=>el.id);
      const duplicateIds=[...new Set(ids.filter((id,index)=>ids.indexOf(id)!==index))];
      const missing=[...document.querySelectorAll('a[href^="#"]')].map(a=>a.getAttribute("href")).filter(h=>h&&h!=="#"&&!document.getElementById(decodeURIComponent(h.slice(1))));
      return {title:document.title,h1:document.querySelectorAll("h1").length,scrollWidth:document.documentElement.scrollWidth,clientWidth:document.documentElement.clientWidth,images,broken:images.filter(i=>i.complete&&i.width===0),incomplete:images.filter(i=>!i.complete),emptyAlt:images.filter(i=>i.alt===null),missing,duplicateIds};
    });
    viewportCount++;
    imageCount+=result.images.length;
    if(!result.title) failures.push(route+" missing title");
    if(result.h1!==1) failures.push(route+" expected one H1, found "+result.h1);
    if(result.scrollWidth>result.clientWidth+1) failures.push(route+" horizontal overflow at "+width+"px");
    for(const i of result.broken) failures.push(route+" broken image: "+i.src);\n    for(const i of result.incomplete) warnings.push(route+" image did not finish before the audit check: "+i.src);
    for(const i of result.emptyAlt) warnings.push(route+" image missing alt attribute: "+i.src);
    for(const h of result.missing) failures.push(route+" missing fragment target: "+h);
    for(const id of result.duplicateIds) failures.push(route+" duplicate id: "+id);
  }
  await page.setViewportSize({width:1280,height:900});
  await page.goto(ORIGIN+route,{waitUntil:"domcontentloaded",timeout:45000});
  const toggles=page.locator("#tonight-toggle, #tonight-mode-demo-toggle");
  for(let i=0;i<await toggles.count();i++){
    const toggle=toggles.nth(i);
    await toggle.click();
    const states=await toggles.evaluateAll(nodes=>nodes.map(node=>node.getAttribute("aria-pressed")));
    if(await page.locator("body").getAttribute("data-theme")!=="tonight" || states.some(state=>state!=="true")) failures.push(route+" Tonight mode state/ARIA sync failed");
    else themeCount++;
    await toggle.click();
    const restored=await toggles.evaluateAll(nodes=>nodes.map(node=>node.getAttribute("aria-pressed")));
    if(await page.locator("body").getAttribute("data-theme")!=="day" || restored.some(state=>state!=="false")) failures.push(route+" Day mode restore/sync failed");
  }
}
await browser.close();
console.log("Routes: "+ROUTES.length+"; viewport checks: "+viewportCount+"; image elements: "+imageCount+"; theme toggles: "+themeCount);
console.log("Widths: "+VIEWPORTS.join(", "));
for(const w of warnings) console.warn("WARN "+w);
if(failures.length){console.error("FAILURES "+failures.length);for(const f of failures)console.error("- "+f);process.exitCode=1;}
else console.log("PASS: no first-party request failures, broken images, broken fragments, horizontal overflow, title/H1 or theme-toggle errors.");
