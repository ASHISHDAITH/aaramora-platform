(() => {
  const search = document.getElementById("library-search-input");
  const status = document.getElementById("library-search-status");
  if (!search || !status) return;
  const entries = Array.from(document.querySelectorAll("article.card, article.book, article.catalog-card, article.catalogue-record"));
  const normalize = (value) => value.toLocaleLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  search.addEventListener("input", () => {
    const query = normalize(search.value.trim());
    let visible = 0;
    entries.forEach((entry) => {
      const match = !query || normalize(entry.textContent || "").includes(query);
      entry.hidden = !match;
      visible += match ? 1 : 0;
    });
    status.textContent = query
      ? (visible ? `${visible} reading resources found.` : "No matching resources. Try another word or clear your search.")
      : "Browse every shelf below, or search by title, topic or tradition.";
  });
})();

(() => {
  const url = "data/library.json";
  const els = {
    search:document.getElementById("catalogue-search"),
    language:document.getElementById("catalogue-language"),
    tradition:document.getElementById("catalogue-tradition"),
    access:document.getElementById("catalogue-access"),
    rights:document.getElementById("catalogue-rights"),
    level:document.getElementById("catalogue-level"),
    format:document.getElementById("catalogue-format"),
    sort:document.getElementById("catalogue-sort"),
    reset:document.getElementById("catalogue-reset"),
    status:document.getElementById("catalogue-status"),
    results:document.getElementById("catalogue-results"),
    groups:document.getElementById("catalogue-language-groups")
  };
  if (!els.results || !els.status) return;
  let languageAliasesMap = {};
  let selectedContentType = "";
  let loadedRecords = [];
  const allowedContentTypes = new Set(["","book","video","audiobook","audio","article","blog","image"]);
  const kindLabels = {book:"Book",video:"Video",audiobook:"Audiobook",audio:"Audio",article:"Article",blog:"Blog",image:"Image"};
  const kindButtons = Array.from(document.querySelectorAll("[data-content-type]"));
  function syncKindButtons() {
    kindButtons.forEach(button=>{
      const active=button.dataset.contentType===selectedContentType;
      button.classList.toggle("is-active",active);
      button.setAttribute("aria-pressed",String(active));
    });
  }
  function chooseContentType(type) {
    selectedContentType=allowedContentTypes.has(type)?type:"";
    syncKindButtons();
    if(loadedRecords.length) filterRecords(loadedRecords);
  }
  kindButtons.forEach(button=>button.addEventListener("click",()=>chooseContentType(button.dataset.contentType)));
  document.querySelectorAll("[data-content-type-link]").forEach(link=>{
    link.addEventListener("click",()=>chooseContentType(link.dataset.contentTypeLink));
  });
  const normalise = value => String(value || "").toLocaleLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"").trim();
  const esc = value => String(value ?? "").replace(/[&<>"']/g, char => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[char]);
  const dateLabel = value => {
    if (!value || !/^\d{4}-\d{2}-\d{2}$/.test(value)) return "Date not recorded";
    return new Date(value+"T00:00:00Z").toLocaleDateString("en-IN",{day:"numeric",month:"short",year:"numeric",timeZone:"UTC"});
  };
  const safeUrl = value => /^https:\/\//i.test(String(value || "")) ? value : "";
  function renderCard(record) {
    const languages = record.languages || [];
    const languageTags = languages.slice(0,5).map(x=>'<span class="record-tag">'+esc(x)+'</span>').join("");
    const overflow = languages.length > 5 ? '<span class="record-tag neutral">+'+(languages.length-5)+' languages</span>' : "";
    const languageMarkup = languageTags || '<span class="record-tag neutral">'+esc(record.languageCoverageLabel || "See the source for language coverage")+'</span>';
    const kindMarkup = (record.contentTypes||[]).map(kind=>'<span class="record-kind-tag">'+esc(kindLabels[kind]||kind)+'</span>').join("");
    const accessUrl = safeUrl(record.access && record.access.url);
    const policyUrl = safeUrl(record.rights && record.rights.policyUrl);
    const provenanceUrl = safeUrl(record.provenance && record.provenance.sourceUrl);
    const links = [];
    const linkContext = esc(record.title);
    if (accessUrl) links.push('<a href="'+esc(accessUrl)+'" target="_blank" rel="noopener noreferrer" aria-label="Open official source for '+linkContext+' (opens in a new tab)">Open official source</a>');
    if (policyUrl) links.push('<a href="'+esc(policyUrl)+'" target="_blank" rel="noopener noreferrer" aria-label="Read rights and access terms for '+linkContext+' (opens in a new tab)">Rights and access terms</a>');
    else if (provenanceUrl && provenanceUrl !== accessUrl) links.push('<a href="'+esc(provenanceUrl)+'" target="_blank" rel="noopener noreferrer" aria-label="Read source information for '+linkContext+' (opens in a new tab)">Source information</a>');
    let titleMarkup;
    if (record.titleNative && record.titleLanguage) {
      const direction = record.titleDirection === "rtl" ? "rtl" : "ltr";
      const suffix = record.titleDisplaySuffix
        ? '<span lang="en" dir="ltr"> · '+esc(record.titleDisplaySuffix)+'</span>'
        : "";
      titleMarkup = '<h3><bdi lang="'+esc(record.titleLanguage)+'" dir="'+direction+'">'+esc(record.titleNative)+'</bdi>'+suffix+'</h3>';
    } else {
      const languageAttr = record.titleLanguage ? ' lang="'+esc(record.titleLanguage)+'"' : "";
      titleMarkup = '<h3'+languageAttr+'>'+esc(record.title)+'</h3>';
    }
    return '<article class="catalogue-record"><div class="record-kinds" aria-label="Content formats">'+kindMarkup+'</div><div class="record-tags"><span class="record-tag">'+esc(record.access.label)+'</span><span class="record-tag neutral">'+esc(record.rights.status.replace(/-/g," "))+'</span></div>' +
      titleMarkup+'<p class="record-subtitle">'+esc(record.editionTitle)+'</p>' +
      '<p>'+esc(record.access.notes)+'</p><p><strong>Languages:</strong> '+languageMarkup+overflow+'</p>' +
      ((record.scripts||[]).length ? '<p><strong>Scripts:</strong> '+esc(record.scripts.join(" · "))+'</p>' : '') +
      '<p><strong>Subjects:</strong> '+esc((record.subjects || []).slice(0,6).join(" · "))+'</p>' +
      '<p class="record-rights"><strong>Rights:</strong> '+esc(record.rights.licence)+'. '+esc(record.rights.reuse)+'</p>' +
      '<p><strong>Accessibility:</strong> '+esc(record.accessibility.searchableText)+'; '+esc(record.accessibility.reflowable)+'.</p>' +
      '<p class="record-review"><strong>Editorial review:</strong> '+esc(record.editorialReview?.note || "Native-language and cultural review pending.")+'</p>' +
      '<div class="record-actions">'+links.join("")+'</div>' +
      '<p class="record-verified">Source record checked '+esc(dateLabel(record.verification.checkedAt))+' · Review due '+esc(dateLabel(record.verification.nextReviewAt))+'</p></article>';
  }
  function renderLanguageGroups(groups) {
    els.groups.innerHTML = groups.map(group=>{
      const links=(group.sourceUrls||[]).filter(url=>/^https:\/\//i.test(url)).map((url,index)=>'<a href="'+esc(url)+'" target="_blank" rel="noopener noreferrer" aria-label="Language coverage source '+(index+1)+' for '+esc(group.label)+' (opens in a new tab)">Source '+(index+1)+'</a>').join(" · ");
      return '<details><summary>'+esc(group.label)+' · '+group.languages.length+' languages</summary><p>'+esc(group.scope)+'</p><p>'+group.languages.map(esc).join(" · ")+'</p>'+(links?'<p class="language-source-links">'+links+'</p>':"")+'</details>';
    }).join("");
  }
  function populateLanguageSelect(groups) {
    groups.forEach(group=>{
      const optgroup=document.createElement("optgroup");
      optgroup.label=group.label;
      group.languages.forEach(language=>{
        const option=document.createElement("option");
        option.value=language;
        option.textContent=language;
        optgroup.appendChild(option);
      });
      els.language.appendChild(optgroup);
    });
  }
  function filterRecords(records) {
    const query=normalise(els.search.value);
    const language=els.language.value;
    const tradition=els.tradition.value;
    const access=els.access.value;
    const rights=els.rights.value;
    const level=els.level.value;
    const format=els.format.value;
    const visible=records.filter(record=>{
      if(selectedContentType && !(record.contentTypes||[]).includes(selectedContentType)) return false;
      const searchable=normalise([
        record.title,record.editionTitle,record.languageCoverageLabel,
        (record.languages||[]).join(" "),(record.scripts||[]).join(" "),
        (record.subjects||[]).join(" "),(record.traditions||[]).join(" "),
        record.access.label,record.access.notes,
        record.rights.licence,record.rights.notes
      ].join(" "));
      return (!query || searchable.includes(query)) &&
        (!language || (() => {
          const aliases = languageAliasesMap;
          const equivalents = new Set([language, ...(aliases[language] || [])]);
          for (const [canonical, names] of Object.entries(aliases)) {
            if (canonical === language || names.includes(language)) {
              equivalents.add(canonical);
              names.forEach(name => equivalents.add(name));
            }
          }
          return (record.languages || []).some(name => equivalents.has(name));
        })()) &&
        (!tradition || (record.traditions||[]).includes(tradition)) &&
        (!access || record.access.type===access) &&
        (!rights || record.rights.status===rights) &&
        (!level || record.readingLevel===level) &&
        (!format || (record.access.formats||[]).some(value=>normalise(value)===normalise(format)));
    });
    visible.sort((a,b)=>els.sort.value==="checked"
      ? (String(b.verification.checkedAt).localeCompare(String(a.verification.checkedAt)) || a.title.localeCompare(b.title))
      : a.title.localeCompare(b.title));
    els.results.innerHTML=visible.map(renderCard).join("");
    els.status.textContent=visible.length+" of "+records.length+" catalogue entries match. Use the format chips with the language, tradition, access, rights and file-format filters.";
  }
  fetch(url,{cache:"no-cache"})
    .then(response=>{if(!response.ok)throw new Error("Catalogue returned HTTP "+response.status);return response.json();})
    .then(data=>{
      if(!data || !Array.isArray(data.records) || !Array.isArray(data.languageGroups)) throw new Error("Catalogue data format is invalid");
      languageAliasesMap = data.languageAliases || {};
      loadedRecords = data.records;
      kindButtons.forEach(button=>{
        const type=button.dataset.contentType;
        const label=button.textContent.trim();
        const count=type ? data.records.filter(record=>(record.contentTypes||[]).includes(type)).length : data.records.length;
        const badge=document.createElement("span");
        badge.className="kind-count";
        badge.setAttribute("aria-hidden","true");
        badge.textContent=String(count);
        button.appendChild(badge);
        button.setAttribute("aria-label",label+", "+count+" catalogue entries");
      });
      renderLanguageGroups(data.languageGroups);
      populateLanguageSelect(data.languageGroups);
      [els.search,els.language,els.tradition,els.access,els.rights,els.level,els.format,els.sort].forEach(input=>input.addEventListener("input",()=>filterRecords(data.records)));
      els.reset.addEventListener("click",()=>{
        els.search.value="";els.language.value="";els.tradition.value="";els.access.value="";
        els.rights.value="";els.level.value="";els.format.value="";els.sort.value="title";
        selectedContentType="";syncKindButtons();filterRecords(data.records);
      });
      filterRecords(data.records);
    })
    .catch(error=>{
      console.error("AARAMORA multilingual catalogue:",error);
      els.status.textContent="The new catalogue could not load. The original reading shelves and source links below remain available.";
      els.results.innerHTML='<p class="notice">Use the existing reading shelves below while the catalogue data is checked.</p>';
    });
})();
