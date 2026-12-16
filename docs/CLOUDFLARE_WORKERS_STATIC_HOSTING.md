# Free hosting: Cloudflare Workers Static Assets

## Hosting model

AARAMORA is a static HTML, CSS, JavaScript and media site. It does not require a web server, database, API Worker, user account system or server-side health-data storage.

For new Git-connected applications, Cloudflare recommends Workers Builds. This repository uses an assets-only Worker and Cloudflare Workers Static Assets. Wrangler's `main` entry point is intentionally omitted because the Worker only serves committed static assets.

## Repository configuration

The root `wrangler.jsonc` defines:

- Worker name: `aaramora-platform`
- Static asset directory: `./dist`
- HTML handling: `auto-trailing-slash`, so `/get-help` serves `get-help.html`
- Missing routes: `404-page`, using the site's custom `404.html`

The `scripts/build-static-site.sh` command creates `dist/` from public pages and runtime files only. It excludes project documentation, research, tests, Git metadata, deployment configuration and `vercel.json`. It verifies required page, runtime and metadata files before deployment.

The `_headers` file is copied into `dist/`. Workers Static Assets reads this file to apply the Content Security Policy and other security headers. See Cloudflare's Workers Static Assets header documentation.

## Cloudflare dashboard setup

Connect the GitHub repository `ASHISHDAITH/aaramora-platform` in **Workers & Pages → Create application → Connect to Git**.

Set these values:

| Setting | Value |
| --- | --- |
| Project / Worker name | `aaramora-platform` |
| Production branch | `main` |
| Root directory | Repository root / blank |
| Build command | `bash scripts/build-static-site.sh` |
| Deploy command | Default: `npx wrangler deploy` |
| Preview command | Leave the Cloudflare default |
| Environment variables | None |

The Workers Builds process runs the optional build command, then the deploy command. The default deploy command is `npx wrangler deploy`. Wrangler reads `wrangler.jsonc` and uploads `dist/` as Worker static assets.

## Free-plan fit

The site is assets-only and does not need Workers paid features, Durable Objects, KV, D1, R2, AI or server-side functions. Static site traffic is served by Cloudflare's global static assets network. Check Cloudflare's current Workers pricing and limits in the account before any future feature introduces dynamic runtime usage.

## Post-deploy verification

After Cloudflare reports the Worker deployment as successful, record the actual `workers.dev` URL shown in the dashboard and verify:

- `/`
- `/get-help`
- `/wellbeing`
- `/tools`
- `/relationships`
- `/reading-library`
- `/faith-and-wisdom`
- `/relationship-reflections`
- `/relationship-glossary`
- `/access-map`
- `/service-worker.js`
- `/robots.txt`
- `/sitemap.xml`
- Homepage brand film and Reading Library imagery
- HTTP security headers, including `Content-Security-Policy`, `X-Frame-Options`, `Referrer-Policy` and `X-Content-Type-Options`

## Search metadata follow-up

The current page canonical links, Open Graph URLs, `robots.txt` and `sitemap.xml` still reference the former Vercel hostname. Do not guess the Worker hostname before Cloudflare creates the project. After the dashboard confirms the exact `workers.dev` URL, update all public canonical/social metadata, sitemap and robots references, and the canonical-host assertion in `scripts/check-site.mjs`; rerun site checks and deploy again.

Keep Vercel available as a fallback until the Workers deployment and all route/media/header checks pass. Do not change DNS or remove the Vercel deployment during the migration.

## Release status

- [x] Static-site output script committed.
- [x] Security headers committed.
- [x] Wrangler assets-only Worker configuration committed.
- [ ] Connect this repository in Cloudflare Workers Builds.
- [ ] Deploy `main` and verify all routes, media, offline support and headers.
- [ ] Update canonical URLs and sitemap to the confirmed Worker hostname.
