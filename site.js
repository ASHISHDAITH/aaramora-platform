(()=>{"use strict";
const menu=document.querySelector(".menu-toggle"),nav=document.querySelector(".main-nav");
if(menu&&nav){
 const closeMenu=()=>{nav.classList.remove("open");menu.setAttribute("aria-expanded","false");menu.textContent="Menu";};
 const openMenu=()=>{nav.classList.add("open");menu.setAttribute("aria-expanded","true");menu.textContent="Close";};
 menu.addEventListener("click",()=>nav.classList.contains("open")?closeMenu():openMenu());
 nav.addEventListener("click",event=>{if(event.target.closest("a"))closeMenu();});
 document.addEventListener("keydown",event=>{if(event.key==="Escape"&&nav.classList.contains("open")){closeMenu();menu.focus();}});
 document.addEventListener("click",event=>{if(nav.classList.contains("open")&&!event.target.closest(".header-inner"))closeMenu();});
}
const THEME_PREFERENCE_KEY="aaramora-theme";
const readThemePreference=()=>{try{return localStorage.getItem(THEME_PREFERENCE_KEY);}catch{return null;}};
const saveThemePreference=value=>{try{localStorage.setItem(THEME_PREFERENCE_KEY,value);}catch{/* Theme still works for this page if storage is unavailable. */}};
const savedTheme=readThemePreference();
if(savedTheme==="day"||savedTheme==="tonight")document.body.dataset.theme=savedTheme;
const themeButtons=[...document.querySelectorAll("#tonight-toggle, #tonight-mode-demo-toggle")];
if(themeButtons.length){
 const syncThemeButtons=()=>{const on=document.body.dataset.theme==="tonight";themeButtons.forEach(button=>{button.setAttribute("aria-pressed",String(on));button.textContent=on?"☀ Day mode":"☾ Tonight mode";});};
 syncThemeButtons();
 themeButtons.forEach(button=>button.addEventListener("click",()=>{const on=document.body.dataset.theme!=="tonight";document.body.dataset.theme=on?"tonight":"day";saveThemePreference(on?"tonight":"day");syncThemeButtons();}));
}
const lang=document.getElementById("support-language");
if(lang){const note=document.getElementById("language-note"),translations={
hi:{tele:"मानसिक स्वास्थ्य सहायता के लिए Tele-MANAS: 14416 पर कॉल करें।",emergency:"तत्काल खतरे या आपात स्थिति में 112 पर कॉल करें।",after:"बच्चे के जन्म के बाद अचानक गंभीर भ्रम, ऐसी चीज़ें देखना या आवाज़ें सुनना जो दूसरों को महसूस न हों, या बहुत कम नींद के साथ असामान्य ऊर्जा हो तो तुरंत चिकित्सा सहायता लें। 112 पर कॉल करें या आपातकालीन विभाग जाएँ।"},
mr:{tele:"मानसिक आरोग्य सहाय्यासाठी Tele-MANAS: 14416 वर कॉल करा.",emergency:"तातडीचा धोका किंवा आपत्कालीन परिस्थितीत 112 वर कॉल करा.",after:"बाळंतपणानंतर अचानक गंभीर गोंधळ, इतरांना न दिसणाऱ्या गोष्टी दिसणे किंवा आवाज ऐकू येणे, किंवा खूप कमी झोप असूनही असामान्य ऊर्जा जाणवणे अशी लक्षणे दिसल्यास तातडीने वैद्यकीय मदत घ्या. 112 वर कॉल करा किंवा आपत्कालीन विभागात जा."}
};lang.addEventListener("change",()=>{const d=translations[lang.value];if(d){for(const k of Object.keys(d)){const el=document.querySelector('[data-translation="'+k+'"]');if(el)el.textContent=d[k];}if(note)note.hidden=false;}else{if(note)note.hidden=true;}});}
document.querySelectorAll("[data-copy]").forEach(btn=>btn.addEventListener("click",async()=>{const target=document.getElementById(btn.dataset.copy);if(!target)return;const text=target.textContent.trim();try{await navigator.clipboard.writeText(text);btn.textContent="Copied";const status=document.getElementById("copy-status");if(status)status.textContent="Text copied to your clipboard.";}catch{btn.textContent="Select the text to copy";const status=document.getElementById("copy-status");if(status)status.textContent="Clipboard access was unavailable. Select and copy the text instead.";}}));
function bindPrint(formId,resultId,fields){const form=document.getElementById(formId),result=document.getElementById(resultId),button=document.querySelector('[data-build="'+formId+'"]');if(!form||!result||!button)return;button.addEventListener("click",()=>{result.querySelectorAll(".print-row").forEach(row=>row.remove());for(const [label,id] of fields){const input=document.getElementById(id),value=input?.value?.trim();if(!value)continue;const row=document.createElement("div");row.className="print-row";const strong=document.createElement("strong");strong.textContent=label;const p=document.createElement("div");p.textContent=value;row.append(strong,p);result.append(row);}result.hidden=false;});form.addEventListener("reset",()=>{result.hidden=true;result.querySelectorAll(".print-row").forEach(row=>row.remove());});}
bindPrint("safety-plan-form","safety-plan-output",[["What tells me things are getting harder","plan-signs"],["What can help in the next few minutes","plan-steps"],["Who can I contact or sit with","plan-people"],["Where can I go to feel safer","plan-place"],["Professional or service I can contact","plan-professional"],["Practical safety changes","plan-environment"],["What matters to me, or reasons to stay safe","plan-values"],["One next step","plan-next"]]);
bindPrint("appointment-form","appointment-output",[["What I want help with","appt-main"],["When it started and what changed","appt-when"],["Effect on daily life","appt-impact"],["Patterns or triggers","appt-pattern"],["Medicines, supplements and past care","appt-meds"],["Questions","appt-questions"],["Access needs or preferences","appt-support"]]);
document.querySelectorAll("[data-print]").forEach(btn=>btn.addEventListener("click",()=>{const el=document.getElementById(btn.dataset.print);if(!el)return;document.querySelectorAll(".print-output").forEach(node=>node.classList.toggle("active-print",node===el));document.body.classList.add("printing-summary");window.print();document.body.classList.remove("printing-summary");el.classList.remove("active-print");}));

const safetyForm=document.getElementById("safety-plan-form");
if(safetyForm){
 safetyForm.addEventListener("reset",event=>{
  if(!window.confirm("Clear all safety plan fields? This cannot be undone."))event.preventDefault();
 },true);
}
const safetyOutput=document.getElementById("safety-plan-output");
const safetyExportStatus=document.getElementById("safety-plan-export-status");
function safetyPlanText(){
 if(!safetyOutput)return "";
 const rows=[...safetyOutput.querySelectorAll(".print-row")].map(row=>row.innerText.trim()).filter(Boolean);
 return ["AARAMORA · My Safety Plan","Immediate danger in India: 112","Mental-health support: Tele-MANAS 14416","",...rows].join("\n\n");
}
const copyPlan=document.getElementById("safety-plan-copy");
if(copyPlan)copyPlan.addEventListener("click",async()=>{
 const text=safetyPlanText();
 if(!text||!safetyOutput||safetyOutput.hidden){if(safetyExportStatus)safetyExportStatus.textContent="Prepare the plan first. You can leave any field blank.";return;}
 try{await navigator.clipboard.writeText(text);if(safetyExportStatus)safetyExportStatus.textContent="Plan copied. It has not been sent to AARAMORA.";}
 catch{if(safetyExportStatus)safetyExportStatus.textContent="Clipboard access is unavailable here. Use Print / save as PDF or select the prepared text.";}
});
const downloadPlan=document.getElementById("safety-plan-download");
if(downloadPlan)downloadPlan.addEventListener("click",()=>{
 const text=safetyPlanText();
 if(!text||!safetyOutput||safetyOutput.hidden){if(safetyExportStatus)safetyExportStatus.textContent="Prepare the plan first. You can leave any field blank.";return;}
 const blob=new Blob([text],{type:"text/plain;charset=utf-8"});
 const url=URL.createObjectURL(blob),link=document.createElement("a");
 link.href=url;link.download="aaramora-safety-plan.txt";link.hidden=true;
 document.body.append(link);link.click();link.remove();URL.revokeObjectURL(url);
 if(safetyExportStatus)safetyExportStatus.textContent="Text file created on this device. It has not been sent to AARAMORA.";
});
const timerDisplay=document.getElementById("activity-timer-display");
const timerStart=document.getElementById("activity-timer-start");
const timerPause=document.getElementById("activity-timer-pause");
const timerReset=document.getElementById("activity-timer-reset");
if(timerDisplay&&timerStart){
 let remaining=300,interval=null;
 const render=()=>{timerDisplay.textContent=Math.floor(remaining/60)+":"+String(remaining%60).padStart(2,"0");};
 const stop=()=>{if(interval!==null){clearInterval(interval);interval=null;}};
 timerStart.addEventListener("click",()=>{
  if(interval!==null)return;
  if(remaining<=0)remaining=300;
  interval=setInterval(()=>{remaining=Math.max(0,remaining-1);render();if(remaining===0){stop();timerDisplay.setAttribute("aria-label","Five minutes complete");}},1000);
 });
 if(timerPause)timerPause.addEventListener("click",stop);
 if(timerReset)timerReset.addEventListener("click",()=>{stop();remaining=300;timerDisplay.removeAttribute("aria-label");render();});
 render();
}
function setOfflineNotice(){
 let notice=document.getElementById("offline-status");
 if(!notice){notice=document.createElement("p");notice.id="offline-status";notice.className="offline-note";notice.setAttribute("role","status");notice.setAttribute("aria-live","polite");notice.hidden=true;const main=document.querySelector("main");if(main)main.before(notice);}
 if(notice){notice.hidden=navigator.onLine;notice.textContent=navigator.onLine?"":"You appear to be offline. Previously cached help and tools may still open. Calling a phone service depends on your mobile network.";}
}
window.addEventListener("online",setOfflineNotice);
window.addEventListener("offline",setOfflineNotice);
setOfflineNotice();

if("serviceWorker" in navigator)window.addEventListener("load",()=>navigator.serviceWorker.register("/service-worker.js").catch(error=>{
 console.error("Offline support could not be enabled.",error);
 const notice=document.getElementById("offline-status");
 if(notice){notice.hidden=false;notice.textContent="Offline support could not be enabled. Keep a connection available for help resources.";}
}));

/* AARAMORA · progressive guide discovery (client-side only; no storage/network). */
const topicSearch=document.getElementById("wellbeing-topic-search");
const topicScope=topicSearch?document.querySelector(topicSearch.dataset.topicFilter||"#conditions"):null;
const topicGuides=topicScope?[...topicScope.querySelectorAll("details.condition-accordion")]:[];
const topicStatus=document.getElementById("wellbeing-topic-search-status");
const expandGuides=document.getElementById("wellbeing-toggle-all");
if(topicSearch&&topicGuides.length){
 const filterGuides=()=>{
  const query=topicSearch.value.trim().toLocaleLowerCase();
  let visible=0;
  topicGuides.forEach(guide=>{
   const matches=!query||guide.textContent.toLocaleLowerCase().includes(query);
   guide.hidden=!matches;
   if(matches){visible++;if(query)guide.open=true;}
   else guide.open=false;
  });
  if(topicStatus)topicStatus.textContent=query
   ? (visible?visible+" of "+topicGuides.length+" guides match. Matching guides are opened below.":"No matching guides. Try a broader word or clear the search.")
   : topicGuides.length+" guides are available. Search stays in this browser.";
  if(expandGuides){expandGuides.textContent="Expand all guides";expandGuides.setAttribute("aria-pressed","false");}
 };
 topicSearch.addEventListener("input",filterGuides);
 if(expandGuides)expandGuides.addEventListener("click",()=>{
  const visible=topicGuides.filter(guide=>!guide.hidden);
  const expand=visible.some(guide=>!guide.open);
  visible.forEach(guide=>{guide.open=expand;});
  expandGuides.textContent=expand?"Collapse all guides":"Expand all guides";
  expandGuides.setAttribute("aria-pressed",String(expand));
 });
}

})();
