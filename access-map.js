(()=>{"use strict";const facilities=document.getElementById("facility-list"),services=document.getElementById("service-list");if(!facilities||!services)return;fetch("/data/pune-services.json").then(r=>{if(!r.ok)throw new Error("data");return r.json();}).then(data=>{// Derive total from dataset; fall back to the declared serviceCount field.
const total=Array.isArray(data.services)?data.services.length:(data.serviceCount||0);
const facilityMap=new Map(data.facilities.map(f=>[f.id,f]));
facilities.replaceChildren();
(data.facilities||[]).forEach(f=>{
const card=document.createElement("article");card.className="facility-card";
const h=document.createElement("h3");h.textContent=f.name||"";
const p=document.createElement("p");
p.textContent=[f.area,f.address].filter(Boolean).join(" \u00b7 ");
const a=document.createElement("a");a.href=f.map||"#";a.target="_blank";a.rel="noopener noreferrer";a.textContent="Open location map";
card.append(h,p,a);facilities.append(card);});
const search=document.getElementById("service-search"),area=document.getElementById("area-filter"),type=document.getElementById("type-filter"),count=document.getElementById("service-count"),chips=[...document.querySelectorAll("[data-type-chip]")];
[...new Set((data.facilities||[]).map(f=>f.area).filter(Boolean))].sort().forEach(x=>{const o=document.createElement("option");o.value=x;o.textContent=x;area.append(o);});
function render(){
const q=(search.value||"").toLowerCase(),ar=area.value,ty=type.value;
chips.forEach(button=>button.setAttribute("aria-pressed",String(button.dataset.typeChip===ty)));
const rows=(data.services||[]).filter(s=>{
const text=[s.service,s.facility,s.category,s.area,s.note].filter(Boolean).join(" ").toLowerCase();
return(!q||text.includes(q))&&(!ar||s.area===ar)&&(!ty||s.type===ty);});
services.replaceChildren();
count.textContent=rows.length+" of "+total+" source-listed services";
rows.forEach(s=>{
const card=document.createElement("article");card.className="service-card";
const meta=document.createElement("div");meta.className="service-meta";
meta.textContent=[s.category,s.area].filter(Boolean).join(" \u00b7 ");
const h=document.createElement("h3");h.textContent=s.service||"";
const note=document.createElement("p");note.textContent=s.note||"";
const loc=document.createElement("p");loc.className="service-meta";
loc.textContent=[s.facility,s.address].filter(Boolean).join(" \u00b7 ");
const actions=document.createElement("div");actions.className="service-actions";
if(s.officialSourceUrl){
const src=document.createElement("a");src.href=s.officialSourceUrl;src.target="_blank";src.rel="noopener noreferrer";src.textContent="Official service page";actions.append(src);}
if(s.mapUrl){
const ml=document.createElement("a");ml.href=s.mapUrl;ml.target="_blank";ml.rel="noopener noreferrer";ml.textContent="Map";actions.append(ml);}
const verifiedDetails=document.createDocumentFragment();
const optionalFields=[["Phone",s.phone],["OPD hours",s.opdHours],["Cost",s.cost],["Languages",s.languages]];
// TODO: Populate optional contact and access fields only after checking each provider’s current official information.
optionalFields.forEach(([label,value])=>{if(!value||!String(value).trim())return;const detail=document.createElement("p");detail.className="service-meta";const strong=document.createElement("strong");strong.textContent=label+": ";detail.append(strong,document.createTextNode(String(value)));verifiedDetails.append(detail);});
card.append(meta,h,note,loc,verifiedDetails,actions);services.append(card);});
if(!rows.length){const msg=document.createElement("p");msg.className="filter-empty";msg.textContent="No service matches those filters. Try removing a filter.";services.append(msg);}}
[search,area,type].forEach(el=>{el.addEventListener("input",render);el.addEventListener("change",render);});
chips.forEach(button=>button.addEventListener("click",()=>{type.value=button.dataset.typeChip||"";render();}));
render();}).catch(()=>{if(services)services.textContent="The service directory could not be loaded. For immediate mental-health support call 14416, or 112 in an emergency.";});})();