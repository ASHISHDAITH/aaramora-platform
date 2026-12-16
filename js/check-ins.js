(function(){
const routeMap={
 mood:{title:"Low mood and loss of interest",copy:"You chose an experience that may be worth reading about. This page cannot tell you whether you have depression.",href:"wellbeing.html#depression",label:"Read the depression guide"},
 worry:{title:"Worry and feeling on edge",copy:"Worry can have different causes. A guide can help you learn about anxiety without giving you a diagnosis.",href:"wellbeing.html#anxiety",label:"Read the anxiety guide"},
 panic:{title:"Sudden fear or a body alarm",copy:"Panic-like symptoms can overlap with physical health problems. A first, new or unusual episode deserves appropriate medical assessment.",href:"wellbeing.html#panic",label:"Read about panic attacks"},
 stress:{title:"Stress and overload",copy:"Stress can be shaped by workload, safety, relationships, money, health and other conditions. Relaxation alone may not solve the cause.",href:"wellbeing.html#stress",label:"Read about acute stress surges"},
 trauma:{title:"Trauma-related distress",copy:"Distressing responses do not automatically mean PTSD. You do not need to recount an event to read information or find support.",href:"wellbeing.html#trauma",label:"Read about trauma-related distress"},
 sleep:{title:"Sleep and difficult nights",copy:"Sleep changes can have psychological, physical, medication-related and environmental causes.",href:"wellbeing.html#sleep",label:"Read about sleep difficulties"},
 thoughts:{title:"Repeating thoughts and checking",copy:"Repetitive thoughts do not automatically mean OCD. Learn about rumination and when a full assessment may help.",href:"wellbeing.html#rumination",label:"Read about overthinking and rumination"},
 relationship:{title:"Relationship stress",copy:"Start with the relationship safety information. Communication exercises are not the right first step where there is fear, coercion or violence.",href:"relationships.html#safety",label:"Open the safety-first relationship corner"},
 women:{title:"Women's health concerns",copy:"Symptoms can overlap and a short quiz cannot identify PMOS, endometriosis, PMDD, menopause or another condition. Preparing a clear history can help a clinical conversation.",href:"#womens-health-planner",label:"Use the women's-health appointment planner"},
 unsure:{title:"It is okay not to know yet",copy:"You can read a few guides, prepare questions or talk with a person. There is no need to choose a label.",href:"wellbeing.html#conditions",label:"Browse mental wellbeing guides"}
};
const guideForm=document.getElementById("guide-form");
const guideResult=document.getElementById("guide-result");
guideForm.addEventListener("submit",event=>{
 event.preventDefault();
 const key=new FormData(guideForm).get("guide-choice");
 guideResult.replaceChildren();
 guideResult.className="result show";
 if(!key){guideResult.textContent="You can skip this check-in. Choose a topic only if one feels useful, or use the human support links above.";return;}
 const selected=routeMap[key]||routeMap.unsure;
 const h=document.createElement("strong");h.textContent=selected.title;
 const p=document.createElement("p");p.textContent=selected.copy+" This is a guide suggestion, not a result or score.";
 const a=document.createElement("a");a.href=selected.href;a.textContent=selected.label;
 guideResult.append(h,p,a);
 const preference=document.getElementById("help-preference").value;
 if(preference==="person"){const extra=document.createElement("p");extra.textContent="You can call Tele-MANAS at 14416 for mental-health support in India. For immediate danger, call 112.";guideResult.append(extra);}
 if(preference==="appointment"&&key==="women"){const extra=document.createElement("p");extra.textContent="The appointment planner below can help you organise questions without sending them anywhere.";guideResult.append(extra);}
});
guideForm.addEventListener("reset",()=>{guideResult.className="result";guideResult.replaceChildren();});

const problemForm=document.getElementById("problem-bench-form");
const problemResult=document.getElementById("problem-result");
const problemPrint=document.getElementById("problem-print");
const printProblem=document.getElementById("print-problem");
const problemLabels=[
 ["The situation", "problem-description"],
 ["Within my influence", "problem-influence"],
 ["Outside my control", "problem-outside"],
 ["Possible options", "problem-options"],
 ["Support I could use", "problem-support"],
 ["One small action", "problem-action"],
 ["When", "problem-when"],
 ["Review", "problem-review"],
 ["What might make it difficult / what could help", "problem-barrier"]
];
const fieldValue=id=>{
 const node=document.getElementById(id);
 return node ? (node.value||"").trim() : "";
};
problemForm.addEventListener("submit",event=>{
 event.preventDefault();
 problemPrint.replaceChildren();
 const title=document.createElement("h2");title.textContent="My Problem Bench notes";
 const intro=document.createElement("p");intro.textContent="An optional reflection worksheet. These notes are not a diagnosis or treatment plan. Prepared in this browser only.";
 const list=document.createElement("div");list.className="print-summary";
 problemLabels.forEach(([label,id])=>{
   const p=document.createElement("p");
   const strong=document.createElement("strong");strong.textContent=label+": ";
   p.append(strong,document.createTextNode(fieldValue(id)||"Not added"));
   list.append(p);
 });
 const close=document.createElement("p");close.textContent="I can change my mind, leave this blank, or ask someone for support. This worksheet does not replace professional care or emergency support.";
 problemPrint.append(title,intro,list,close);
 problemResult.replaceChildren();
 const status=document.createElement("p");status.textContent="Your worksheet is ready. It has not been saved or sent. Review it before printing, and avoid printing on a shared printer if the notes are private.";
 problemResult.append(status);
 problemResult.className="result show";
 printProblem.disabled=false;
});
problemForm.addEventListener("reset",()=>{
 problemResult.className="result";
 problemResult.replaceChildren();
 problemPrint.replaceChildren();
 printProblem.disabled=true;
});
printProblem.addEventListener("click",()=>printTarget("problem"));

const appointmentForm=document.getElementById("appointment-form");
const appointmentResult=document.getElementById("appointment-result");
const printAppointment=document.getElementById("print-appointment");
const appointmentPrint=document.getElementById("appointment-print");
function checkedValues(){return [...appointmentForm.querySelectorAll('input[name="health-sign"]:checked')].map(x=>x.value);}
document.getElementById("build-appointment").addEventListener("click",()=>{
 const signs=checkedValues();
 appointmentPrint.replaceChildren();
 const title=document.createElement("h2");title.textContent="My women's-health appointment notes";
 const intro=document.createElement("p");intro.textContent="Prepared privately on this device. These notes are a prompt for discussion, not a diagnosis.";
 const box=document.createElement("div");box.className="print-summary";
 const list=[["Main concern",document.getElementById("health-area").value||"Not specified"],["What I have noticed",signs.length?signs.join("; "):"Not specified"],["How long",document.getElementById("health-duration").value||"Not specified"],["Impact on daily life",document.getElementById("health-impact").value||"Not specified"],["What I want to ask",document.getElementById("health-questions").value.trim()||"Not specified"]];
 list.forEach(([label,value])=>{const p=document.createElement("p");const strong=document.createElement("strong");strong.textContent=label+": ";p.append(strong,document.createTextNode(value));box.append(p);});
 const note=document.createElement("p");note.textContent="Questions to discuss: What else could explain this? Which checks are appropriate? What are the options and trade-offs? When should I return or seek urgent help?";
 appointmentPrint.append(title,intro,box,note);
 appointmentResult.replaceChildren();
 const status=document.createElement("p");status.textContent="Your notes are ready below. They remain in this page only. You can review them or print/save them as a PDF.";
 appointmentResult.append(status);appointmentResult.className="result show";printAppointment.disabled=false;
});
appointmentForm.addEventListener("reset",()=>{
 appointmentResult.className="result";appointmentResult.replaceChildren();appointmentPrint.replaceChildren();printAppointment.disabled=true;
});
function printTarget(name){document.body.dataset.printTarget=name;window.print();delete document.body.dataset.printTarget;}
printAppointment.addEventListener("click",()=>printTarget("appointment"));
const cycleTables=document.getElementById("cycle-tables");
["Cycle 1","Cycle 2"].forEach(cycle=>{
 const table=document.createElement("table");table.className="tracker-table";
 const caption=document.createElement("caption");caption.textContent=cycle;table.append(caption);
 const thead=document.createElement("thead");const head=document.createElement("tr");
 ["Date","Cycle day (optional)","Symptoms / mood / pain","Effect on daily life / notes"].forEach(text=>{const th=document.createElement("th");th.scope="col";th.textContent=text;head.append(th);});thead.append(head);table.append(thead);
 const tbody=document.createElement("tbody");
 for(let day=1;day<=31;day++){const tr=document.createElement("tr");for(let col=0;col<4;col++){const td=document.createElement("td");td.textContent="";tr.append(td);}tbody.append(tr);}
 table.append(tbody);cycleTables.append(table);
});
document.getElementById("print-cycle").addEventListener("click",()=>printTarget("cycle"));
const clearAllButton=document.getElementById("clear-all-checkins");
const clearConfirmation=document.getElementById("clear-all-confirmation");
const clearAllStatus=document.getElementById("clear-all-status");
const confirmClearAll=document.getElementById("confirm-clear-all-checkins");
const cancelClearAll=document.getElementById("cancel-clear-all-checkins");
clearAllButton.addEventListener("click",()=>{
 clearConfirmation.hidden=false;
 clearAllButton.setAttribute("aria-expanded","true");
 confirmClearAll.focus();
});
cancelClearAll.addEventListener("click",()=>{
 clearConfirmation.hidden=true;
 clearAllButton.setAttribute("aria-expanded","false");
 clearAllStatus.textContent="Nothing was cleared.";
 clearAllButton.focus();
});
confirmClearAll.addEventListener("click",()=>{
 document.querySelectorAll("form").forEach(form=>form.reset());
 [guideResult,problemResult,appointmentResult].forEach(result=>{
  result.className="result";
  result.replaceChildren();
 });
 [problemPrint,appointmentPrint].forEach(output=>output.replaceChildren());
 printProblem.disabled=true;
 printAppointment.disabled=true;
 clearConfirmation.hidden=true;
 clearAllButton.setAttribute("aria-expanded","false");
 clearAllStatus.textContent="All check-in selections and prepared notes have been cleared from this page.";
 clearAllButton.focus();
});
})();
