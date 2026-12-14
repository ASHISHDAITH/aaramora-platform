---
name: book-cover-provenance
description: Match book artwork to the exact AARAMORA catalogue record, distinguish covers from title pages and manuscript folios, and preserve image rights and provenance.
---

# Book Cover and Image Provenance

Use when adding, replacing, mapping, cropping or auditing book covers, manuscript images, source thumbnails or category artwork.

## Image types (never conflate them)

1. `publisher-cover`: a publisher-issued cover for the exact edition/format.
2. `edition-title-page`: a title page from the exact digitised edition; label it as a title page, not a cover.
3. `manuscript-folio`: an archival page/folio from the exact source; identify it as a folio and cite its repository.
4. `aaramora-original-art`: original AARAMORA artwork representing a named work; label it “Original AARAMORA artwork · not a publisher cover”.
5. `category-illustration`: generic artwork for a directory, reader, audio service, portal or resource class; label it “Category illustration · not a book cover”.

## Exact-match rules

- Match by record ID plus at least one stable bibliographic identifier when available: ISBN, OLID, OCLC, LCCN, publisher catalogue number or a repository item ID.
- Verify title, author/contributor, language, edition/translation, format and publication year where available. A title-only match is insufficient for sacred texts with many recensions and translations.
- Do not attach a cover to a portal or collection record merely because it hosts the title. A directory entry is not a book edition.
- Do not attach a single folio to a whole scripture record unless the record is explicitly that folio. Use title-page/cover art for the work, or keep a manuscript page clearly described as a sample.
- Record source URL, image URL/provider, source ID, image type, edition-match confidence, checked date, licence/reuse status and alt text.

## Source API rules

- Open Library Covers API supports known cover IDs, OLIDs, ISBN, OCLC and LCCN. Its documentation says not to crawl the Covers API; use documented identifiers, link back to Open Library, and do not batch-scrape the endpoint.
- Google Books volume search supports title/author/ISBN/subject queries; verify `volumeInfo` fields (title, authors, identifiers, language, categories, imageLinks) before using a cover. API output can include multiple editions; do not trust relevance rank alone.
- Internet Archive and Open Library may expose reading or borrowing rather than unrestricted file downloads. Check the exact item and its lending status.
- Publisher and institution pages are preferred for exact edition identity. Competitor retailer pages may be research references, but their images must not be reused as AARAMORA artwork without permission.

## Rendering and accessibility

- Preserve original aspect ratio. Book covers and title pages normally use a portrait frame with `object-fit: contain`; do not crop title, author, imprint or folio identifiers.
- Reserve image dimensions to avoid layout shift and lazy-load below-the-fold images.
- Provide alt text that says what the image actually is. Decorative category artwork uses empty alt text only when adjacent text fully names the category.
- A missing cover must not become a broken image or a fabricated publisher jacket. Use labelled original artwork/category illustration or a neutral empty state.
- Keep attribution and source links available near the image or within the book's metadata disclosure.
