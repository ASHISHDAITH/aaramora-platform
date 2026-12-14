# Book Website Benchmark and Research

**Research date:** 15 December 2026  
**Scope:** Public bookstores, publishers, library catalogues, digital lending services and spiritual-text portals. This is a structured UX comparison, not a ranking.

## Method

Each reference is classified by its service model because a retailer, a publisher, a library catalogue and a digital archive make different promises. Public pages and official API/access documentation were inspected for search, taxonomy, listing hierarchy, book metadata, filters, cover handling and access states. This is not permission to copy third-party content or crawl entire domains.

## International book and catalogue references

| Reference | Service type | Observed pattern | AARAMORA application |
|---|---|---|---|
| [Bookshop.org](https://bookshop.org/) | Retailer with editorial curation | Search supports book/author/ISBN discovery; shelves such as Fiction, Nonfiction, Spirituality & Religion and ebooks; editorial picks create a human-curated route into the catalogue. | Keep search prominent and combine subject shelves with carefully curated reading lists. Replace prices and cart actions with source access states. |
| [Barnes & Noble](https://www.barnesandnoble.com/collections/books/bestselling-books) | Large general retailer | Deep category taxonomy includes Bibles & Christianity, New Age & Alternative Beliefs, Philosophy, Poetry, Psychology, Religion and Self-Help & Relationships. | Separate tradition, subject, language and content form instead of putting all sacred texts under one “spirituality” label. |
| [ThriftBooks](https://www.thriftbooks.com/browse/) | Used/new book marketplace | Facets include format, genre, language, condition, availability, collectibles and price. | Use relevant library facets: tradition, subject, language, script, format, edition, access method and rights. Avoid retail-only filters. |
| [Daunt Books](https://dauntbooks.co.uk/recommended-reading/) | Independent bookseller | Recommendation lists are editorially organised and show book cover, title and author together. | Curated AARAMORA shelves should read like well-edited reading lists, not article tiles. |
| [Fitzcarraldo Editions: Fiction](https://fitzcarraldoeditions.com/shop/fiction/) and [Essays](https://fitzcarraldoeditions.com/shop/essays/) | Independent publisher | Fiction and Essays have separate catalogues; title, author and stock/pre-order state are consistently visible. | Distinguish fiction, essays, scripture, commentary and reference categories. Use explicit reading/access states rather than price/cart. |
| [Strand Book Store: categories](https://www.strandbooks.com/browse-books-by-category) | Independent general bookstore | Subject tree includes Eastern Thought, Islamic Studies, Judaica, Meditation, Mythology, Philosophy, Poetry, Psychology, Religion, Relationships and Yoga. | Provide meaningful tradition-specific and subject-specific branches; avoid a single flat religion category. |
| [Open Library: subjects](https://openlibrary.org/subjects) | Library discovery and lending | Subjects support exploration across work records; work, edition, author and subject are separate entities. | Model a work separately from a particular edition, translation or scan. A subject is navigation metadata, not bibliographic identity. |
| [Open Library Covers API](https://openlibrary.org/dev/docs/api/covers) | Cover lookup API | Covers can be referenced by known Cover ID, OLID, ISBN, OCLC or LCCN. Documentation asks developers not to crawl the Covers API and recommends linking back to Open Library. | Use a known identifier only. Do not mass-query cover URLs or use fuzzy title matches as proof of an exact edition. |
| [Google Books API](https://developers.google.com/books/docs/v1/reference/volumes) | Bibliographic and preview API | Volume data may contain title, authors, publisher, publication date, identifiers, language, categories, access data and imageLinks. Queries support fields such as title, author, ISBN and subject. | Treat API results as candidates. Verify title, author, language, edition and identifiers before using the returned image. |
| [Internet Archive search](https://archivesupport.zendesk.com/hc/en-us/articles/360018359991-Search-A-Basic-Guide) | Digital archive | General metadata search, full-text search and BookReader text search are distinct discovery tasks. | Separate catalogue search from in-book full-text search, and make source/reader availability explicit. |
| [Open Library borrowing](https://openlibrary.org/help/faq/borrow) | Digital lending | Selected items can be read in BookReader or borrowed; access and available formats depend on the item and loan. | Do not claim unrestricted download for a borrow-only edition. “Read online”, “Borrow” and “Download at source” must be different labels. |

## India and Indic-language references

| Reference | Service type | Observed pattern | AARAMORA application |
|---|---|---|---|
| [Gita Press](https://gitapress.org/catalogue) | Specialist Hindu publisher | Catalogue supports title, category, language, price, availability and search/export, with language routes including Hindi, Tamil, Telugu, Kannada, Gujarati, Marathi and Bangla. | Religious book records need publisher/code, author, language, edition, availability and a precise source route. |
| [Ramakrishna Math Pune iStore](https://istore.rkmpune.org/) | Specialist publisher/bookshop | Search and language navigation coexist with author/series branches and subject shelves such as Philosophy, Spiritual Life, Scriptures, Gita and Upanishads. Printed books and online/eBook paths are distinct. | Combine tradition → author/text family → subject, and preserve print versus digital formats. |
| [Ramakrishna Mission publication centres](https://www.rkmnstore.org/Our-Publications) | Distributed publisher catalogue | Publication centres are organised by region and language with separate catalogue, eBook and purchase routes. | Source locality and language matter; a centre page is not necessarily a full-text download. |
| [Crossword India](https://www.crossword.in/collections) | General retailer | Fiction, Non-fiction and other broad shelves lead to subcategories such as classics, poetry, mythological fiction and self-help. | Use familiar broad categories, then expose narrower subcategories one level deeper. |
| [BooksWagon India](https://www.bookswagon.com/categories) | General retailer | Broad category tree separates Religion, Philosophy & Spirituality from Health, Relationships and Personal Development. | Keep spirituality and wellbeing as separate destinations, with deeper taxonomy under each. |
| [IndCat / INFLIBNET](https://indcat.inflibnet.ac.in/index.php/main/book) | Indian union catalogue | Bibliographic discovery exposes title, author, publisher, place, year, ISBN, subject and participating library holdings. | Separate the bibliographic record from a physical-library holding or online-access link. |
| [WorldCat](https://search.worldcat.org/) | International library union catalogue | Aggregates holdings across libraries and supports discovery of books and other formats, including print and electronic access. | “Find in a library” is a valid access state, distinct from “Read online”. |

## What the patterns mean for AARAMORA

1. **Search first.** Search should accept display title, native title, author/contributor, ISBN or other identifier and source name.
2. **Browse in layers.** Broad shelf → tradition or subject → text family/content form → exact work/edition.
3. **Keep image and identity together.** Show a portrait cover/title page, title, contributor and edition in one visual unit.
4. **Separate facets.** Tradition, subject, language, script, content form, format, edition and access method are not interchangeable.
5. **Keep access truthful.** Read online, borrow, download at source, discover catalogue, physical holding and external purchase are different.
6. **Keep curated shelves separate from the full catalogue.**
7. **Distinguish work, edition, translation, manuscript folio, portal and library holding.**
8. **Keep rights and provenance close to the title.** A visible source link is more useful than a generic footer disclaimer.

## Recommended AARAMORA direction

- Retain the established warm-paper, deep-ink, forest, sage, parchment and quiet-border palette. Do not import a competitor's colours, typography, logo or distinctive page design.
- Keep search in the hero and maintain a small set of understandable top-level shelves. Tradition-specific taxonomy belongs one layer deeper.
- Keep Faith & Wisdom as a dedicated tradition-browsing destination, with a compact tradition filter in the general library.
- Do not add price, discount, star rating, cart, stock or bestseller badges unless AARAMORA has a real, verified commercial relationship and current source data.
- Do not label an item free, public domain, downloadable or reusable solely because it is listed or readable.
- Preserve the current 49 catalogue record IDs and source links until each proposed record change has been individually verified.

## Access and image research notes

- Google Books volume searches require an API key or OAuth for API use. The API supports field-specific queries such as `intitle:`, `inauthor:`, `isbn:` and `subject:`, plus pagination and sorting. A volume result is metadata, not proof of unrestricted full text.
- Open Library APIs are intended for low-volume, human-centred book discovery, not as a bulk third-party data backend. Open Library requests caching, an identifying User-Agent and contact email for regular use; its published guidelines prohibit bulk scraping and recommend bulk data dumps for bulk use.
- Do not crawl the Open Library Covers API. Use known stable identifiers and a courtesy link; follow the provider's published rate, caching and User-Agent requirements.
- Internet Archive/Open Library borrowing requires the item to be borrowable. A one-hour loan may be reader-only; a 14-day loan may allow encrypted PDF/ePub download via a compatible reader. A BookReader page can be read in the browser but that does not make it a freely distributable file.

Research snapshot date: 15 December 2026. Page labels, inventories and services may change. Re-verify before making production policy or commercial decisions.



## UI/UX Pro Max dataset audit

The installed, pinned UI/UX Pro Max datasets were queried for the AARAMORA use case rather than used as an automatic style generator.

### Findings that fit this catalogue
- The data identifies **Editorial Grid / Magazine** as an active style for publishing, editorial, journalism and long-form content. Its notes favour an asymmetric editorial grid and typography hierarchy. It lists a low accessibility risk with contrast, keyboard, visible-focus and reduced-motion requirements.
- **Minimalism & Swiss Style** is active and adaptable, with clean grid structure, spacious layout, simple controls and clear type hierarchy. Its own usage notes require contrast verification and keyboard/focus/reduced-motion support.
- The product dataset's **Magazine/Blog** row calls out categories, author profiles, related content and typography-focused presentation. The **Bookmark & Read-Later** row supports collections/tags and full-text search. The **Book & Reading Tracker** row includes barcode scan and progress/reading-goal features; these are not a fit for the current AARAMORA catalogue and are not being copied into it.
- The UX dataset highlights normal-text contrast at 4.5:1, below-the-fold image lazy loading, sticky-header focus visibility, text reflow at narrow widths/zoom, and wrapping filter-chip collections. These align with the new QA skills.
- Typography dataset candidates for later visual trials include Cormorant Garamond + Libre Baskerville for a classic literary tone, Newsreader + Roboto for news/editorial reading, and Crimson Pro + Atkinson Hyperlegible for scholarly content. No font was downloaded or added. The current Georgia/Times stack remains in place until a font trial and exact font-licence check are approved.

### Contrast correction made during this research pass
A WCAG contrast calculation on the existing CSS tokens found that `#64746A` used as small metadata text against the light surfaces measured approximately 4.19:1–4.46:1, below the 4.5:1 normal-text target on paper, sage and parchment. The light-mode `--muted-meta` token now points to the already-approved darker muted colour `#536157`; no primary palette swatch changed. A regression test checks contrast against all four light surfaces. The dark-theme metadata token remains separate.

This audit does not certify the whole page. Real browser text resizing, screen-reader and keyboard checks remain necessary.

## Research count clarification

The benchmark covers **16 distinct organisations** across **18 linked reference pages** (multiple separate Open Library subject, cover-API and borrowing references are counted as pages, not additional organisations). It is a targeted sample, not an exhaustive scrape of every bookstore domain.
