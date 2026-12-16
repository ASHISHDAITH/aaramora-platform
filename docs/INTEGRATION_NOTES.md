# Integration Notes

## Source material reviewed
- Integrated A Place to Begin prototype ZIP.
- First Visit Experience v3 with the Women's Health corner.
- Women's Health Research and Content Plan.
- Original global mental-health benchmark/concept brief and 50-site candidate list.

## Integrated in the root prototype
- First-visit landing page and original editorial visual language.
- Kiran/firefly story, optional pause, support strip and trust framing.
- Overthinking Unload, Little Garden, untimed Puzzle Sanctuary, Creative Studio and Safe Corner.
- Guided next steps, low-stimulation Night Help, resource shelf and future community concept.
- Eight women's-health topic areas and research claim-check.

## Preserved boundaries
- No user accounts, backend, cloud sync, AI inference, analytics, advertising, push notifications, public posts or direct messages.
- No diagnosis quiz, medicine recommendation, supplement plan, cure claim, forced disclosure or engagement ranking.
- Community remains a future concept; do not enable user-generated posting until moderation and escalation operations are ready.
- Prototype interactions are local to the open page and do not persist personal notes.
- Quick Exit navigates to a blank page but does not erase browser history, network logs or shared-device activity.

## Current state
The static prototype is deployed on Cloudflare Workers, not Vercel, and remains an information/help-navigation prototype rather than a clinical service. Phase 2–4 PR #64 merged as `280e6f7735821f9987f0affd11451c46f244a330`; its GitHub site/content checks and production Workers build succeeded. Post-merge QA found and isolated a narrow-screen Trust placeholder overflow and a duplicate-URL service-worker install failure.

Follow-up PR #65 (`fix/trust-mobile-overflow`, commit `a786a084b39c7787617f34017c9ea34887c25e90`) fixes both issues and remains open, unmerged. Its site/content checks and Cloudflare Workers preview build passed. The preview at https://6be6549a-aaramora-platform.noa660219.workers.dev was checked at 360px and 1280px with no horizontal overflow; its v26 service worker activated and controlled the page, cached 95 resources, and served `/check-ins` with both support numbers while offline. Do not treat the PR as a production release.

Clinical, safeguarding, native-language, cultural/religious, legal/privacy, item-level rights and human accessibility reviews remain pending. Actual 200%/400% zoom, complete keyboard/screen-reader testing and real-device QA have not been completed.
