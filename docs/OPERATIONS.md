# Site operations

## Static deployment

The project remains a root-level static HTML, CSS and JavaScript site. Vercel serves the repository root and applies vercel.json. Public routes use clean URLs while source files retain their .html extensions.

## Service worker cache version

The service-worker cache is named in service-worker.js, now aaramora-support-v5.

When an offline-cached HTML, CSS, JavaScript, image or data resource changes:
1. Confirm the resource belongs in the offline cache.
2. Increment CACHE_NAME (for example, v6 to v7).
3. Verify each precache URL exists and returns successfully, including the relationship pages and their first-party scripts.
4. Test first install, cache upgrade, offline navigation and recovery after reconnecting.
5. Do not cache personal form content or values entered into browser tools.

The service worker stores static resources only. It does not store worksheet or reflection entries.

## Release checks

Run GitHub Actions content and public-site checks before a release PR. Verify clean URLs, security headers, the service worker and the custom 404 page in a Vercel preview. A successful build does not replace desktop/mobile, keyboard, screen-reader, clinical or safeguarding review.
