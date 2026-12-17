(() => {
  const search = document.getElementById("library-search-input");
  const status = document.getElementById("library-search-status");
  if (!search || !status) return;

  const normalise = value => String(value || "").toLocaleLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  const getEntries = () => Array.from(document.querySelectorAll(
    "article.card, article.book, article.catalog-card, article.catalogue-record"
  ));

  function applyLibrarySearch() {
    const query = normalise(search.value.trim());
    const entries = getEntries();
    let visible = 0;

    entries.forEach(entry => {
      const matches = !query || normalise(entry.textContent || "").includes(query);
      entry.hidden = !matches;
      visible += matches ? 1 : 0;
    });

    status.textContent = query
      ? (visible ? visible + " reading resources found." : "No matching resources. Try another word or clear your search.")
      : "Browse every shelf below, or search by title, topic or tradition.";
  }

  search.addEventListener("input", applyLibrarySearch);

  // Catalogue cards are rendered after the data request completes. Reapply an
  // active library-wide query when those cards are added or refreshed.
  const dynamicResults = document.getElementById("catalogue-results");
  if (dynamicResults && "MutationObserver" in window) {
    const observer = new MutationObserver(() => {
      if (search.value.trim()) applyLibrarySearch();
    });
    observer.observe(dynamicResults, { childList: true, subtree: true });
  }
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
    groups:document.getElementById("catalogue-language-groups"),
    pagination:document.getElementById("catalogue-pagination")
  };
  if (!els.results || !els.status) return;

  let languageAliasesMap = {};
  let selectedContentType = "";
  let loadedRecords = [];
  let visibleLimit = 12;
  let focusPaginationButton = false;
  const allowedContentTypes = new Set(["","book","video","audiobook","audio","article","blog","image"]);
  const kindLabels = {book:"Book",video:"Video",audiobook:"Audiobook",audio:"Audio",article:"Article",blog:"Blog",image:"Image"};
  // Only show artwork when the image belongs to the exact work/folio in this record.
  // A platform or multi-tradition catalogue must never receive a generic cover.
  const coverArtByRecord = {
    "hi-ramcharitmanas-wikisource": {src:"/assets/reading-library/covers/ramcharitmanas-illustrated-page.webp",alt:"Illustrated opening plate from the digitized Ramcharitmanas source edition.",label:"Illustrated opening plate · source scan, not a modern jacket",credit:"Hindi Wikisource source edition",creditUrl:"https://hi.wikisource.org/wiki/रामचरितमानस",kind:"book"},
    "mr-jnaneshwari-wikisource": {src:"/assets/reading-library/covers/jnaneshwari-title-page.webp",alt:"Devanagari title page of the 1894 Jnaneshwari edition.",label:"1894 Marathi edition title page",credit:"Marathi Wikisource source edition",creditUrl:"https://mr.wikisource.org/wiki/ज्ञानेश्वरी",kind:"book"},
    "bn-gitanjali-1913-wikisource": {src:"/assets/reading-library/covers/gitanjali-bengali-1913-cover.webp",alt:"Cover artwork associated with the Bengali 1913 Gitanjali edition.",label:"Bengali 1913 edition cover",credit:"Bengali Wikisource source edition",creditUrl:"https://bn.wikisource.org/wiki/গীতাঞ্জলি_(১৯১৩)",kind:"book"},
    "pa-guru-granth-sahib-folio-1": {src:"/assets/reading-library/covers/guru-granth-sahib-opening-folio.webp",alt:"Opening folio from the digitized Guru Granth Sahib Ji source PDF.",label:"Selected source folio · not a jacket cover",credit:"Punjabi Wikisource source edition",creditUrl:"https://pa.wikisource.org/wiki/ਪੰਨਾ:Guru_Granth_Sahib_Ji.pdf/1",kind:"book"},
    "or-odia-bhagabata-skandha-1": {src:"/assets/reading-library/covers/odia-bhagabata-title-page.webp",alt:"Odia title page of the digitized Bhagabata edition by Jagannatha Dasa.",label:"Odia Bhagabata title page · first Skandha",credit:"Odia Wikisource source edition",creditUrl:"https://or.wikisource.org/wiki/ଓଡ଼ିଆ_ଭାଗବତ/୧",kind:"book"},
    "ta-thirukkural-project-madurai": {src:"/assets/reading-library/covers/tirukkural-project-madurai-title-page.webp",alt:"Title page artwork for the Project Madurai Tamil Unicode edition of the Tirukkural.",label:"Project Madurai title page",credit:"Project Madurai source edition",creditUrl:"https://www.projectmadurai.org/pm_etexts/utf8/pmuni0001.html",kind:"book"},
    "openstax-psychology-cc-by": {src:"/assets/reading-library/covers/openstax-psychology-2e-title-page.webp",alt:"Title page of the official OpenStax Psychology 2e textbook.",label:"Official OpenStax Psychology 2e title page",credit:"OpenStax · official textbook edition",creditUrl:"https://openstax.org/details/books/psychology-2e",kind:"book"},
    "ur-diwan-e-ghalib-wikisource": {src:"/assets/reading-library-book-still-life.webp",alt:"Editorial photograph of an open book used as contextual imagery; not the named publication cover.",label:"Editorial photograph · contextual image, not a publication cover",credit:"Urdu Wikisource text edition",creditUrl:"https://ur.wikisource.org/wiki/دیوان_غالب",kind:"book"},
    "fr-comte-monte-cristo-pg": {src:"/assets/reading-library-book-still-life.webp",alt:"Editorial photograph of an open book used as contextual imagery; not the named publication cover.",label:"Editorial photograph · contextual image, not a publication cover",credit:"Project Gutenberg · French eBook 17989",creditUrl:"https://www.gutenberg.org/ebooks/17989",kind:"book"},
    "de-faust-pg": {src:"/assets/reading-library-book-still-life.webp",alt:"Editorial photograph of an open book used as contextual imagery; not the named publication cover.",label:"Editorial photograph · contextual image, not a publication cover",credit:"Project Gutenberg · German eBook 2229",creditUrl:"https://www.gutenberg.org/ebooks/2229",kind:"book"},
    "es-don-quijote-pg": {src:"/assets/reading-library-book-still-life.webp",alt:"Editorial photograph of an open book used as contextual imagery; not the named publication cover.",label:"Editorial photograph · contextual image, not a publication cover",credit:"Project Gutenberg · Spanish eBook 2000",creditUrl:"https://www.gutenberg.org/ebooks/2000",kind:"book"},
    "pt-os-lusiadas-pg": {src:"/assets/reading-library-book-still-life.webp",alt:"Editorial photograph of an open book used as contextual imagery; not the named publication cover.",label:"Editorial photograph · contextual image, not a publication cover",credit:"Project Gutenberg · Portuguese eBook 3333",creditUrl:"https://www.gutenberg.org/ebooks/3333",kind:"book"},
    "standardebooks-captain-blood": {src:"/assets/reading-library-book-still-life.webp",alt:"Editorial photograph of an open book used as contextual imagery; not the named publication cover.",label:"Editorial photograph · contextual image, not a publication cover",credit:"Standard Ebooks source edition",creditUrl:"https://standardebooks.org/ebooks/rafael-sabatini/captain-blood",kind:"book"},
    "quran-com-recitation-reader": {src:"/assets/reading-library/covers/quran-manuscript-folio.webp",alt:"Historical Qur’an manuscript folio used as contextual artwork for this reader directory; not the Quran.com edition cover.",label:"Contextual manuscript folio · not a Quran.com edition cover",credit:"Quran.com text and recitations",creditUrl:"https://quran.com/",kind:"source"},
    "tanzil-quran-text": {src:"/assets/reading-library/covers/quran-manuscript-folio.webp",alt:"Historical Qur’an manuscript folio used as contextual artwork for the Tanzil text source; not a Tanzil cover.",label:"Contextual manuscript folio · not a Tanzil edition cover",credit:"Tanzil source text",creditUrl:"https://tanzil.net/",kind:"source"},
    "quranenc-translation-library": {src:"/assets/reading-library/covers/quran-manuscript-folio.webp",alt:"Historical Qur’an manuscript folio used as contextual artwork for the QuranEnc translation catalogue; not an edition cover.",label:"Contextual manuscript folio · not an edition cover",credit:"QuranEnc source translations",creditUrl:"https://quranenc.com/en/home",kind:"source"},
    "ebible-world-english-audio": {src:"/assets/reading-library/covers/world-english-bible-title-page.webp",alt:"Title page from the World English Bible source edition used for the audio listing.",label:"World English Bible source title page",credit:"eBible.org source audio",creditUrl:"https://ebible.org/webaudio/",kind:"book"},
    "gurbani-prakash-audio": {src:"/assets/reading-library/covers/guru-granth-sahib-opening-folio.webp",alt:"Selected Guru Granth Sahib Ji folio used as contextual artwork for Gurbani Prakash audio.",label:"Selected scripture folio · contextual art, not an audio cover",credit:"Gurbani Prakash source",creditUrl:"https://gurbaniprakash.org/",kind:"source"},
    "suttacentral-buddhist-reader": {src:"/assets/reading-library/covers/buddhist-manuscript-folio.webp",alt:"Buddhist manuscript folio used as contextual artwork for the SuttaCentral reader, not a particular translation cover.",label:"Contextual Buddhist manuscript folio · not an edition cover",credit:"SuttaCentral text library",creditUrl:"https://suttacentral.net/",kind:"source"}
  };

  function getRecordArtwork(record) {
    const exact=coverArtByRecord[record.id];
    if(exact)return exact;
    const types=record.contentTypes||[];
    let src="/assets/reading-library-book-still-life.webp";
    let label="Real reading-room photograph · contextual image, not a publication cover";
    let credit="AARAMORA contextual reading-room photograph";
    let creditUrl="";
    if(types.includes("audiobook")||types.includes("audio")){
      src="https://images.pexels.com/photos/4057333/pexels-photo-4057333.jpeg?auto=compress&cs=tinysrgb&w=960";
      label="Meditation photograph · not an audiobook cover";
      credit="Cliff Booth on Pexels";
      creditUrl="https://www.pexels.com/photo/photo-of-woman-meditating-alone-4057333/";
    }else if(types.includes("video")){
      src="https://images.pexels.com/photos/23496508/pexels-photo-23496508.jpeg?auto=compress&cs=tinysrgb&w=960";
      label="Supportive-conversation photograph · not a source video thumbnail";
      credit="Vitaly Gariev on Pexels";
      creditUrl="https://www.pexels.com/photo/a-couple-sitting-on-a-couch-talking-to-a-therapist-23496508/";
    }else if(types.includes("article")||types.includes("blog")){
      src="https://images.pexels.com/photos/8055496/pexels-photo-8055496.jpeg?auto=compress&cs=tinysrgb&w=960";
      label="Journaling photograph · contextual image, not a journal cover";
      credit="Annushka Ahuja on Pexels";
      creditUrl="https://www.pexels.com/photo/a-woman-writing-on-the-notebook-8055496/";
    }else if(types.includes("image")){
      src="https://images.pexels.com/photos/28806780/pexels-photo-28806780.jpeg?auto=compress&cs=tinysrgb&w=960";
      label="Editorial portrait photograph · not an image from the source collection";
      credit="Nele Holemans on Pexels";
      creditUrl="https://www.pexels.com/photo/casual-portrait-of-smiling-woman-by-window-28806780/";
    }
    return {
      src,alt:"Real contextual photograph for "+record.title+"; it is not a publisher cover or source-media thumbnail.",
      label,credit,creditUrl:creditUrl||safeUrl(record.provenance?.sourceUrl)||safeUrl(record.access?.url)||"",
      kind:"source"
    };
  }

  const kindButtons = Array.from(document.querySelectorAll("#catalogue-kind-filter [data-content-type]"));

  const normalise = value => String(value || "").toLocaleLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"").trim();
  const esc = value => String(value ?? "").replace(/[&<>"']/g, char => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[char]);
  const dateLabel = value => {
    if (!value || !/^\d{4}-\d{2}-\d{2}$/.test(value)) return "Date not recorded";
    return new Date(value+"T00:00:00Z").toLocaleDateString("en-IN",{day:"numeric",month:"short",year:"numeric",timeZone:"UTC"});
  };
  const safeUrl = value => /^https:\/\//i.test(String(value || "")) ? value : "";
  const displayStatus = value => value === "reviewed" ? "Reviewed" : "Pending";

  function syncKindButtons() {
    kindButtons.forEach(button => {
      const active = button.dataset.contentType === selectedContentType;
      button.classList.toggle("is-active",active);
      button.setAttribute("aria-pressed",String(active));
    });
  }

  function filterRecords(records,preserveLimit=false) {
    if (!preserveLimit) visibleLimit = 12;
    const query = normalise(els.search.value);
    const language = els.language.value;
    const tradition = els.tradition.value;
    const access = els.access.value;
    const rights = els.rights.value;
    const level = els.level.value;
    const format = els.format.value;

    const visible = records.filter(record => {
      if (selectedContentType && !(record.contentTypes || []).includes(selectedContentType)) return false;

      const contributorSearch = (record.contributors || [])
        .map(item => [item.name,item.role].filter(Boolean).join(" "))
        .join(" ");
      const searchable = normalise([
        record.title,
        record.titleNative,
        record.titleDisplaySuffix,
        record.editionTitle,
        record.languageCoverageLabel,
        contributorSearch,
        record.provenance?.sourceName,
        record.provenance?.sourceUrl,
        record.provenance?.languageCoverageUrl,
        (record.languages || []).join(" "),
        (record.scripts || []).join(" "),
        (record.subjects || []).join(" "),
        (record.traditions || []).join(" "),
        record.access?.label,
        record.access?.type,
        record.access?.notes,
        (record.access?.formats || []).join(" "),
        record.rights?.status,
        record.rights?.licence,
        record.rights?.jurisdiction,
        record.rights?.reuse,
        record.rights?.notes,
        record.accessibility?.searchableText,
        record.accessibility?.reflowable,
        record.accessibility?.screenReaderNotes
      ].join(" "));

      const languageMatches = !language || (() => {
        const equivalents = new Set([language, ...(languageAliasesMap[language] || [])]);
        for (const [canonical,names] of Object.entries(languageAliasesMap)) {
          if (canonical === language || names.includes(language)) {
            equivalents.add(canonical);
            names.forEach(name => equivalents.add(name));
          }
        }
        return (record.languages || []).some(name => equivalents.has(name));
      })();

      return (!query || searchable.includes(query)) &&
        languageMatches &&
        (!tradition || (record.traditions || []).includes(tradition)) &&
        (!access || record.access?.type === access) &&
        (!rights || record.rights?.status === rights) &&
        (!level || record.readingLevel === level) &&
        (!format || (record.access?.formats || []).some(value => normalise(value) === normalise(format)));
    });

    visible.sort((a,b) => els.sort.value === "checked"
      ? (String(b.verification?.checkedAt).localeCompare(String(a.verification?.checkedAt)) || a.title.localeCompare(b.title))
      : a.title.localeCompare(b.title));

    const displayed = visible.slice(0,visibleLimit);
    els.results.innerHTML = visible.length
      ? displayed.map((record,index) => renderCard(record,index)).join("")
      : '<div class="catalogue-empty"><h3>No entries match these filters.</h3><p>Try a broader language, format or rights choice, or clear the filters to return to the full catalogue.</p></div>';
    els.results.setAttribute("aria-busy","false");

    if (els.pagination) {
      els.pagination.replaceChildren();
      if (displayed.length < visible.length) {
        const remaining = visible.length - displayed.length;
        const button = document.createElement("button");
        button.type = "button";
        button.className = "button alt";
        button.setAttribute("aria-controls","catalogue-results");
        button.textContent = "Show " + Math.min(12,remaining) + " more resources";
        button.addEventListener("click",() => {
          visibleLimit += 12;
          focusPaginationButton = true;
          filterRecords(records,true);
        });
        els.pagination.appendChild(button);
        if (focusPaginationButton) {
          button.focus();
          focusPaginationButton = false;
        }
      } else if (visible.length > 12) {
        const note = document.createElement("p");
        note.className = "catalogue-pagination-note";
        note.textContent = "All " + visible.length + " matching resources are shown.";
        els.pagination.appendChild(note);
      }
    }

    els.status.textContent = "Showing " + displayed.length + " of " + visible.length + " matching entries (" + records.length + " total). Use Show more to reveal additional results.";
  }

  function renderCard(record,index) {
    const languages=record.languages||[],scripts=record.scripts||[],subjects=record.subjects||[],formats=record.access?.formats||[];
    const contributors=(record.contributors||[]).map(item=>[item.name,item.role].filter(Boolean).join(" · ")).filter(Boolean);
    const sourceName=record.provenance?.sourceName||"";
    const kindMarkup=(record.contentTypes||[]).map(kind=>'<span class="record-kind-tag">'+esc(kindLabels[kind]||kind)+'</span>').join("");
    const accessUrl=safeUrl(record.access?.url),policyUrl=safeUrl(record.rights?.policyUrl),provenanceUrl=safeUrl(record.provenance?.sourceUrl);
    const links=[],linkContext=esc(record.title);
    if(accessUrl)links.push('<a href="'+esc(accessUrl)+'" target="_blank" rel="noopener noreferrer" aria-label="Open official source for '+linkContext+' (opens in a new tab)">Open official source</a>');
    if(policyUrl)links.push('<a href="'+esc(policyUrl)+'" target="_blank" rel="noopener noreferrer" aria-label="Read rights and access terms for '+linkContext+' (opens in a new tab)">Rights and access terms</a>');
    if(provenanceUrl&&provenanceUrl!==accessUrl&&provenanceUrl!==policyUrl)links.push('<a href="'+esc(provenanceUrl)+'" target="_blank" rel="noopener noreferrer" aria-label="Read provenance source for '+linkContext+' (opens in a new tab)">Source information</a>');
    let titleMarkup;
    const titleId="catalogue-title-"+esc(record.id);
    if(record.titleNative&&record.titleLanguage){
      const direction=record.titleDirection==="rtl"?"rtl":"ltr";
      const suffix=record.titleDisplaySuffix?'<span lang="en" dir="ltr"> · '+esc(record.titleDisplaySuffix)+'</span>':"";
      titleMarkup='<h3 id="'+titleId+'"><bdi lang="'+esc(record.titleLanguage)+'" dir="'+direction+'">'+esc(record.titleNative)+'</bdi>'+suffix+'</h3>';
    }else{
      const languageAttr=record.titleLanguage?' lang="'+esc(record.titleLanguage)+'"':"";
      titleMarkup='<h3 id="'+titleId+'"'+languageAttr+'>'+esc(record.title)+'</h3>';
    }
    const contributorMarkup=contributors.length?'<p class="record-contributors"><strong>Contributors:</strong> '+contributors.map(esc).join("; ")+'</p>':"";
    const sourceMarkup=sourceName?'<p class="record-source-line"><strong>Source:</strong> '+esc(sourceName)+'</p>':"";
    const metaItem=(label,value,wide=false)=>value?'<div class="record-meta-item'+(wide?' is-wide':'')+'"><span class="record-meta-label">'+esc(label)+'</span><p class="record-meta-value">'+esc(value)+'</p></div>':"";
    const rights=record.rights||{},access=record.access||{},accessibility=record.accessibility||{},editorial=record.editorialReview||{},verification=record.verification||{};
    const artwork=getRecordArtwork(record),artworkHref=safeUrl(artwork.creditUrl);
    const artworkCredit=artworkHref?'<a href="'+esc(artworkHref)+'" target="_blank" rel="noopener noreferrer">'+esc(artwork.credit)+'</a>':'<span>'+esc(artwork.credit)+'</span>';
    const coverMarkup='<figure class="record-cover-stage '+(artwork.kind==="book"?"is-book":"is-source")+'"><img src="'+esc(artwork.src)+'" alt="'+esc(artwork.alt)+'" loading="lazy" decoding="async" width="600" height="900"><figcaption><span>'+esc(artwork.label)+'</span>'+artworkCredit+'</figcaption></figure>';
    const titleBlock='<div class="record-heading"><div class="record-tags"><span class="record-access-label">'+esc(access.label||"Access details at source")+'</span><span class="record-rights-status">'+esc(String(rights.status||"rights to check").replace(/-/g," "))+'</span></div>'+titleMarkup+(record.editionTitle?'<p class="record-subtitle">'+esc(record.editionTitle)+'</p>':"")+contributorMarkup+sourceMarkup+'</div>';
    const accessibilityValue=[accessibility.searchableText,accessibility.reflowable,accessibility.screenReaderNotes,(accessibility.formats||[]).join(" · ")].filter(Boolean).join(" · ");
    const rightsMarkup='<details class="record-disclosure"><summary>Rights and reuse <span>Licence details</span></summary><div class="record-rights-panel"><p><strong>Licence:</strong> '+esc(rights.licence||"Not recorded")+'</p>'+(rights.jurisdiction?'<p><strong>Jurisdiction:</strong> '+esc(rights.jurisdiction)+'</p>':"")+'<p><strong>Reuse:</strong> '+esc(rights.reuse||"Check the original source before reuse.")+'</p>'+(rights.notes?'<p>'+esc(rights.notes)+'</p>':"")+'</div></details>';
    const editionMarkup='<details class="record-disclosure"><summary>Edition, language and accessibility <span>Full metadata</span></summary><div class="record-meta-grid">'+metaItem("Languages",languages.join(" · ")||record.languageCoverageLabel)+metaItem("Scripts",scripts.join(" · "))+metaItem("Subjects",subjects.join(" · "),true)+metaItem("Available formats",formats.join(" · "))+metaItem("Accessibility",accessibilityValue,true)+'</div></details>';
    const reviewMarkup='<details class="record-disclosure"><summary>Editorial review <span>Current review state</span></summary><div class="record-review-panel"><p>'+esc(editorial.note||"Native-language and cultural review remains pending.")+'</p><div class="record-review-status" aria-label="Review status"><span>Language: '+displayStatus(editorial.nativeLanguage)+'</span><span>Culture: '+displayStatus(editorial.culturalContext)+'</span><span>Accessibility: '+displayStatus(editorial.accessibility)+'</span></div></div></details>';
    return '<article class="catalogue-record" data-record-id="'+esc(record.id)+'" aria-labelledby="'+titleId+'"><div class="record-topline"><p class="record-index" aria-hidden="true">AARAMORA / '+String(index+1).padStart(2,"0")+'</p><div class="record-kinds" aria-label="Content formats">'+kindMarkup+'</div></div>'+coverMarkup+titleBlock+'<p class="record-description">'+esc(access.notes||"See the linked source for access details.")+'</p>'+editionMarkup+rightsMarkup+reviewMarkup+'<div class="record-actions">'+links.join("")+'</div><p class="record-verified">Source record checked '+esc(dateLabel(verification.checkedAt))+' · Review due '+esc(dateLabel(verification.nextReviewAt))+(verification.method?'<span class="record-verification-method">'+esc(verification.method)+'</span>':"")+'</p></article>';
  }
  function renderLanguageGroups(groups) {
    els.groups.innerHTML = groups.map(group => {
      const links = (group.sourceUrls || [])
        .filter(url => /^https:\/\//i.test(url))
        .map((url,index) => '<a href="'+esc(url)+'" target="_blank" rel="noopener noreferrer" aria-label="Language coverage source '+(index+1)+' for '+esc(group.label)+' (opens in a new tab)">Source '+(index+1)+'</a>')
        .join(" · ");
      return '<details><summary>'+esc(group.label)+' · '+group.languages.length+' languages</summary><p>'+esc(group.scope)+'</p><p>'+group.languages.map(esc).join(" · ")+'</p>'+(links?'<p class="language-source-links">'+links+'</p>':"")+'</details>';
    }).join("");
  }

  function populateLanguageSelect(groups) {
    groups.forEach(group => {
      const optgroup = document.createElement("optgroup");
      optgroup.label = group.label;
      group.languages.forEach(language => {
        const option = document.createElement("option");
        option.value = language;
        option.textContent = language;
        optgroup.appendChild(option);
      });
      els.language.appendChild(optgroup);
    });
  }

  function resetFilters() {
    els.search.value = "";
    els.language.value = "";
    els.tradition.value = "";
    els.access.value = "";
    els.rights.value = "";
    els.level.value = "";
    els.format.value = "";
    els.sort.value = "title";
    selectedContentType = "";
    syncKindButtons();
    if (loadedRecords.length) filterRecords(loadedRecords);
  }

  function chooseContentType(type) {
    selectedContentType = allowedContentTypes.has(type) ? type : "";
    syncKindButtons();
    if (loadedRecords.length) filterRecords(loadedRecords);
  }

  kindButtons.forEach(button => {
    button.addEventListener("click",() => chooseContentType(button.dataset.contentType));
  });
  document.querySelectorAll("[data-content-type-link]").forEach(link => {
    link.addEventListener("click",() => chooseContentType(link.dataset.contentTypeLink));
  });
  if (els.reset) els.reset.addEventListener("click",resetFilters);

  if (els.search) els.search.addEventListener("input",() => filterRecords(loadedRecords));
  [els.language,els.tradition,els.access,els.rights,els.level,els.format,els.sort]
    .filter(Boolean)
    .forEach(input => input.addEventListener("change",() => filterRecords(loadedRecords)));

  els.results.setAttribute("aria-busy","true");
  fetch(url,{cache:"no-cache"})
    .then(response => {
      if (!response.ok) throw new Error("Catalogue returned HTTP "+response.status);
      return response.json();
    })
    .then(data => {
      if (!data || !Array.isArray(data.records) || !Array.isArray(data.languageGroups)) {
        throw new Error("Catalogue data format is invalid");
      }
      languageAliasesMap = data.languageAliases || {};
      loadedRecords = data.records;
      kindButtons.forEach(button => {
        const type = button.dataset.contentType;
        const label = button.textContent.trim();
        const count = type ? data.records.filter(record => (record.contentTypes || []).includes(type)).length : data.records.length;
        let badge = button.querySelector(".kind-count");
        if (!badge) {
          badge = document.createElement("span");
          badge.className = "kind-count";
          badge.setAttribute("aria-hidden","true");
          button.appendChild(badge);
        }
        badge.textContent = String(count);
        button.setAttribute("aria-label",label+", "+count+" catalogue entries");
      });
      renderLanguageGroups(data.languageGroups);
      populateLanguageSelect(data.languageGroups);
      syncKindButtons();
      filterRecords(data.records);
    })
    .catch(error => {
      console.error("AARAMORA multilingual catalogue:",error);
      els.results.setAttribute("aria-busy","false");
      els.status.textContent = "The source catalogue could not load. The original reading shelves and source links below remain available.";
      els.results.innerHTML = '<div class="catalogue-empty"><h3>The catalogue is temporarily unavailable.</h3><p>Use the original reading shelves below while the source list is checked.</p></div>';
    });
})();


// Keep Library category photography resilient without inline page scripts.
(() => {
  document.querySelectorAll(".quick-browse-card img").forEach(image => {
    image.addEventListener("error", () => {
      if (image.dataset.fallbackApplied) return;
      image.dataset.fallbackApplied = "true";
      image.src = "/assets/reading-library-book-still-life.webp";
      image.classList.add("image-fallback");
    }, { once: true });
  });
})();
