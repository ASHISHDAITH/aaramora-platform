(()=>{"use strict";
const menu=document.querySelector(".menu-toggle"),nav=document.querySelector(".main-nav");
if(menu&&nav){
 const more=nav.querySelector(".nav-more");
 const moreSummary=more?.querySelector("summary");
 const isMobileMenu=()=>window.matchMedia?.("(max-width: 820px)").matches??false;
 const syncMoreState=()=>{if(more&&moreSummary)moreSummary.setAttribute("aria-expanded",String(more.open));};
 if(more&&moreSummary){
  more.addEventListener("toggle",syncMoreState);
  syncMoreState();
 }
 const closeMore=()=>{if(more)more.open=false;syncMoreState();};
 const closeMenu=()=>{
  nav.classList.remove("open");
  menu.setAttribute("aria-expanded","false");
  menu.textContent="Menu";
  closeMore();
 };
 const openMenu=()=>{
  nav.classList.add("open");
  menu.setAttribute("aria-expanded","true");
  menu.textContent="Close";
  if(more&&isMobileMenu())more.open=true;
  syncMoreState();
 };
 menu.addEventListener("click",()=>nav.classList.contains("open")?closeMenu():openMenu());
 nav.addEventListener("click",event=>{if(event.target.closest("a"))closeMenu();});
 document.addEventListener("keydown",event=>{
  if(event.key!=="Escape")return;
  if(more?.open&&!isMobileMenu()){
   closeMore();
   moreSummary?.focus();
   return;
  }
  if(nav.classList.contains("open")){
   closeMenu();
   menu.focus();
  }
 });
 document.addEventListener("click",event=>{
  if(more?.open&&!event.target.closest(".nav-more"))closeMore();
  if(nav.classList.contains("open")&&!event.target.closest(".header-inner"))closeMenu();
 });
}
const nightButtons=[...document.querySelectorAll(".tonight-mode-toggle,.tonight-floating")];
if(nightButtons.length){
  // Persist only the non-sensitive display preference; storage may be disabled.
  let stored=null;
  try{stored=localStorage.getItem('aaramora-theme');}catch(e){}
  const applyTheme=(val,persist)=>{
    const on=val==='tonight';
    document.documentElement.dataset.theme=val;
    document.body.dataset.theme=val;
    nightButtons.forEach(button=>{
      button.setAttribute('aria-pressed',String(on));
      button.textContent=on?'☀ Day mode':'☾ Tonight mode';
    });
    if(persist){try{localStorage.setItem('aaramora-theme',val);}catch(e){}}
  };
  if(stored==='tonight')applyTheme('tonight',false);
  nightButtons.forEach(button=>button.addEventListener('click',()=>{
    const on=document.body.dataset.theme!=='tonight';
    const val=on?'tonight':'day';
    applyTheme(val,true);
  }));
}
// Quick exit upgrade
const qe=document.querySelector('.quick-exit');
if(qe){
  qe.addEventListener('click',e=>{e.preventDefault();try{history.go(-(history.length));}catch(ex){}location.replace('https://www.bbc.co.uk/weather/1275339');});
  // Esc × 2 within 2 s
  let escCount=0,escTimer;
  document.addEventListener('keydown',e=>{
    if(e.key==='Escape'&&!document.querySelector('[open]')&&!document.querySelector('.main-nav.open')){
      escCount++;clearTimeout(escTimer);
      if(escCount>=2){location.replace('https://www.bbc.co.uk/weather/1275339');return;}
      escTimer=setTimeout(()=>{escCount=0;},2000);
    }
  });
  // One-time tooltip on first focus; this stores no user-entered information.
  let tooltipSeen=false;
  try{tooltipSeen=sessionStorage.getItem('aaramora-qe-seen')==='1';}catch(e){}
  if(!tooltipSeen){
    qe.addEventListener('focus',function onFocus(){
      qe.removeEventListener('focus',onFocus);
      try{sessionStorage.setItem('aaramora-qe-seen','1');}catch(e){}
      const tip=document.createElement('span');
      tip.className='qe-tooltip';tip.textContent='Press to leave this page instantly';
      tip.setAttribute('role','tooltip');tip.id='qe-tip';
      qe.setAttribute('aria-describedby','qe-tip');
      qe.parentNode.insertBefore(tip,qe.nextSibling);
      setTimeout(()=>{tip.remove();qe.removeAttribute('aria-describedby');},4000);
    },{once:true});
  }
}
const lang=document.getElementById("support-language");
if(lang){const note=document.getElementById("language-note"),translations={
hi:{tele:"मानसिक स्वास्थ्य सहायता के लिए Tele-MANAS: 14416 पर कॉल करें।",emergency:"तत्काल खतरे या आपात स्थिति में 112 पर कॉल करें।",after:"बच्चे के जन्म के बाद अचानक गंभीर भ्रम, ऐसी चीज़ें देखना या आवाज़ें सुनना जो दूसरों को महसूस न हों, या बहुत कम नींद के साथ असामान्य ऊर्जा हो तो तुरंत चिकित्सा सहायता लें। 112 पर कॉल करें या आपातकालीन विभाग जाएँ।"},
mr:{tele:"मानसिक आरोग्य सहाय्यासाठी Tele-MANAS: 14416 वर कॉल करा.",emergency:"तातडीचा धोका किंवा आपत्कालीन परिस्थितीत 112 वर कॉल करा.",after:"बाळंतपणानंतर अचानक गंभीर गोंधळ, इतरांना न दिसणाऱ्या गोष्टी दिसणे किंवा आवाज ऐकू येणे, किंवा खूप कमी झोप असूनही असामान्य ऊर्जा जाणवणे अशी लक्षणे दिसल्यास तातडीने वैद्यकीय मदत घ्या. 112 वर कॉल करा किंवा आपत्कालीन विभागात जा."}
};lang.addEventListener("change",()=>{const d=translations[lang.value];if(d){for(const k of Object.keys(d)){const el=document.querySelector('[data-translation="'+k+'"]');if(el)el.textContent=d[k];}if(note)note.hidden=false;}else{if(note)note.hidden=true;}});}
document.querySelectorAll("[data-copy]").forEach(btn=>btn.addEventListener("click",async()=>{const target=document.getElementById(btn.dataset.copy);if(!target)return;const text=target.textContent.trim();try{await navigator.clipboard.writeText(text);btn.textContent="Copied";}catch{btn.textContent="Select the text to copy";}}));
function bindPrint(formId,resultId,fields){const form=document.getElementById(formId),result=document.getElementById(resultId),button=document.querySelector('[data-build="'+formId+'"]');if(!form||!result||!button)return;button.addEventListener("click",()=>{result.querySelectorAll(".print-row").forEach(row=>row.remove());for(const [label,id] of fields){const input=document.getElementById(id),value=input?.value?.trim();if(!value)continue;const row=document.createElement("div");row.className="print-row";const strong=document.createElement("strong");strong.textContent=label;const p=document.createElement("div");p.textContent=value;row.append(strong,p);result.append(row);}result.hidden=false;});form.addEventListener("reset",()=>{result.hidden=true;result.querySelectorAll(".print-row").forEach(row=>row.remove());});}
bindPrint("safety-plan-form","safety-plan-output",[["What tells me things are getting harder","plan-signs"],["What can help in the next few minutes","plan-steps"],["Who can I contact or sit with","plan-people"],["Where can I go to feel safer","plan-place"],["Professional or service I can contact","plan-professional"],["Practical safety changes","plan-environment"],["One next step","plan-next"]]);
bindPrint("appointment-form","appointment-output",[["What I want help with","appt-main"],["When it started and what changed","appt-when"],["Effect on daily life","appt-impact"],["Patterns or triggers","appt-pattern"],["Medicines, supplements and past care","appt-meds"],["Questions","appt-questions"],["Access needs or preferences","appt-support"]]);
document.querySelectorAll("[data-print]").forEach(btn=>btn.addEventListener("click",()=>{const el=document.getElementById(btn.dataset.print);if(!el)return;document.querySelectorAll(".print-output").forEach(node=>node.classList.toggle("active-print",node===el));document.body.classList.add("printing-summary");window.print();document.body.classList.remove("printing-summary");el.classList.remove("active-print");}));
if("serviceWorker" in navigator)window.addEventListener("load",()=>navigator.serviceWorker.register("/service-worker.js").catch(()=>{}));
})();