# Book Cover and Metadata Source Strategy

## Image types

Never conflate these types:

1. **Publisher cover:** publisher-issued art for the exact edition and format.
2. **Edition title page:** a title page from the exact digitised edition. Label it “title page”, not “cover”.
3. **Manuscript folio:** an archival page from the exact source. Identify the repository and folio; do not present it as a publisher jacket.
4. **AARAMORA original artwork:** original illustration representing a named work. Label “Original AARAMORA artwork · not a publisher cover”.
5. **Category illustration:** generic illustration for a directory, portal, audio/video service, article collection or reader. Label “Category illustration · not a book cover”.

## Exact-match requirements

- Match by record ID and at least one stable bibliographic identifier when available: ISBN, OLID, OCLC, LCCN, publisher catalogue number or repository item ID.
- Verify title, author/contributor, language, edition/translation, format and year where available. Title-only matching is insufficient for books with multiple translations or recensions.
- Do not attach a cover to a general portal merely because that portal hosts a text.
- Do not attach one sample folio to a complete scripture record unless the record explicitly represents that folio.
- Keep source URL, image provider, source identifier, image kind, edition-match basis, rights/reuse status, checked date and precise alt text.

## Open Library Covers API

The official Covers API supports known Cover ID, OLID, ISBN, OCLC and LCCN values. Documented URL pattern:

`https://covers.openlibrary.org/b/{key}/{value}-{size}.jpg`

The API has S/M/L sizes. Add `?default=false` when you need a missing cover to return 404 rather than a blank default image. Open Library explicitly asks developers not to crawl the Covers API; it recommends using known identifiers and linking back to Open Library. It also says the general API is for low-volume human-centred discovery, not a bulk backend.

Policy:
- Use one known verified identifier at a time.
- Do not bulk iterate through ISBNs or scrape cover endpoints.
- Cache responses, identify the application with User-Agent/contact where regular API use applies, and obey current usage guidelines.
- Link back to the Open Library work/edition record where useful.
- For bulk use, follow the published data-dump route or contact Open Library rather than crawling the live API.

Official sources:
- https://openlibrary.org/dev/docs/api/covers
- https://openlibrary.org/developers/api

## Google Books API

Public volume search and retrieval expose bibliographic metadata. Query qualifiers include `intitle:`, `inauthor:`, `inpublisher:`, `subject:`, `isbn:` and `lccn:`. Volume data can contain title, authors, publisher, publication date, identifiers, categories, language, imageLinks and access information. Volume list supports pagination (up to 40 results per page) and relevance/newest sort.

Suggested workflow:
1. Search exact title and author or stable ISBN/LCCN.
2. Fetch or inspect the candidate volume record.
3. Verify title, authors, publisher, date, language and industryIdentifiers.
4. Reject wrong translations, anthologies, abridgements, adaptations and other formats.
5. Only then display the volume image, with a provenance link and exact edition label.
6. Do not infer full-text view, download permission or image reuse rights from the presence of imageLinks.

Official sources:
- https://developers.google.com/books/docs/v1/using
- https://developers.google.com/books/docs/v1/reference/volumes

## Internet Archive / Open Library lending

Internet Archive search has separate metadata, full-text and BookReader search modes. A BookReader result is not the same as an unrestricted download. Open Library's lending FAQ and Internet Archive help explain that selected books are borrowed, sometimes by one patron at a time, under a loan period. A short loan can be reader-only; longer loans may allow an encrypted PDF/ePub through a compatible reader.

Policy:
- Label “Borrow” only when the exact item shows an available borrow action.
- Label “Read online” only when the exact item has a browser reader.
- Label “Download at source” only when the provider offers the specific permitted file/action.
- A borrow-only item is not public-domain or freely distributable.
- Do not promise availability, loan duration or file format until the item page confirms it.

Official sources:
- https://openlibrary.org/help/faq/borrow
- https://archivesupport.zendesk.com/hc/en-us/articles/360016554912-Borrowing-From-The-Lending-Library
- https://openlibrary.org/dev/docs/bookreader

## AARAMORA asset registry (future migration)

The current `coverArtByRecord` JavaScript map is a compatibility layer. If a dedicated JSON asset registry is introduced later, it should include:

- `recordId`
- `imageKind`
- `imageUrl` and `imageSourceUrl`
- `imageSourceId`
- `editionMatchBasis`
- `rightsStatus` and `imageLicence`
- `altText` and `caption`
- `checkedAt` and `checkedBy`

Do not change the existing 49 catalogue records as a side effect of installing this policy. Map records one by one after source review.
