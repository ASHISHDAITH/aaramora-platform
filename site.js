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
const night=document.getElementById("tonight-toggle");
if(night){
 const syncThemeButton=()=>{const on=document.body.dataset.theme==="tonight";night.setAttribute("aria-pressed",String(on));night.textContent=on?"☀ Day mode":"☾ Tonight mode";};
 syncThemeButton();
 night.addEventListener("click",()=>{const on=document.body.dataset.theme!=="tonight";document.body.dataset.theme=on?"tonight":"day";saveThemePreference(on?"tonight":"day");syncThemeButton();});
}
const lang=document.getElementById("support-language");
if(lang){const note=document.getElementById("language-note"),translations={
hi:{tele:"मानसिक स्वास्थ्य सहायता के लिए Tele-MANAS: 14416 पर कॉल करें।",emergency:"तत्काल खतरे या आपात स्थिति में 112 पर कॉल करें।",after:"बच्चे के जन्म के बाद अचानक गंभीर भ्रम, ऐसी चीज़ें देखना या आवाज़ें सुनना जो दूसरों को महसूस न हों, या बहुत कम नींद के साथ असामान्य ऊर्जा हो तो तुरंत चिकित्सा सहायता लें। 112 पर कॉल करें या आपातकालीन विभाग जाएँ।"},
mr:{tele:"मानसिक आरोग्य सहाय्यासाठी Tele-MANAS: 14416 वर कॉल करा.",emergency:"तातडीचा धोका किंवा आपत्कालीन परिस्थितीत 112 वर कॉल करा.",after:"बाळंतपणानंतर अचानक गंभीर गोंधळ, इतरांना न दिसणाऱ्या गोष्टी दिसणे किंवा आवाज ऐकू येणे, किंवा खूप कमी झोप असूनही असामान्य ऊर्जा जाणवणे अशी लक्षणे दिसल्यास तातडीने वैद्यकीय मदत घ्या. 112 वर कॉल करा किंवा आपत्कालीन विभागात जा."}
};lang.addEventListener("change",()=>{const d=translations[lang.value];if(d){for(const k of Object.keys(d)){const el=document.querySelector('[data-translation="'+k+'"]');if(el)el.textContent=d[k];}if(note)note.hidden=false;}else{if(note)note.hidden=true;}});}
document.querySelectorAll("[data-copy]").forEach(btn=>btn.addEventListener("click",async()=>{const target=document.getElementById(btn.dataset.copy);if(!target)return;const text=target.textContent.trim();try{await navigator.clipboard.writeText(text);btn.textContent="Copied";}catch{btn.textContent="Select the text to copy";}}));
function bindPrint(formId,resultId,fields,confirmReset=false){const form=document.getElementById(formId),result=document.getElementById(resultId),button=document.querySelector('[data-build="'+formId+'"]');if(!form||!result||!button)return;button.addEventListener("click",()=>{result.querySelectorAll(".print-row").forEach(row=>row.remove());for(const [label,id] of fields){const input=document.getElementById(id),value=input?.value?.trim();if(!value)continue;const row=document.createElement("div");row.className="print-row";const strong=document.createElement("strong");strong.textContent=label;const p=document.createElement("div");p.textContent=value;row.append(strong,p);result.append(row);}result.hidden=false;});form.addEventListener("reset",event=>{if(confirmReset&&!window.confirm("Clear the safety plan fields? This cannot be undone.")){event.preventDefault();return;}result.hidden=true;result.querySelectorAll(".print-row").forEach(row=>row.remove());});}
const safetyPlanFields=[["What tells me things are getting harder","plan-signs"],["What can help in the next few minutes","plan-steps"],["Who can I contact or sit with","plan-people"],["Where can I go to feel safer","plan-place"],["Professional or service I can contact","plan-professional"],["Practical safety changes","plan-environment"],["One next step","plan-next"],["What matters to me / reasons to stay safe","plan-reasons"]];
bindPrint("safety-plan-form","safety-plan-output",safetyPlanFields,true);
const safetyStatus=document.getElementById("safety-plan-action-status");
function safetyPlanText(){const rows=safetyPlanFields.map(([label,id])=>{const value=document.getElementById(id)?.value?.trim();return value?label+"\n"+value:null;}).filter(Boolean);return "My Safety Plan\n\n"+rows.join("\n\n")+"\n\nImmediate danger: 112. Mental-health support: Tele-MANAS 14416."}
document.querySelectorAll("[data-safety-plan-action]").forEach(btn=>btn.addEventListener("click",async()=>{const content=safetyPlanText();if(btn.dataset.safetyPlanAction==="copy"){try{await navigator.clipboard.writeText(content);if(safetyStatus)safetyStatus.textContent="Safety plan copied to the clipboard.";}catch{if(safetyStatus)safetyStatus.textContent="Copy is unavailable in this browser. You can use Download .txt instead.";}}else if(btn.dataset.safetyPlanAction==="download"){try{const blob=new Blob([content],{type:"text/plain;charset=utf-8"});const url=URL.createObjectURL(blob);const link=document.createElement("a");link.href=url;link.download="aaramora-safety-plan.txt";document.body.append(link);link.click();link.remove();URL.revokeObjectURL(url);if(safetyStatus)safetyStatus.textContent="A text file was prepared on this device. Check your downloads.";}catch{if(safetyStatus)safetyStatus.textContent="Download is unavailable in this browser.";}}}));
bindPrint("appointment-form","appointment-output",[["What I want help with","appt-main"],["When it started and what changed","appt-when"],["Effect on daily life","appt-impact"],["Patterns or triggers","appt-pattern"],["Medicines, supplements and past care","appt-meds"],["Questions","appt-questions"],["Access needs or preferences","appt-support"]]);
document.querySelectorAll("[data-print]").forEach(btn=>btn.addEventListener("click",()=>{const el=document.getElementById(btn.dataset.print);if(!el)return;document.querySelectorAll(".print-output").forEach(node=>node.classList.toggle("active-print",node===el));document.body.classList.add("printing-summary");window.print();document.body.classList.remove("printing-summary");el.classList.remove("active-print");}));
const timerDisplay=document.getElementById("activity-timer-display");
if(timerDisplay){
 let secondsLeft=300,timerHandle=null;
 const status=document.getElementById("activity-timer-status");
 const updateTimer=()=>{const mm=String(Math.floor(secondsLeft/60)).padStart(2,"0"),ss=String(secondsLeft%60).padStart(2,"0");timerDisplay.textContent=mm+":"+ss;};
 const start=document.getElementById("activity-timer-start"),pause=document.getElementById("activity-timer-pause"),reset=document.getElementById("activity-timer-reset");
 start?.addEventListener("click",()=>{if(timerHandle!==null||secondsLeft===0)return;if(status)status.textContent="Timer running. You can pause or reset at any time.";timerHandle=window.setInterval(()=>{secondsLeft=Math.max(0,secondsLeft-1);updateTimer();if(secondsLeft===0){window.clearInterval(timerHandle);timerHandle=null;if(status)status.textContent="The five minutes are complete. You can stop here or continue at your own pace."; }},1000);});
 pause?.addEventListener("click",()=>{if(timerHandle!==null){window.clearInterval(timerHandle);timerHandle=null;if(status)status.textContent="Paused. Start again whenever you like."; }});
 reset?.addEventListener("click",()=>{if(timerHandle!==null)window.clearInterval(timerHandle);timerHandle=null;secondsLeft=300;updateTimer();if(status)status.textContent="Timer reset.";});
 updateTimer();
}
const networkBanner=document.createElement("div");
networkBanner.className="offline-banner";
networkBanner.setAttribute("role","status");
networkBanner.setAttribute("aria-live","polite");
networkBanner.textContent="Your connection appears to be offline. Cached support pages may still open; external links may need a connection.";
function syncNetworkBanner(){
 if(!navigator.onLine){
  if(!networkBanner.isConnected)document.body.insertBefore(networkBanner,document.body.firstChild);
 }else if(networkBanner.isConnected){networkBanner.remove();}
}
window.addEventListener("offline",syncNetworkBanner);
window.addEventListener("online",syncNetworkBanner);
syncNetworkBanner();
if("serviceWorker" in navigator)window.addEventListener("load",()=>navigator.serviceWorker.register("/service-worker.js").catch(()=>{}));
})();