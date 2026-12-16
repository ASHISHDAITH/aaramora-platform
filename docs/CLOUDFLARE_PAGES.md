# Hosting migration note

AARAMORA's chosen free Cloudflare deployment now uses **Cloudflare Workers Builds + Workers Static Assets**, not Cloudflare Pages.

Use the maintained setup guide:

- [Cloudflare Workers Static Hosting](./CLOUDFLARE_WORKERS_STATIC_HOSTING.md)

The repository contains an assets-only `wrangler.jsonc` configuration and a static output build script. In Cloudflare's Git-connected Worker setup, use:

- Production branch: `main`
- Build command: `bash scripts/build-static-site.sh`
- Deploy command: Cloudflare default `npx wrangler deploy`
- Worker static assets directory: `./dist` (read from `wrangler.jsonc`)

Do not create a separate Cloudflare Pages project for this deployment unless the Workers Builds route is unavailable and the team explicitly decides to switch hosting models. The earlier Pages instructions are superseded.
