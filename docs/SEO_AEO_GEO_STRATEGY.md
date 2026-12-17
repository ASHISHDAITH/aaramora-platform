# AARAMORA search, answer-engine and generative-engine discoverability

**Status:** Implemented as source-level metadata and a scheduled repository audit. Search Console and Bing Webmaster ownership/analytics are not connected to this repository.  
**Last updated:** 17 December 2026

## Goal

Make each public page easy to identify, describe, crawl and attribute without changing the service into a clinical product or adding search-engine claims the project cannot substantiate.

SEO, answer-engine optimisation (AEO) and generative-engine optimisation (GEO) share the same foundations here: useful original content, clear page purpose, accurate source links, consistent names, crawlable canonical URLs and visible review boundaries. There is no markup or text file that guarantees rankings, citations or inclusion in AI answers.

## Implemented

- Unique page titles, meta descriptions and canonical URLs are checked across the 19 root HTML pages.
- All 16 indexable pages have Open Graph and Twitter summary-card metadata. Three draft/future pages remain `noindex,follow` and are excluded from the sitemap.
- The homepage includes truthful `WebSite` and `WebPage` JSON-LD nodes. No unverified company registration, founder, address, author, clinical credentials, reviews or ratings are asserted.
- `robots.txt` points to the canonical Cloudflare sitemap.
- `sitemap.xml` includes only the 16 public canonical pages.
- `llms.txt` gives readers and compatible tooling a concise map of public pages and explicit service boundaries. It is a convenience summary, not a crawler-control file and does not guarantee ranking, indexing or AI citation.
- The `Discoverability audit` GitHub Actions workflow checks source metadata and the static build on pushes and pull requests, and checks the live Cloudflare site daily.

## Daily audit scope

`scripts/check-discoverability.mjs` validates:

1. Page titles, H1s, descriptions and canonical URLs are present and unique where expected.
2. Public pages expose Open Graph and Twitter metadata that agree with each canonical URL.
3. Draft pages remain noindex.
4. Sitemap URLs exactly match the public indexable pages, with no draft URLs.
5. `robots.txt` points to the Cloudflare sitemap.
6. Homepage JSON-LD parses and describes the visible AARAMORA website and homepage.
7. `llms.txt` links only to canonical indexable pages and repeats the site's non-clinical boundaries.
8. The daily production run verifies all 19 served routes, their HTTP 200 responses and deployed metadata.

The scheduled workflow audits repository source and, once per day, requests all 19 public/draft routes plus robots.txt, sitemap.xml and llms.txt from the production Cloudflare Worker. It checks HTTP status, served canonical/social metadata, draft noindex, sitemap membership and homepage JSON-LD. It does not query Google Search Console or Bing Webmaster Tools, report impressions/positions, run a Lighthouse audit, submit URLs to search engines or claim that pages have been indexed. Those require separate verified webmaster access and account-connected monitoring. The live audit can alert if a release has not reached production or if deployed metadata drifts from source.

## Content guidance for future changes

- Write one page for one clear visitor need. Use a descriptive title, one clear H1 and a short page-specific summary.
- Put direct answers near the relevant question, then explain scope, caveats, sources and next steps. Keep clinical uncertainty and reviewer status visible.
- Cite official service pages and primary research at the point of use. Record source-check dates in the content register; do not advance dates merely because the site is deployed.
- Keep page titles, visible headings, canonical URLs and sharing metadata aligned. Do not add repeated keyword lists, hidden text or city/service keywords to unrelated pages.
- Do not create fake FAQs, reviews, ratings, clinician identities, author biographies, organisation addresses or credentials to obtain rich results.
- Use structured data only for information that is also visible and accurate on the page. Do not add medical advice, diagnosis, or health-outcome markup.
- Keep noindex draft pages out of the sitemap and AI-reader summary until the content owner has approved publication.
- Do not label the Pune directory as a verified service provider, care network, treatment centre or live availability feed.
- Preserve the exact support routes and the wording that AARAMORA cannot dispatch help.

## Optional `llms.txt` note

The file follows the general shape of the community `llms.txt` proposal at https://llmstxt.org/. It is included as a convenience index only. The proposal is not a substitute for `robots.txt`, page-level robots directives, sitemap rules or normal search-engine documentation. A crawler or AI service may ignore it.

## Future work requiring account access

- Verify the Cloudflare production property in Google Search Console and Bing Webmaster Tools.
- Inspect crawl/index coverage, canonical selection, sitemap processing and real queries rather than relying on ranking assumptions.
- Use Bing's IndexNow only after the site's ownership/key-file setup and deployment automation have been verified; IndexNow notifies participating engines about URL changes but does not guarantee indexing.
- Run Google Rich Results Test and URL Inspection for the homepage after the JSON-LD release is deployed.
- Keep the clinical, safeguarding, native-language, cultural, rights and accessibility reviews as separate publication gates.

## References

- Google: [Structured data general guidelines](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)
- Google: [Website name structured data](https://developers.google.com/search/docs/appearance/site-names)
- Google: [Title links](https://developers.google.com/search/docs/appearance/title-link)
- Google: [Search snippets and meta descriptions](https://developers.google.com/search/docs/appearance/snippet)
- Bing: [Webmaster Guidelines](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a)
- Bing: [URL Submission and IndexNow](https://www.bing.com/webmasters/help/URL-Submission-62f2860b)
- Community proposal: [llms.txt](https://llmstxt.org/)
