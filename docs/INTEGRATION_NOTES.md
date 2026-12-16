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
The follow-up branch passes local Node checks, the 19-page route check, JavaScript syntax validation, all 187 Python tests, and direct execution of the multilingual catalogue tests (19 tests). CI and preview offline checks remain pending.
The static prototype is deployed on Cloudflare Workers, not Vercel, and remains an information/help-navigation prototype rather than a clinical service. Phase 2–4 PR #64 merged as `280e6f7735821f9987f0affd11451c46f244a330`; its GitHub site/content checks and production Workers build succeeded. A post-merge browser sweep found a narrow-screen Trust placeholder overflow and a duplicate-URL service-worker install failure. Both are being addressed on a separate follow-up feature branch; offline availability must not be claimed until the worker installs and an offline route is exercised.
