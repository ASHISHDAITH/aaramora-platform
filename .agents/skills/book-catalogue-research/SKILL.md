---
name: book-catalogue-research
description: Research bookshops, publishers, libraries, digital archives and spiritual-text catalogues; extract reusable discovery patterns and source-backed metadata without copying site designs or scraping beyond published terms.
---

# Book Catalogue Research

Use when AARAMORA needs bookstore benchmarking, collection architecture, category design, record enrichment, source discovery or research on a title/edition.

## Research method

1. Classify each reference as a retailer, independent publisher, specialist religious publisher, national/union catalogue, library discovery layer, digital lending service, or open-text repository. Do not compare every site as if it were the same product.
2. Inspect the live public homepage, category landing page, results page and a representative book/detail page where accessible. Record the exact page URL and access date.
3. Compare five dimensions: search discoverability; category depth and vocabulary; cover/title/author/edition presentation; filters and sort; access, borrowing and rights clarity.
4. Include India-relevant sources for Indic languages and religious publications, and international catalogues for broad literature and bibliographic standards.
5. Separate observed fact, design inference and AARAMORA recommendation. Cite each factual source.
6. Record what should not be copied: logos, page copy, book descriptions, commercial photos, cover art, code, CSS or distinctive branded layouts.
7. Update `docs/BOOK_WEBSITE_BENCHMARK.md`, `docs/BOOK_CATALOGUE_TAXONOMY.md` and `docs/RESEARCH_SOURCES.md` after material research.

## Sources worth checking

- Retail and editorial discovery: Bookshop.org, Barnes & Noble, Waterstones, ThriftBooks, Daunt Books, Strand, Fitzcarraldo Editions, Crossword India and BooksWagon.
- Specialist spiritual publishing: Gita Press, Ramakrishna Math / Ramakrishna Mission publication catalogues and other named tradition-specific publishers.
- Bibliographic identity: Open Library, WorldCat and India's IndCat / INFLIBNET.
- Digital access: Internet Archive / Open Library Lending, Google Books, institutional repositories and official text portals.

## Responsible scraping boundary

- Public page inspection is for UX research, not permission to copy a site's content or assets.
- Respect robots.txt, terms of service, API documentation, rate limits and access controls. Never bypass login, paywall, anti-bot, DRM or borrowing restrictions.
- Do not bulk crawl a third-party cover endpoint. Open Library explicitly asks developers not to crawl its Covers API; use a known ISBN/OCLC/LCCN/OLID and follow its published guidance.
- Prefer official APIs and one-record-at-a-time verification. Store source URL, identifier, checked date, edition match and licence/access statement.
- Do not infer that a book is free to download because it is searchable or readable in a browser.
- Never turn a retailer listing into AARAMORA's access link unless the action is explicitly described as an external purchase.

## AARAMORA output requirements

A useful benchmark ends with:
- 10–16 site observations, with sources and access dates.
- A comparison matrix, not a popularity ranking.
- A recommended taxonomy for tradition, subject, language/script, content form and edition.
- A list of immediate improvements, deferred improvements and unsupported assumptions.
- A check that no existing catalogue ID, source URL, rights field or user-facing access state was silently changed.
