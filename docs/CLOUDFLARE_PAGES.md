# Free static hosting: Cloudflare Pages

## Why this host

AARAMORA is a static HTML, CSS and JavaScript site. It has no application server, database, npm dependency installation or server-side health-data processing. Cloudflare Pages can publish the site directly from GitHub on its Free plan.

The deployment is Git-integrated, not a one-off file upload. Avoid the Direct Upload project type: Cloudflare documents that a Direct Upload project cannot later be converted to Git integration.

## Repository preparation

- Production branch: `main`
- Build command: `bash scripts/build-static-site.sh`
- Build output directory: `dist`
- Root directory: repository root (leave the advanced root-directory field blank)
- Framework preset: None
- Environment variables: none

The build script copies only the public website files into `dist/`. It excludes repository documentation, research files, tests, Git metadata and development scripts. It also fails if a required page, runtime asset directory or security-header file is missing.

The root `_headers` file carries forward the security headers previously configured in `vercel.json`.

## One-time Cloudflare setup

1. Sign in at https://dash.cloudflare.com/ and open **Workers & Pages**.
2. Choose **Create application** and continue with **Pages**.
3. Choose **Connect to Git** / **Import an existing Git repository**. Do not choose Direct Upload.
4. Authorize Cloudflare's GitHub application for `ASHISHDAITH/aaramora-platform`.
5. Select the repository and configure the settings above.
6. Set the project name to `aaramora-platform` if Cloudflare accepts it. If it is already taken in the account, choose another short name and record the resulting `https://<project-name>.pages.dev` URL.
7. Save and deploy from `main`.

Cloudflare will build and publish the `dist/` folder. Subsequent pushes to `main` trigger production builds; pull requests can receive preview deployments.

## Free-plan boundaries

Cloudflare's current Pages limits list 500 builds per month on Free, one build at a time, up to 20,000 files per site and a 25 MiB maximum for an individual asset. The two committed campaign MP4s are each below that individual file limit. Cloudflare documents static-asset requests as free and unlimited; this site does not require Pages Functions.

References:
- https://developers.cloudflare.com/pages/get-started/git-integration/
- https://developers.cloudflare.com/pages/configuration/build-configuration/
- https://developers.cloudflare.com/pages/configuration/serving-pages/
- https://developers.cloudflare.com/pages/configuration/headers/
- https://developers.cloudflare.com/pages/platform/limits/
- https://developers.cloudflare.com/pages/functions/pricing/

## Post-deploy checks

After Cloudflare reports the production deployment as successful, verify these paths on the new `pages.dev` host:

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

Cloudflare Pages serves matching `.html` files at extensionless URLs and uses the root `404.html` for missing paths.

## Search metadata follow-up

The existing HTML canonical and social metadata, `robots.txt` and `sitemap.xml` still name the former Vercel hostname. Do not guess a Cloudflare project URL before the account creates it. Once the actual `pages.dev` URL is known, update those host references and the canonical-host assertion in `scripts/check-site.mjs` together, run the repository checks, and redeploy. Keep the Vercel site available as a fallback until the Cloudflare deployment and all route checks pass.

## Release status

- [x] Static build/output preparation added.
- [x] Existing Vercel security headers mirrored in Cloudflare `_headers`.
- [ ] Cloudflare account/GitHub authorization.
- [ ] Cloudflare Pages project creation and first production deployment.
- [ ] Route, media, service-worker and header verification.
- [ ] Canonical URL and sitemap host updated to the confirmed Pages URL.
