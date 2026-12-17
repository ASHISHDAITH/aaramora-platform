---
name: aaramora-seo-aeo-geo
description: Audits and improves AARAMORA search, answer-engine and generative-engine discoverability while preserving factuality, privacy, noindex drafts and clinical/safeguarding boundaries.
---

# AARAMORA SEO, AEO and GEO

Use this skill for page titles, search snippets, structured data, crawlability, sitemap and robots changes, AI-reader summaries, social sharing metadata, content discoverability and search-quality reviews.

## First read

- `AGENTS.md`
- `brain.md`
- `SAFETY.md`
- `docs/SEO_AEO_GEO_STRATEGY.md`
- `docs/CONTENT_GOVERNANCE.md`
- `data/service-links.json`
- The page and its linked source/review records.

## Product boundaries

AARAMORA is a static India-focused information and human-support navigation prototype. It is not therapy, diagnosis, prescribing, telemedicine, emergency dispatch or an AI companion. The public support routes remain Tele-MANAS 14416 and Emergency 112 unless a named human reviewer signs off on a source-verified change.

Never use SEO to:
- Publish draft health, crisis, language or community content.
- Turn a directory listing into a verified provider, service endorsement or live-availability claim.
- Invent clinicians, authors, reviewers, founder/team, legal entity, ratings, testimonials, outcomes or credentials.
- Infer clinical facts or simplify nuanced evidence into diagnoses, treatment promises or universal advice.
- Add surveillance, analytics, tracking, server-side forms, hidden text or user-disclosure capture.

## Audit method

1. Establish the exact branch/commit and production origin.
2. Inventory all HTML routes; distinguish public indexable pages, noindex drafts and utility routes.
3. Check one descriptive title, one H1, unique page-specific meta description, canonical URL and aligned Open Graph/Twitter fields on each public page.
4. Check that sitemap URLs equal the public canonical URL set. Exclude noindex drafts and utility pages.
5. Check robots directives and ensure no accidental blanket disallow or retired host.
6. Parse JSON-LD. Add only Schema.org types that describe information visibly present and verified on the page. Prefer WebSite/WebPage for a simple static site. Never invent Organization identity or MedicalOrganization/Physician credentials.
7. Keep `llms.txt` factual, concise, linked to canonical public pages, explicit about service boundaries and caveated as a community proposal rather than a guaranteed search signal.
8. Review page content for direct answers, descriptive headings, source attribution, review status, current dates and clear next steps. Do not stuff keywords, produce mass doorway pages or fabricate FAQs.
9. Run `node scripts/check-site.mjs`, `node scripts/check-discoverability.mjs`, the content checks and the Cloudflare static build. Use the scheduled production crawl when available.
10. Inspect the actual production page source after deployment. Separate source checks, CI, live HTTP checks, Search Console metrics and manual human review.

## Writing and markup rules

- Write for the visitor first. Put the real answer close to the descriptive heading, followed by scope, limits, sources and optional next steps.
- Use the visitor's natural vocabulary and India-specific context only where the page actually serves that context.
- Keep titles concise and distinct; do not force a keyword formula or promise a ranking.
- Meta descriptions should describe that page, not act as a keyword list or claim a guaranteed result.
- Canonical, Open Graph URL and sitemap URL must agree.
- Structured data must parse, match visible copy and avoid claims not supported by a named source.
- No fabricated FAQPage, Review, AggregateRating, Person, Physician, MedicalOrganization or Product data.
- Keep draft pages `noindex,follow`; do not add them to the sitemap or `llms.txt`.
- Only publish a URL in `llms.txt` when it is a canonical, indexable public page.
- Never change official support numbers or service claims as part of a keyword update.

## Reporting

State the exact commit tested. Report source checks, CI, deployed-route checks and Search Console/Bing data separately. A passing metadata audit does not demonstrate indexing, rankings, traffic, AI citations or clinical approval. Do not merge or deploy unless the parent task expressly authorizes it.
