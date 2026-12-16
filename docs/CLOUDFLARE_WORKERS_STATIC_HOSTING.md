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

## Search metadata migration

The confirmed production Worker hostname is `aaramora-platform.noa660219.workers.dev`. The canonical tags, Open Graph/Twitter URLs, `robots.txt`, `sitemap.xml` and `scripts/check-site.mjs` are updated together in `fix/cloudflare-production-canonical-host`.

After that change is merged to `main`, Cloudflare Workers Builds must publish a fresh production build from the merged commit. Verify the served canonical metadata, sitemap and robots file on the Worker before treating the search migration as complete. The Vercel host remains available as a fallback; do not change custom-domain DNS during this step.

Keep Vercel available as a fallback until the Workers deployment and all route/media/header checks pass. Do not change DNS or remove the Vercel deployment during the migration.

## Release status

- [x] Static-site output script committed.
- [x] Security headers committed.
- [x] Wrangler assets-only Worker configuration committed.
- [ ] Connect this repository in Cloudflare Workers Builds.
- [ ] Deploy `main` and verify all routes, media, offline support and headers.
- [x] Confirm the production workers.dev URL in the Cloudflare dashboard.\n- [x] Update canonical/social metadata, robots.txt, sitemap.xml and the canonical-host regression test on the migration branch.\n- [ ] Merge the metadata update and publish the follow-up production Worker build.\n- [ ] Verify the served metadata, sitemap, routes, media and security headers.


## Worker Preview configuration

- `wrangler.jsonc` includes an empty top-level `previews: {}` block. Cloudflare's current `npx wrangler preview` command requires the block even when no preview-only variables or bindings are needed.
- Keep production settings and `assets.directory` at the top level. Add preview-specific bindings only when they point to safe preview resources.
- Cloudflare Workers Builds runs `npx wrangler preview` for non-production branches when Preview Builds are enabled. Production continues to use `npx wrangler deploy` on the configured production branch.
- A successful GitHub source check is separate from the Cloudflare preview deployment result. Verify the Worker preview URL and route behavior independently.


## Phase 2–4 static asset build notes

- The static build script already copies the full assets/, data/ and js/ directories, so assets/css/sitewide-release.css is included without adding a separate publish rule.
- Service-worker cache v24 precaches the shared release stylesheet and core visitor routes; validate every added cache URL against the branch tree before deployment.
- Duplicate MP4 aliases were removed from the source tree. The remaining canonical film exports are the only brand-film files that should ship in dist/assets/brand-film/.
- A passing GitHub Actions content/site check is not a Cloudflare deployment result. Confirm the post-merge Workers Builds deployment and public route behavior separately.
