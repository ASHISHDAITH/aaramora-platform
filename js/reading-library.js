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
    groups:document.getElementById("catalogue-language-groups")
  };
  if (!els.results || !els.status) return;

  let languageAliasesMap = {};
  let selectedContentType = "";
  let loadedRecords = [];
  const allowedContentTypes = new Set(["","book","video","audiobook","audio","article","blog","image"]);
  const kindLabels = {book:"Book",video:"Video",audiobook:"Audiobook",audio:"Audio",article:"Article",blog:"Blog",image:"Image"};
  // Only show artwork when the image belongs to the exact work/folio in this record.
  // A platform or multi-tradition catalogue must never receive a generic cover.
  const coverArtByRecord = {
    "hi-ramcharitmanas-wikisource": {
      src:"/assets/reading-library/covers/ramcharitmanas-illustrated-page.webp",
      alt:"Illustrated opening plate from the digitized Ramcharitmanas source edition.",
      label:"Illustrated opening plate · source scan, not a modern jacket",
      credit:"Hindi Wikisource source edition",
      creditUrl:"https://hi.wikisource.org/wiki/रामचरितमानस"
    },
    "mr-jnaneshwari-wikisource": {
      src:"/assets/reading-library/covers/jnaneshwari-title-page.webp",
      alt:"Devanagari title page of the 1894 Jnaneshwari edition.",
      label:"1894 Marathi edition title page",
      credit:"Marathi Wikisource source edition",
      creditUrl:"https://mr.wikisource.org/wiki/ज्ञानेश्वरी"
    },
    "bn-gitanjali-1913-wikisource": {
      src:"/assets/reading-library/covers/gitanjali-bengali-1913-cover.webp",
      alt:"Cover artwork associated with the Bengali 1913 Gitanjali edition.",
      label:"Bengali 1913 edition cover",
      credit:"Bengali Wikisource source edition",
      creditUrl:"https://bn.wikisource.org/wiki/গীতাঞ্জলি_(১৯১৩)"
    },
    "pa-guru-granth-sahib-folio-1": {
      src:"/assets/reading-library/covers/guru-granth-sahib-opening-folio.webp",
      alt:"Opening folio from the exact Guru Granth Sahib Ji PDF linked by this record.",
      label:"Selected source folio · not a jacket cover",
      credit:"Wikimedia Commons source file",
      creditUrl:"https://commons.wikimedia.org/wiki/File:Guru_Granth_Sahib_Ji.pdf"
    },
    "or-odia-bhagabata-skandha-1": {
      src:"/assets/reading-library/covers/odia-bhagabata-title-page.webp",
      alt:"Odia title page of the digitized Bhagabata edition by Jagannatha Dasa.",
      label:"Odia Bhagabata title page · first Skandha record",
      credit:"Odia Wikisource source edition",
      creditUrl:"https://or.wikisource.org/wiki/ଓଡ଼ିଆ_ଭାଗବତ/୧"
    },
    "ta-thirukkural-project-madurai": {
      src:"/assets/reading-library/covers/tirukkural-project-madurai-title-page.webp",
      alt:"Title page artwork for the Project Madurai Tamil Unicode edition of the Tirukkural.",
      label:"Project Madurai title page",
      credit:"Project Madurai source edition",
      creditUrl:"https://www.projectmadurai.org/pm_etexts/utf8/pmuni0001.html"
    },
    "openstax-psychology-cc-by": {
      src:"/assets/reading-library/covers/openstax-psychology-2e-title-page.webp",
      alt:"Title page of the official OpenStax Psychology 2e textbook.",
      label:"Official OpenStax Psychology 2e title page",
      credit:"OpenStax · official textbook edition",
      creditUrl:"https://openstax.org/details/books/psychology-2e"
    }
  };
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

  function filterRecords(records) {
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
        (record.subjefunction renderCard(record,index) {
    const languages = record.languages || [];
    const scripts = record.scripts || [];
    const subjects = record.subjects || [];
    const formats = record.access?.formats || [];
    const contributors = (record.contributors || [])
      .map(item => [item.name,item.role].filter(Boolean).join(" · "))
      .filter(Boolean);
    const sourceName = record.provenance?.sourceName || "";
    const kindMarkup = (record.contentTypes || [])
      .map(kind => '<span class="record-kind-tag">'+esc(kindLabels[kind] || kind)+'</span>')
      .join("");
    const accessUrl = safeUrl(record.access?.url);
    const policyUrl = safeUrl(record.rights?.policyUrl);
    const provenanceUrl = safeUrl(record.provenance?.sourceUrl);
    const links = [];
    const linkContext = esc(record.title);

    if (accessUrl) links.push('<a href="'+esc(accessUrl)+'" target="_blank" rel="noopener noreferrer" aria-label="Open official source for '+linkContext+' (opens in a new tab)">Open official source</a>');
    if (policyUrl) links.push('<a href="'+esc(policyUrl)+'" target="_blank" rel="noopener noreferrer" aria-label="Read rights and access terms for '+linkContext+' (opens in a new tab)">Rights and access terms</a>');
    if (provenanceUrl && provenanceUrl !== accessUrl && provenanceUrl !== policyUrl) links.push('<a href="'+esc(provenanceUrl)+'" target="_blank" rel="noopener noreferrer" aria-label="Read provenance source for '+linkContext+' (opens in a new tab)">Source information</a>');

    let titleMarkup;
    const titleId = "catalogue-title-" + esc(record.id);
    if (record.titleNative && record.titleLanguage) {
      const direction = record.titleDirection === "rtl" ? "rtl" : "ltr";
      const suffix = record.titleDisplaySuffix ? '<span lang="en" dir="ltr"> · '+esc(record.titleDisplaySuffix)+'</span>' : "";
      titleMarkup = '<h3 id="'+titleId+'"><bdi lang="'+esc(record.titleLanguage)+'" dir="'+direction+'">'+esc(record.titleNative)+'</bdi>'+suffix+'</h3>';
    } else {
      const languageAttr = record.titleLanguage ? ' lang="'+esc(record.titleLanguage)+'"' : "";
      titleMarkup = '<h3 id="'+titleId+'"'+languageAttr+'>'+esc(record.title)+'</h3>';
    }

    const contributorMarkup = contributors.length ? '<p class="record-contributors"><strong>Contributors:</strong> '+contributors.map(esc).join("; ")+'</p>' : "";
    const sourceMarkup = sourceName ? '<p class="record-source-line"><strong>Source:</strong> '+esc(sourceName)+'</p>' : "";
    const metaItem = (label,value,wide=false) => value ? '<div class="record-meta-item'+(wide?' is-wide':'')+'"><span class="record-meta-label">'+esc(label)+'</span><p class="record-meta-value">'+esc(value)+'</p></div>' : "";

    const rights = record.rights || {};
    const access = record.access || {};
    const accessibility = record.accessibility || {};
    const editorial = record.editorialReview || {};
    const verification = record.verification || {};
    const cover = coverArtByRecord[record.id];
    const coverMarkup = cover
      ? '<figure class="record-cover"><img src="'+esc(cover.src)+'" alt="'+esc(cover.alt)+'" loading="lazy" decoding="async" width="300" height="420"><figcaption><span>'+esc(cover.label)+'</span><a href="'+esc(cover.creditUrl)+'" target="_blank" rel="noopener noreferrer">'+esc(cover.credit)+'</a></figcaption></figure>'
      : "";
    const titleBlock =
      '<div class="record-heading"><div class="record-tags">'+
      '<span class="record-access-label">'+esc(access.label || "Access details at source")+'</span>'+
      '<span class="record-rights-status">'+esc(String(rights.status || "rights to check").replace(/-/g," "))+'</span></div>'+
      titleMarkup+
      (record.editionTitle ? '<p class="record-subtitle">'+esc(record.editionTitle)+'</p>' : "")+
      contributorMarkup+sourceMarkup+'</div>';
    const accessibilityValue = [
      accessibility.searchableText,
      accessibility.reflowable,
      accessibility.screenReaderNotes,
      (accessibility.formats || []).join(" · ")
    ].filter(Boolean).join(" · ");
    const rightsMarkup =
      '<details class="record-disclosure"><summary>Rights and reuse <span>Licence details</span></summary>'+
      '<div class="record-rights-panel"><p><strong>Licence:</strong> '+esc(rights.licence || "Not recorded")+'</p>'+
      (rights.jurisdiction ? '<p><strong>Jurisdiction:</strong> '+esc(rights.jurisdiction)+'</p>' : "")+
      '<p><strong>Reuse:</strong> '+esc(rights.reuse || "Check the original source before reuse.")+'</p>'+
      (rights.notes ? '<p>'+esc(rights.notes)+'</p>' : "")+'</div></details>';
    const editionMarkup =
      '<details class="record-disclosure"><summary>Edition, language and accessibility <span>Full metadata</span></summary>'+
      '<div class="record-meta-grid">'+
      metaItem("Languages",languages.join(" · ") || record.languageCoverageLabel)+
      metaItem("Scripts",scripts.join(" · "))+
      metaItem("Subjects",subjects.join(" · "),true)+
      metaItem("Available formats",formats.join(" · "))+
      metaItem("Accessibility",accessibilityValue,true)+
      '</div></details>';
    const reviewMarkup =
      '<details class="record-disclosure"><summary>Editorial review <span>Current review state</span></summary>'+
      '<div class="record-review-panel"><p>'+esc(editorial.note || "Native-language and cultural review remains pending.")+'</p>'+
      '<div class="record-review-status" aria-label="Review status">'+
      '<span>Language: '+displayStatus(editorial.nativeLanguage)+'</span>'+
      '<span>Culture: '+displayStatus(editorial.culturalContext)+'</span>'+
      '<span>Accessibility: '+displayStatus(editorial.accessibility)+'</span>'+
      '</div></div></details>';
    const leadClass = coverMarkup ? "record-lead" : "record-lead no-cover";

    return '<article class="catalogue-record" data-record-id="'+esc(record.id)+'" aria-labelledby="'+titleId+'">'+
      '<div class="record-topline"><p class="record-index" aria-hidden="true">AARAMORA / '+String(index+1).padStart(2,"0")+'</p>'+
      '<div class="record-kinds" aria-label="Content formats">'+kindMarkup+'</div></div>'+
      '<div class="'+leadClass+'">'+coverMarkup+titleBlock+'</div>'+
      '<p class="record-description">'+esc(access.notes || "See the linked source for access details.")+'</p>'+
      editionMarkup+rightsMarkup+reviewMarkup+
      '<div class="record-actions">'+links.join("")+'</div>'+
      '<p class="record-verified">Source record checked '+esc(dateLabel(verification.checkedAt))+' · Review due '+esc(dateLabel(verification.nextReviewAt))+
      (verification.method ? '<span class="record-verification-method">'+esc(verification.method)+'</span>' : "")+
      '</p></article>';
  }ss="record-panel-eyebrow">Editorial review</p>' +
      '<p>'+esc(editorial.note || "Native-language and cultural review remains pending.")+'</p>' +
      '<div class="record-review-status" aria-label="Review status">' +
      '<span>Language: '+displayStatus(editorial.nativeLanguage)+'</span>' +
      '<span>Culture: '+displayStatus(editorial.culturalContext)+'</span>' +
      '<span>Accessibility: '+displayStatus(editorial.accessibility)+'</span>' +
      '</div></div>';

    return '<article class="catalogue-record" data-record-id="'+esc(record.id)+'" aria-labelledby="'+titleId+'">' +
      '<p class="record-index" aria-hidden="true">AARAMORA / READING INDEX</p>' +
      coverMarkup +
      '<div class="record-kinds" aria-label="Content formats">'+kindMarkup+'</div>' +
      '<div class="record-tags"><span class="record-access-label">'+esc(access.label || "Access details at source")+'</span><span class="record-rights-status">'+esc(String(rights.status || "rights to check").replace(/-/g," "))+'</span></div>' +
      titleMarkup +
      (record.editionTitle ? '<p class="record-subtitle">'+esc(record.editionTitle)+'</p>' : "") +
      contributorMarkup + sourceMarkup +
      '<p class="record-description">'+esc(access.notes || "See the linked source for access details.")+'</p>' +
      '<div class="record-meta-grid">' +
      metaItem("Languages",languages.join(" · ") || record.languageCoverageLabel) +
      metaItem("Scripts",scripts.join(" · ")) +
      metaItem("Subjects",subjects.join(" · "),true) +
      metaItem("Available formats",formats.join(" · ")) +
      metaItem("Accessibility",[
        accessibility.searchableText,
        accessibility.reflowable,
        accessibility.screenReaderNotes,
        (accessibility.formats || []).join(" · ")
      ].filter(Boolean).join(" · "),true) +
      '</div>' +
      rightsMarkup + reviewMarkup +
      '<div class="record-actions">'+links.join("")+'</div>' +
      '<p class="record-verified">Source record checked '+esc(dateLabel(verification.checkedAt))+' · Review due '+esc(dateLabel(verification.nextReviewAt)) +
      (verification.method ? '<span class="record-verification-method">'+esc(verification.method)+'</span>' : "") +
      '</p></article>';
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
